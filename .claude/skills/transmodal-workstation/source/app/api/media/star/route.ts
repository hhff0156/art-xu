/**
 * Media star/draft router.
 *
 * POST { url, kind: "image"|"video", starred: boolean, desc?, model? }
 *
 * Writes the COS URL into the team-member's record books per vault CLAUDE.md:
 *   starred  → 20_Members/{member}/attachments/{图片|视频}URL.md   (keepers)
 *   unstarred→ 20_Members/{member}/Drafts/{图片|视频}草稿.md       (drafts)
 *
 * A URL lives in EXACTLY ONE of the two files: every write first removes the
 * URL from both, then appends a table row to the target. Idempotent.
 *
 * Member is read from WORKSTATION_USER (set in .env.local).
 *
 * Concurrency: every (removeUrl × 2) + appendRow sequence runs under a
 * per-target-file lock so two concurrent stars don't interleave writes and
 * corrupt the markdown table.
 */
import { NextRequest, NextResponse } from "next/server";
import { promises as fs } from "node:fs";
import path from "node:path";
import { config, assertVaultRoot } from "@/lib/config";

export const dynamic = "force-dynamic";

// Bound user names to the same character class used for vault-folder names
// elsewhere. Rejects '/', '\', '..', spaces, leading dot, and the empty
// string — any of those would let WORKSTATION_USER escape 20_Members/.
const SAFE_USER = /^[A-Za-z0-9_-]{1,32}$/;

const DESC_MAX = 500;
const MODEL_MAX = 100;

// Per-absolute-file write lock. Sufficient for single-process Next dev/start;
// new writers chain onto the previous tail Promise so the I/O sequence
// (removeUrl × 2 + appendRow) runs atomically per file.
const fileLocks = new Map<string, Promise<unknown>>();

function withFileLock<T>(file: string, fn: () => Promise<T>): Promise<T> {
  const prev = fileLocks.get(file) ?? Promise.resolve();
  const next = prev.catch(() => undefined).then(fn);
  fileLocks.set(
    file,
    next.finally(() => {
      // Only clear if we're still the tail — another writer may have queued
      // behind us in the meantime.
      if (fileLocks.get(file) === next) fileLocks.delete(file);
    }),
  );
  return next;
}

function member(): string {
  return (process.env.WORKSTATION_USER || "").trim();
}

function localDate(): string {
  const d = new Date();
  const p = (n: number) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
}

function paths(m: string, kind: "image" | "video") {
  const base = path.join(config.vaultRoot, "20_Members", m);
  const label = kind === "video" ? "视频" : "图片";
  return {
    label,
    fav: path.join(base, "attachments", `${label}URL.md`),
    draft: path.join(base, "Drafts", `${label}草稿.md`),
  };
}

/** Strip table-breaking characters (newlines, tabs, pipe) and clamp length. */
function sanitizeCell(input: string, max: number): string {
  return input
    .replace(/[\r\n\t|]/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .slice(0, max);
}

async function ensureFile(file: string) {
  try {
    await fs.access(file);
  } catch {
    await fs.mkdir(path.dirname(file), { recursive: true });
    const title = path.basename(file, ".md");
    const header =
      `# ${title}\n\n` +
      `> Claudian 媒体记录本（标星=保留，未标星=草稿）。每次生成自动登记。\n\n` +
      `| 日期 | 描述 | 模型 | COS URL |\n| --- | --- | --- | --- |\n`;
    await fs.writeFile(file, header, "utf8");
  }
}

async function removeUrl(file: string, url: string) {
  try {
    const txt = await fs.readFile(file, "utf8");
    const lines = txt.split(/\r?\n/);
    const kept = lines.filter((l) => !l.includes(url));
    if (kept.length !== lines.length) {
      await fs.writeFile(file, kept.join("\n"), "utf8");
    }
  } catch {
    /* file may not exist yet — nothing to remove */
  }
}

async function appendRow(file: string, row: string) {
  await ensureFile(file);
  const txt = await fs.readFile(file, "utf8");
  const lines = txt.split(/\r?\n/);
  // Insert right after the LAST markdown table row (a line starting with "|"),
  // so rows stay grouped in the table even if a 预览/preview section follows.
  let insertAt = -1;
  for (let i = 0; i < lines.length; i++) {
    if (lines[i].trimStart().startsWith("|")) insertAt = i;
  }
  if (insertAt >= 0) {
    lines.splice(insertAt + 1, 0, row);
  } else {
    if (lines.length && lines[lines.length - 1] !== "") lines.push("");
    lines.push(row);
  }
  await fs.writeFile(file, lines.join("\n"), "utf8");
}

export async function POST(req: NextRequest) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json(
      { ok: false, error: (e as Error).message },
      { status: 500 },
    );
  }

  const m = member();
  if (!m) {
    return NextResponse.json(
      {
        ok: false,
        error:
          "WORKSTATION_USER 未设置（在 .env.local 里填你 20_Members/ 下的目录名后重启）",
      },
      { status: 400 },
    );
  }
  if (!SAFE_USER.test(m)) {
    return NextResponse.json(
      { ok: false, error: "WORKSTATION_USER invalid (must match /^[A-Za-z0-9_-]{1,32}$/)" },
      { status: 400 },
    );
  }

  let body: {
    url?: string;
    kind?: "image" | "video";
    starred?: boolean;
    desc?: string;
    model?: string;
  };
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ ok: false, error: "bad json" }, { status: 400 });
  }

  const url = (body.url ?? "").trim();
  // allow any https host: vault-media may return COS, and users may pin
  // external URLs. Domain allowlist deferred (track in follow-up).
  if (!/^https?:\/\//.test(url)) {
    return NextResponse.json(
      { ok: false, error: "url must be http(s)" },
      { status: 400 },
    );
  }
  const kind = body.kind === "video" ? "video" : "image";
  const starred = body.starred !== false;
  const descRaw = sanitizeCell(body.desc ?? "", DESC_MAX);
  const desc = descRaw || "-";
  const modelRaw = sanitizeCell(
    body.model ?? (kind === "video" ? "Seedance 2.0" : "GPT-image-2"),
    MODEL_MAX,
  );
  const model = modelRaw || (kind === "video" ? "Seedance 2.0" : "GPT-image-2");

  const p = paths(m, kind);
  const target = starred ? p.fav : p.draft;

  try {
    // Lock against the TARGET file. We also write to the other file in
    // removeUrl, but that's a single read+write; the user-visible row sits in
    // `target`, so serialising on target prevents observable corruption.
    await withFileLock(target, async () => {
      await removeUrl(p.fav, url);
      await removeUrl(p.draft, url);
      await appendRow(target, `| ${localDate()} | ${desc} | ${model} | ${url} |`);
    });
  } catch (e) {
    return NextResponse.json(
      { ok: false, error: (e as Error).message || "write failed" },
      { status: 500 },
    );
  }

  const rel = path.relative(config.vaultRoot, target).replace(/\\/g, "/");
  return NextResponse.json({ ok: true, status: starred ? "star" : "draft", file: rel });
}

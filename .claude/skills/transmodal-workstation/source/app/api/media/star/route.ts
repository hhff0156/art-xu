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
 */
import { NextRequest, NextResponse } from "next/server";
import { promises as fs } from "node:fs";
import path from "node:path";
import { config, assertVaultRoot } from "@/lib/config";

export const dynamic = "force-dynamic";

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
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  const m = member();
  if (!m) {
    return NextResponse.json(
      { error: "WORKSTATION_USER 未设置（在 .env.local 里填你 20_Members/ 下的目录名后重启）" },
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
    return NextResponse.json({ error: "bad json" }, { status: 400 });
  }

  const url = (body.url ?? "").trim();
  if (!/^https?:\/\//.test(url)) {
    return NextResponse.json({ error: "url must be http(s)" }, { status: 400 });
  }
  const kind = body.kind === "video" ? "video" : "image";
  const starred = body.starred !== false;
  const desc = (body.desc ?? "").replace(/\|/g, "/").trim() || "-";
  const model = (body.model ?? (kind === "video" ? "Seedance 2.0" : "GPT-image-2")).replace(/\|/g, "/");

  const p = paths(m, kind);
  const target = starred ? p.fav : p.draft;

  // Ensure the URL ends up in exactly one file.
  await removeUrl(p.fav, url);
  await removeUrl(p.draft, url);
  await appendRow(target, `| ${localDate()} | ${desc} | ${model} | ${url} |`);

  const rel = path.relative(config.vaultRoot, target).replace(/\\/g, "/");
  return NextResponse.json({ ok: true, status: starred ? "star" : "draft", file: rel });
}

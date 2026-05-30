/**
 * Vault file I/O — briefs.jsonl + gallery.jsonl, plus 图片URL.md / 视频URL.md
 * registration tables defined by vault CLAUDE.md §媒体工作流.
 */

import fs from "node:fs";
import path from "node:path";
import { studioDir, attachmentsDir } from "./config";

// ── per-path write lock chain (serialize concurrent writers / double-clicks) ──
// Keep light: one Promise per absolute path. Callers replace the slot atomically.
const _writeLocks = new Map<string, Promise<void>>();

function withLock<T>(target: string, fn: () => Promise<T> | T): Promise<T> {
  const prev = _writeLocks.get(target) ?? Promise.resolve();
  const next = prev.then(async () => {
    return await fn();
  });
  // Keep the chain alive even on rejection so the next caller still serializes.
  _writeLocks.set(target, next.then(() => undefined, () => undefined));
  return next;
}

// ── atomic write helpers (write to .tmp then rename) ──
function atomicWriteFileSync(target: string, body: string): void {
  const tmp = target + ".tmp";
  fs.writeFileSync(tmp, body, "utf-8");
  fs.renameSync(tmp, target);
}

function atomicAppendFileSync(target: string, body: string): void {
  // No real atomic append on POSIX without O_APPEND + small writes.
  // We approximate: read-then-rewrite under lock when caller wants strict.
  // For JSONL append we keep regular fs.appendFileSync (lock chain prevents
  // interleaving from this process; cross-process risk is accepted — single
  // user runs this locally).
  fs.appendFileSync(target, body, "utf-8");
}

// Cap user-supplied text to keep markdown table rows from blowing up.
function sanitizeCell(input: string, limit: number): string {
  return (input ?? "")
    .replace(/[\r\n\t|]/g, " ")
    .trim()
    .slice(0, limit);
}

// ---- gallery.jsonl ----------------------------------------------------------

export interface GalleryEntry {
  id: string;
  kind: "image" | "video";
  model: string;
  tool: string;
  url: string;
  poster?: string;
  prompt: string;
  params: Record<string, unknown>;
  brief_id?: string;
  aspect_tag?: string;     // "2:3-one-sheet" / "16:9-banner" / "1:1-social" / "9:16-story" / "motion-XYZ"
  story_title?: string;
  genre?: string;
  director_anchor?: string;
  elapsed_s: number;
  ts: string;
}

function galleryPath(): string {
  return path.join(studioDir(), "gallery.jsonl");
}

export function appendGallery(entry: GalleryEntry): Promise<void> {
  const dir = studioDir();
  fs.mkdirSync(dir, { recursive: true });
  const target = galleryPath();
  return withLock(target, () => {
    atomicAppendFileSync(target, JSON.stringify(entry) + "\n");
  });
}

export function loadGallery(limit = 500): GalleryEntry[] {
  const p = galleryPath();
  if (!fs.existsSync(p)) return [];
  const raw = fs.readFileSync(p, "utf-8");
  const entries: GalleryEntry[] = [];
  for (const line of raw.split("\n")) {
    if (!line.trim()) continue;
    try {
      entries.push(JSON.parse(line));
    } catch {
      /* skip bad line */
    }
  }
  entries.sort((a, b) => (b.ts < a.ts ? -1 : 1));
  return entries.slice(0, limit);
}

// ---- briefs.jsonl -----------------------------------------------------------

export interface PosterBrief {
  id: string;
  story_title: string;
  logline: string;
  tagline?: string;
  genre: string;
  director_anchor: string;
  key_object: string;
  typography?: {
    title?: string;          // actual text to render
    case?: "all-caps" | "title-case" | "mixed";
    named_style?: string;    // e.g. "condensed Chinese display gothic"
    placement?: string;      // e.g. "bottom-center safe zone"
  };
  aspect?: string;           // single-aspect; multi-aspect goes through expand_all
  quality?: string;          // high / medium / low
  vault_ref?: string;        // path to the 视觉风格.md if used
  created: string;
}

function briefsPath(): string {
  return path.join(studioDir(), "briefs.jsonl");
}

export function appendBrief(brief: PosterBrief): Promise<void> {
  const dir = studioDir();
  fs.mkdirSync(dir, { recursive: true });
  const target = briefsPath();
  return withLock(target, () => {
    atomicAppendFileSync(target, JSON.stringify(brief) + "\n");
  });
}

export function loadBriefs(limit = 200): PosterBrief[] {
  const p = briefsPath();
  if (!fs.existsSync(p)) return [];
  const raw = fs.readFileSync(p, "utf-8");
  const items: PosterBrief[] = [];
  for (const line of raw.split("\n")) {
    if (!line.trim()) continue;
    try {
      items.push(JSON.parse(line));
    } catch {
      /* skip bad line */
    }
  }
  items.sort((a, b) => (b.created < a.created ? -1 : 1));
  return items.slice(0, limit);
}

// ---- 图片URL.md / 视频URL.md registration tables ----------------------------
//
// Per vault CLAUDE.md §"图片/视频生成工作流":
//   Header: 日期 | 描述 | 模型 | COS URL
//   Then a preview section below.
// We append rows; never rewrite existing ones.

function registrationPath(kind: "image" | "video"): string {
  const base = attachmentsDir();
  if (!base) return "";
  return path.join(base, kind === "video" ? "视频URL.md" : "图片URL.md");
}

function ensureRegistrationFile(p: string, kind: "image" | "video"): void {
  if (fs.existsSync(p)) return;
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const title = kind === "video" ? "视频 URL 登记表" : "图片 URL 登记表";
  const header = `---\ntags: [媒体登记, ${kind === "video" ? "视频" : "图片"}, COS]\ncreated: ${new Date().toISOString().slice(0, 10)}\n---\n\n# ${title}\n\n> 由 poster-studio-web 自动登记。**只追加,不删旧**。\n\n## 登记表\n\n| 日期 | 描述 | 模型 | COS URL |\n|------|------|------|---------|\n\n## 预览区\n`;
  fs.writeFileSync(p, header, "utf-8");
}

/**
 * Append one row to the registration table + a preview block below.
 * Serialized per-path; atomic write (.tmp + rename).
 */
export async function registerMedia(args: {
  kind: "image" | "video";
  url: string;
  description: string;
  model: string;
  poster?: string;
}): Promise<string | null> {
  const p = registrationPath(args.kind);
  if (!p) return null;
  ensureRegistrationFile(p, args.kind);
  const date = new Date().toISOString().slice(0, 16).replace("T", " ");
  const desc = sanitizeCell(args.description, 500) || "(无描述)";
  const model = sanitizeCell(args.model, 100) || "?";
  const url = sanitizeCell(args.url, 2048);
  const poster = args.poster ? sanitizeCell(args.poster, 2048) : undefined;
  const row = `| ${date} | ${desc} | ${model} | ${url} |\n`;

  await withLock(p, () => {
    const existing = fs.readFileSync(p, "utf-8");
    // Robust marker match — vault may have evolved from "## 预览" (older video-studio)
    // to "## 预览区" (current). Match either, prefer the earliest occurrence.
    const candidates = ["\n## 预览区\n", "\n## 预览\n"];
    let idx = -1;
    let marker = candidates[0];
    for (const cand of candidates) {
      const where = existing.indexOf(cand);
      if (where !== -1 && (idx === -1 || where < idx)) {
        idx = where;
        marker = cand;
      }
    }
    let preview: string;
    if (args.kind === "image") {
      preview = `\n### ${date} · ${desc}\n\n![](${url})\n`;
    } else if (poster) {
      preview = `\n### ${date} · ${desc}\n\n<video controls poster="${poster}" src="${url}" width="640"></video>\n`;
    } else {
      preview = `\n### ${date} · ${desc}\n\n<video controls src="${url}" width="640"></video>\n`;
    }
    let next: string;
    if (idx === -1) {
      next = existing + row + candidates[0] + preview;
    } else {
      const head = existing.slice(0, idx);
      const tail = existing.slice(idx + marker.length);
      next = head + row + marker + tail + preview;
    }
    atomicWriteFileSync(p, next);
  });
  return p;
}

// ---- vault 视觉风格.md scanning --------------------------------------------

export interface VaultStyleNote {
  path: string;             // relative to VAULT_ROOT
  ip?: string;              // inferred IP folder name
  story?: string;           // inferred story name
  title?: string;           // H1 of the doc
  director_anchor?: string;
  palette_hint?: string;
}

/**
 * Walk vault and find files whose name ends with 视觉风格.md
 * (e.g. 筹码视觉风格.md, 跑鞋视觉风格.md, or plain 视觉风格.md).
 * We look under:
 *   - 1-项目 Projects/<IP>/<story>/视觉风格.md
 *   - 2-领域 Areas/<IP>-IP/.../视觉风格.md
 * Returns up to 50 hits.
 */
export function listVaultStyleNotes(vaultRoot: string): VaultStyleNote[] {
  if (!vaultRoot) return [];
  const candidates = [
    path.join(vaultRoot, "1-项目 Projects"),
    path.join(vaultRoot, "2-领域 Areas"),
  ];
  const hits: VaultStyleNote[] = [];
  for (const root of candidates) {
    if (!fs.existsSync(root)) continue;
    walkFindSuffix(root, "视觉风格.md", (full) => {
      if (hits.length >= 50) return;
      const rel = path.relative(vaultRoot, full);
      const parts = rel.split(path.sep);
      let ip: string | undefined;
      let story: string | undefined;
      if (parts[0] === "1-项目 Projects") {
        ip = parts[1];
        story = parts[2];
      } else if (parts[0] === "2-领域 Areas") {
        ip = parts[1]?.replace(/-IP$/, "");
        // story may be deeper, fallback to nothing
      }
      let title: string | undefined;
      let director_anchor: string | undefined;
      let palette_hint: string | undefined;
      try {
        const raw = fs.readFileSync(full, "utf-8").slice(0, 6000);
        const h1m = raw.match(/^#\s+(.+)$/m);
        if (h1m) title = h1m[1].trim();
        // Loose extraction
        const dm = raw.match(/导演锚[:：]\s*([^\n]+)/);
        if (dm) director_anchor = dm[1].trim().slice(0, 100);
        const pm = raw.match(/色温[^\n]*[:：]\s*([^\n]+)/);
        if (pm) palette_hint = pm[1].trim().slice(0, 120);
      } catch {
        /* ignore */
      }
      hits.push({ path: rel, ip, story, title, director_anchor, palette_hint });
    });
    if (hits.length >= 50) break;
  }
  return hits;
}

/**
 * Read one 视觉风格.md and return its content for client-side display
 * (text only — let the client / LLM extract more if needed).
 */
export function readVaultStyleNote(
  vaultRoot: string,
  relPath: string,
): { ok: true; content: string } | { ok: false; error: string } {
  // Guardrail: relPath must NOT escape vault. Reject if it contains "..".
  if (relPath.includes("..") || path.isAbsolute(relPath)) {
    return { ok: false, error: "invalid path" };
  }
  const full = path.join(vaultRoot, relPath);
  // Belt-and-suspenders: full must stay under vaultRoot
  if (!full.startsWith(vaultRoot + path.sep) && full !== vaultRoot) {
    return { ok: false, error: "path escapes vault" };
  }
  if (!fs.existsSync(full)) return { ok: false, error: "not found" };
  try {
    const content = fs.readFileSync(full, "utf-8");
    return { ok: true, content };
  } catch (e) {
    return { ok: false, error: (e as Error).message };
  }
}

// Recursive walk, depth-limited, cycle-safe-enough for vault use.
// Matches any file whose name ends with `suffix` (so 筹码视觉风格.md matches "视觉风格.md").
function walkFindSuffix(root: string, suffix: string, hit: (full: string) => void, depth = 0): void {
  if (depth > 8) return;
  let entries: fs.Dirent[] = [];
  try {
    entries = fs.readdirSync(root, { withFileTypes: true });
  } catch {
    return;
  }
  for (const e of entries) {
    const full = path.join(root, e.name);
    if (e.isDirectory()) {
      if (e.name.startsWith(".")) continue;
      if (e.name.startsWith("_")) continue;      // skip _v1_backup, _archive, etc.
      if (e.name === "node_modules" || e.name === ".git") continue;
      if (e.name === "归档" || e.name === "archives" || e.name === "backups") continue;
      walkFindSuffix(full, suffix, hit, depth + 1);
    } else if (e.isFile()) {
      if (e.name.endsWith(suffix)) hit(full);
    }
  }
}

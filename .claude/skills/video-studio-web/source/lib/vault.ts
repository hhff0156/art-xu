/**
 * Vault file I/O — characters.json + gallery.jsonl, plus 视频URL.md / 图片URL.md
 * registration tables defined by vault CLAUDE.md §媒体工作流.
 */

import fs from "node:fs";
import path from "node:path";
import { studioDir, attachmentsDir } from "./config";

// ── per-path write lock chain (serialize concurrent writers / double-clicks) ──
const _writeLocks = new Map<string, Promise<void>>();
function withLock<T>(target: string, fn: () => Promise<T> | T): Promise<T> {
  const prev = _writeLocks.get(target) ?? Promise.resolve();
  const next = prev.then(async () => fn());
  _writeLocks.set(target, next.then(() => undefined, () => undefined));
  return next;
}

function atomicWriteFileSync(target: string, body: string): void {
  const tmp = target + ".tmp";
  fs.writeFileSync(tmp, body, "utf-8");
  fs.renameSync(tmp, target);
}

function sanitizeCell(input: string, limit: number): string {
  return (input ?? "")
    .replace(/[\r\n\t|]/g, " ")
    .trim()
    .slice(0, limit);
}

// ---- characters.json -----------------------------------------------------

export interface CharacterCard {
  id: string;
  name: string;
  description: string;
  reference_image_url?: string;
  tags?: string[];
  created: string;
}

function charactersPath(): string {
  return path.join(studioDir(), "characters.json");
}

export function loadCharacters(): CharacterCard[] {
  const p = charactersPath();
  if (!fs.existsSync(p)) return [];
  try {
    const raw = fs.readFileSync(p, "utf-8");
    const arr = JSON.parse(raw);
    return Array.isArray(arr) ? arr : [];
  } catch {
    return [];
  }
}

export function saveCharacters(list: CharacterCard[]): Promise<void> {
  const dir = studioDir();
  fs.mkdirSync(dir, { recursive: true });
  const target = charactersPath();
  return withLock(target, () => {
    atomicWriteFileSync(target, JSON.stringify(list, null, 2));
  });
}

// ---- gallery.jsonl -------------------------------------------------------

export interface GalleryEntry {
  id: string;
  kind: "image" | "video";
  model: string;
  tool: string;
  url: string;
  poster?: string;
  prompt: string;
  params: Record<string, unknown>;
  characters?: string[];
  elapsed_s: number;
  ts: string;
}

function galleryPath(): string {
  return path.join(studioDir(), "gallery.jsonl");
}

/** Append a single entry. Creates the file/dir if needed. Serialized per-path. */
export function appendGallery(entry: GalleryEntry): Promise<void> {
  const dir = studioDir();
  fs.mkdirSync(dir, { recursive: true });
  const target = galleryPath();
  return withLock(target, () => {
    fs.appendFileSync(target, JSON.stringify(entry) + "\n", "utf-8");
  });
}

/** Read full gallery, newest first. */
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

// ---- 视频URL.md / 图片URL.md registration tables -------------------------
//
// Format defined by vault CLAUDE.md §"图片/视频生成工作流":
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
  const header = `---\ntags: [media-registry, ${kind}]\n---\n\n# ${title}\n\n> 由 video-studio-web 自动登记。**只追加,不删旧**。\n\n## 表格\n\n| 日期 | 描述 | 模型 | COS URL |\n|---|---|---|---|\n\n## 预览\n`;
  fs.writeFileSync(p, header, "utf-8");
}

/**
 * Append one row to the kind's registration table + a preview block below.
 * Returns the path written, or null if attachments dir isn't configured.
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
    // Insert row before "## 预览" so the table stays grouped
    const existing = fs.readFileSync(p, "utf-8");
    // Robust marker match — the vault file may carry both "## 预览" (older
    // video-studio template) and "## 预览区" (current canonical, per CLAUDE.md
    // §媒体工作流). Match either and anchor to the EARLIEST occurrence so rows
    // land at the top of the registry, not at a stray marker further down.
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

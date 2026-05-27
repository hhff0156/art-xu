/**
 * Vault file I/O — characters.json + gallery.jsonl, plus 视频URL.md / 图片URL.md
 * registration tables defined by vault CLAUDE.md §媒体工作流.
 */

import fs from "node:fs";
import path from "node:path";
import { studioDir, attachmentsDir } from "./config";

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

export function saveCharacters(list: CharacterCard[]): void {
  const dir = studioDir();
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(charactersPath(), JSON.stringify(list, null, 2), "utf-8");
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

/** Append a single entry. Creates the file/dir if needed. */
export function appendGallery(entry: GalleryEntry): void {
  const dir = studioDir();
  fs.mkdirSync(dir, { recursive: true });
  fs.appendFileSync(galleryPath(), JSON.stringify(entry) + "\n", "utf-8");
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
 */
export function registerMedia(args: {
  kind: "image" | "video";
  url: string;
  description: string;
  model: string;
  poster?: string;
}): string | null {
  const p = registrationPath(args.kind);
  if (!p) return null;
  ensureRegistrationFile(p, args.kind);
  const date = new Date().toISOString().slice(0, 16).replace("T", " ");
  const desc = args.description.replace(/\|/g, "/").replace(/\n/g, " ").trim().slice(0, 80) || "(无描述)";
  const row = `| ${date} | ${desc} | ${args.model} | ${args.url} |\n`;
  // Insert row before "## 预览" so the table stays grouped
  const existing = fs.readFileSync(p, "utf-8");
  const marker = "\n## 预览\n";
  const idx = existing.indexOf(marker);
  let preview: string;
  if (args.kind === "image") {
    preview = `\n### ${date} · ${desc}\n\n![](${args.url})\n`;
  } else if (args.poster) {
    preview = `\n### ${date} · ${desc}\n\n<video controls poster="${args.poster}" src="${args.url}" width="640"></video>\n`;
  } else {
    preview = `\n### ${date} · ${desc}\n\n<video controls src="${args.url}" width="640"></video>\n`;
  }
  let next: string;
  if (idx === -1) {
    next = existing + row + marker + preview;
  } else {
    const head = existing.slice(0, idx);
    const tail = existing.slice(idx + marker.length);
    next = head + row + marker + tail + preview;
  }
  fs.writeFileSync(p, next, "utf-8");
  return p;
}

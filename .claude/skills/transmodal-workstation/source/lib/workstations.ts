/**
 * The left-rail launcher list ("工作台" entries).
 *
 * Each entry is just a bookmark to a local app on its own port. The transmodal
 * workstation (this app, :3000) is the hub; the rail links out to the sibling
 * apps the team runs locally. Persisted server-side as JSON so create/delete
 * survives browser clears and is shared across browsers on this host.
 *
 * Storage: {runtimeDir}/workstations.json  (see lib/runtime.ts)
 */
import { promises as fs } from "node:fs";
import path from "node:path";
import { runtimeDir } from "./runtime";

/** chat = supports multi-session via #conv= deep-links (this app, song-master).
 *  app  = a single page / form UI with no session concept (poster, video…). */
export type WsKind = "chat" | "app";
/** main = the four pinned entries; other = the "其他工作台" group + user-added. */
export type WsGroup = "main" | "other";

export interface Workstation {
  id: string;
  label: string;
  emoji: string;
  url: string;
  group: WsGroup;
  kind: WsKind;
}

// First-run defaults. Ports follow the single-source-of-truth PORT-REGISTRY
// (20_Members/marx/skills-board/PORT-REGISTRY.md):
//   3000 transmodal-workstation (hub, this app), 3010 poster-studio-web,
//   3020 video-studio-web, 3030 skills-board (python serve.py), 8731
//   skills-frontend 文案工作台. song-master 没有自己的端口,复用 hub 的
//   /s/[skill] 路由(同一份 ChatView,新会话/清空当前/auto-invoke 全免费),
//   所以也不占用 PORT-REGISTRY。
// Order here = render order in the rail.
const SEED: Workstation[] = [
  { id: "skills-board", label: "skills 看板", emoji: "🛠", url: "http://localhost:3030", group: "main", kind: "app" },
  { id: "copywriting", label: "文案工作台", emoji: "✍️", url: "http://localhost:8731", group: "main", kind: "app" },
  { id: "video", label: "视频工作台", emoji: "🎬", url: "http://localhost:3020", group: "main", kind: "app" },
  { id: "poster", label: "海报工作台", emoji: "🖼", url: "http://localhost:3010", group: "main", kind: "app" },
  // 主题曲大师 chat 壳:直接复用 hub 的 /s/jingle-master 路由(ChatView 自带
  // 「+ 新会话」「清空当前」「重置会话」三键),不需要为它新开服务器和端口。
  { id: "song-master", label: "主题曲大师", emoji: "🎵", url: "http://localhost:3000/s/jingle-master", group: "other", kind: "chat" },
];

function dataFile(): string {
  return path.join(runtimeDir(), "workstations.json");
}

/** Read the list. Seeds the file on first run. Never throws on a corrupt /
 *  legacy file — falls back to SEED for display without clobbering the file. */
export async function readWorkstations(): Promise<Workstation[]> {
  const file = dataFile();
  let raw: string;
  try {
    raw = await fs.readFile(file, "utf8");
  } catch (e) {
    if ((e as NodeJS.ErrnoException).code === "ENOENT") {
      await writeWorkstations(SEED);
      return [...SEED];
    }
    throw e;
  }
  try {
    const parsed = JSON.parse(raw);
    const list = Array.isArray(parsed) ? parsed : parsed?.workstations;
    if (Array.isArray(list)) return list as Workstation[];
  } catch {
    /* fall through */
  }
  // Unparseable / wrong shape: don't destroy whatever the user has on disk;
  // just show defaults until they fix or overwrite it via the UI.
  return [...SEED];
}

/** Atomic-ish write (tmp + rename), matching api/chat/persist's pattern. */
export async function writeWorkstations(list: Workstation[]): Promise<void> {
  const file = dataFile();
  await fs.mkdir(path.dirname(file), { recursive: true });
  const payload = JSON.stringify({ workstations: list }, null, 2);
  const tmp = `${file}.tmp-${process.pid}-${Date.now()}`;
  await fs.writeFile(tmp, payload, "utf8");
  try {
    await fs.rename(tmp, file);
  } catch (e) {
    if ((e as NodeJS.ErrnoException).code === "ENOENT") {
      await fs.writeFile(file, payload, "utf8");
    } else {
      throw e;
    }
  }
}

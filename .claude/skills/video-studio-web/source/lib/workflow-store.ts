/**
 * Canvas workflow persistence (P3 · dual-storage).
 *
 *   canonical → {studioDir}/workflows/{name}.json   (full React Flow nodes+edges; app source of truth)
 *   mirror    → 20_Members/{user}/video-canvas/{name}.canvas  (Obsidian JSON Canvas; VISIBLE so it
 *               opens natively in Obsidian — the dot-folder studioDir is hidden from Obsidian)
 *
 * The .canvas is a one-way view (regenerated from the json on every save); never
 * the source of truth, to avoid two-way sync conflicts.
 */
import fs from "node:fs";
import path from "node:path";
import { config, studioDir } from "./config";
import { toObsidianCanvas, type CanvasExportNode } from "./canvas";

/** Strip path-traversal / cross-platform-illegal chars. Allows CJK + space + - _ . */
export function safeName(name: string): string {
  const n = (name || "")
    .replace(/[/\\:*?"<>|]/g, "")
    .replace(/\.\.+/g, ".")
    .replace(/\s+/g, " ")
    .trim()
    .slice(0, 60);
  return n || "未命名工作流";
}

function workflowsDir(): string {
  return path.join(studioDir(), "workflows");
}
function canvasMirrorDir(): string {
  if (!config.vaultRoot || !config.studioUser) return "";
  return path.join(config.vaultRoot, "20_Members", config.studioUser, "video-canvas");
}

function atomicWrite(target: string, body: string): void {
  fs.writeFileSync(target + ".tmp", body, "utf-8");
  fs.renameSync(target + ".tmp", target);
}

export interface SavedWorkflow {
  name: string;
  nodes: unknown[];
  edges: unknown[];
  updated: string;
}

export function listWorkflows(): Array<{ name: string; updated: string }> {
  const dir = workflowsDir();
  if (!fs.existsSync(dir)) return [];
  return fs
    .readdirSync(dir)
    .filter((f) => f.endsWith(".json"))
    .map((f) => {
      let updated = "";
      try {
        updated = JSON.parse(fs.readFileSync(path.join(dir, f), "utf-8")).updated || "";
      } catch { /* ignore */ }
      return { name: f.replace(/\.json$/, ""), updated };
    })
    .sort((a, b) => (b.updated < a.updated ? -1 : 1));
}

export function loadWorkflow(name: string): SavedWorkflow | null {
  const p = path.join(workflowsDir(), safeName(name) + ".json");
  if (!fs.existsSync(p)) return null;
  try {
    return JSON.parse(fs.readFileSync(p, "utf-8"));
  } catch {
    return null;
  }
}

export function saveWorkflow(name: string, nodes: unknown[], edges: unknown[]): { name: string; json: string; canvas: string | null } {
  const sn = safeName(name);
  const dir = workflowsDir();
  fs.mkdirSync(dir, { recursive: true });
  const wf: SavedWorkflow = { name: sn, nodes, edges, updated: new Date().toISOString() };
  const jsonPath = path.join(dir, sn + ".json");
  atomicWrite(jsonPath, JSON.stringify(wf, null, 2));

  // Obsidian-visible .canvas mirror (best-effort)
  let canvasPath: string | null = null;
  const mdir = canvasMirrorDir();
  if (mdir) {
    try {
      fs.mkdirSync(mdir, { recursive: true });
      const cv = toObsidianCanvas(nodes as CanvasExportNode[], edges as Array<{ source: string; target: string }>, { name: sn, generatedAt: wf.updated });
      const cp = path.join(mdir, sn + ".canvas");
      atomicWrite(cp, JSON.stringify(cv, null, 2));
      canvasPath = cp;
    } catch {
      canvasPath = null;
    }
  }
  return { name: sn, json: jsonPath, canvas: canvasPath };
}

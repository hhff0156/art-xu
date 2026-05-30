/**
 * Pure helpers for the node-canvas workflow tab.
 * No React / no DOM here — keep it unit-testable and shareable with the (future)
 * /api/canvas persistence route.
 */

export type NodeVariant = "prompt" | "t2i" | "i2v" | "veo" | "char" | "concat";

export interface StudioNodeData {
  variant: NodeVariant;
  prompt: string;
  params: Record<string, unknown>;
  status: "idle" | "running" | "done" | "error";
  resultUrl?: string;
  resultKind?: "image" | "video";
  poster?: string;
  taskId?: string;
  error?: string;
  characterId?: string; // for char node (P4) — which character card
  characterUrl?: string; // for char node (P4) — its reference image URL
  // React Flow requires node.data to be an index-able record
  [k: string]: unknown;
}

export interface VariantMeta {
  label: string;
  model: string;
  icon: string;
  accent: string;
  kind: "image" | "video" | "none";
  hasIn: boolean;
  hasOut: boolean;
  generatable: boolean;
}

// Colors keyed to the Mercury palette (globals.css) + a couple of cool accents.
export const VARIANT_META: Record<NodeVariant, VariantMeta> = {
  prompt: { label: "提示词", model: "文本", icon: "✎", accent: "#6b665e", kind: "none", hasIn: false, hasOut: true, generatable: false },
  t2i: { label: "文生图", model: "GPT-image-2", icon: "🖼", accent: "#c8722a", kind: "image", hasIn: true, hasOut: true, generatable: true },
  i2v: { label: "图/文生视频", model: "Seedance 2.0", icon: "🎞", accent: "#b8651c", kind: "video", hasIn: true, hasOut: true, generatable: true },
  veo: { label: "Veo 8s", model: "Veo 3.1", icon: "🎬", accent: "#5a7d8a", kind: "video", hasIn: true, hasOut: true, generatable: true },
  char: { label: "角色参考", model: "参考图", icon: "👤", accent: "#5a8a3a", kind: "image", hasIn: false, hasOut: true, generatable: false },
  concat: { label: "拼接合成", model: "ffmpeg", icon: "✂", accent: "#1a1814", kind: "video", hasIn: true, hasOut: true, generatable: false },
};

export function defaultParams(v: NodeVariant): Record<string, unknown> {
  switch (v) {
    case "t2i": return { size: "1536x1024" };
    case "i2v": return { duration: 5, resolution: "720p", ratio: "16:9" };
    case "veo": return { fast: true, landscape: true };
    default: return {};
  }
}

interface NodeLite { id: string; data: { variant: NodeVariant } }
interface EdgeLite { source: string; target: string }

/** Kahn topological sort. Returns node ids in dependency order; on a cycle, appends leftovers. */
export function topoOrder(nodes: NodeLite[], edges: EdgeLite[]): string[] {
  const indeg = new Map<string, number>();
  const adj = new Map<string, string[]>();
  for (const n of nodes) { indeg.set(n.id, 0); adj.set(n.id, []); }
  for (const e of edges) {
    if (!indeg.has(e.target) || !adj.has(e.source)) continue;
    indeg.set(e.target, (indeg.get(e.target) ?? 0) + 1);
    adj.get(e.source)!.push(e.target);
  }
  const q: string[] = [];
  indeg.forEach((d, id) => { if (d === 0) q.push(id); });
  const out: string[] = [];
  while (q.length) {
    const id = q.shift()!;
    out.push(id);
    for (const t of adj.get(id) ?? []) {
      indeg.set(t, (indeg.get(t) ?? 1) - 1);
      if ((indeg.get(t) ?? 0) === 0) q.push(t);
    }
  }
  if (out.length < nodes.length) for (const n of nodes) if (!out.includes(n.id)) out.push(n.id);
  return out;
}

// Obsidian JSON Canvas color index (1 red,2 orange,3 yellow,4 green,5 cyan,6 purple)
const CANVAS_COLOR: Record<NodeVariant, string> = {
  i2v: "1", prompt: "2", t2i: "3", char: "4", veo: "5", concat: "6",
};

export interface CanvasExportNode {
  id: string; position: { x: number; y: number }; data: StudioNodeData;
}

/** Map the live graph to an Obsidian JSON Canvas v1.0 document (dual-storage mirror, one-way view). */
export function toObsidianCanvas(
  nodes: CanvasExportNode[],
  edges: EdgeLite[],
  meta?: { name?: string; generatedAt?: string },
) {
  // #5 provenance：在 Obsidian 里打开镜像的人需要知道这是单向派生视图，手改会被覆盖。
  const provenance = {
    id: "__provenance__",
    type: "text" as const,
    x: -40, y: -240, width: 380, height: 170, color: "6",
    text: `# 🎬 视频工作流（自动镜像）\n源：${meta?.name ?? "(未命名)"}.json\n生成：${meta?.generatedAt ?? "?"}\n\n⚠️ 单向镜像 · 请勿在此手改\n改 video-studio 画布后「保存」会重生本文件、覆盖手改。`,
  };
  return {
    nodes: [
      provenance,
      ...nodes.map((n) => {
        const m = VARIANT_META[n.data.variant];
        const base = { id: n.id, x: Math.round(n.position.x), y: Math.round(n.position.y), width: 260, color: CANVAS_COLOR[n.data.variant] };
        if (n.data.resultUrl) {
          return { ...base, type: "link", url: n.data.resultUrl, height: 200 };
        }
        return { ...base, type: "text", height: 150, text: `## ${m.icon} ${m.label}\n模型：${m.model}\n${n.data.prompt ?? ""}` };
      }),
    ],
    edges: edges.map((e, i) => ({ id: `e${i}`, fromNode: e.source, fromSide: "right", toNode: e.target, toSide: "left" })),
  };
}

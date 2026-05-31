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

/**
 * Kahn topological sort + cycle report (replaces the old silent leftover-append).
 *   order  = runnable nodes in dependency order
 *   cyclic = ids that never reached indegree 0 (stuck in a cycle) — surfaced, not run silently
 */
export function planRun(nodes: NodeLite[], edges: EdgeLite[]): { order: string[]; cyclic: string[] } {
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
  const order: string[] = [];
  while (q.length) {
    const id = q.shift()!;
    order.push(id);
    for (const t of adj.get(id) ?? []) {
      indeg.set(t, (indeg.get(t) ?? 1) - 1);
      if ((indeg.get(t) ?? 0) === 0) q.push(t);
    }
  }
  const cyclic = order.length < nodes.length
    ? nodes.filter((n) => !order.includes(n.id)).map((n) => n.id)
    : [];
  return { order, cyclic };
}

/** Back-compat shim: dependency order with cyclic nodes appended. Prefer planRun for cycle detection. */
export function topoOrder(nodes: NodeLite[], edges: EdgeLite[]): string[] {
  const { order, cyclic } = planRun(nodes, edges);
  return [...order, ...cyclic];
}

// ── #1b 连接合法性（UI isValidConnection + 服务端建图共用，禁非法边）
type FlowKind = "text" | "image" | "video";
const OUT_KIND: Record<NodeVariant, FlowKind> = {
  prompt: "text", t2i: "image", i2v: "video", veo: "video", char: "image", concat: "video",
};
const ACCEPTS: Record<NodeVariant, FlowKind[]> = {
  prompt: [], char: [], t2i: ["text"], i2v: ["text", "image"], veo: ["text"], concat: ["video"],
};
/** 边 src→dst 是否类型合法（prompt→t2i/i2v/veo；图→i2v；视频→concat）。 */
export function canConnect(src: NodeVariant, dst: NodeVariant): boolean {
  return ACCEPTS[dst]?.includes(OUT_KIND[src]) ?? false;
}

// ── #2 共享上游解析 + 工具决策（UI 与 /api/canvas/run 共用，消除两处重复与漂移）
export interface WorkflowNode {
  id: string;
  variant: NodeVariant;
  prompt?: string;
  params?: Record<string, unknown>;
  characterUrl?: string; // char 节点的参考图（让 Agent API 与 UI 行为一致）
}
export interface NodeResult { url: string; kind: "image" | "video" }

export interface ResolvedInputs {
  prompt: string;        // 上游提示词节点 + 本节点 prompt
  imageUrl?: string;     // 第一个「已就绪」的上游图（t2i 产物 / char 参考）
  pendingImage: boolean; // 连了图源节点但还没出图（用于区分「该 t2v」与「图没好」）
  videoUrls: string[];   // 已就绪的上游视频产物（concat 用）
}

/** 走一个节点的入边，收集它运行所需的输入。纯函数，UI/server 共用。 */
export function resolveInputs(
  targetId: string,
  nodes: WorkflowNode[],
  edges: EdgeLite[],
  results: Record<string, NodeResult | undefined>,
): ResolvedInputs {
  const byId = new Map(nodes.map((n) => [n.id, n]));
  const ins = edges.filter((e) => e.target === targetId).map((e) => e.source);
  const promptParts: string[] = [];
  let imageUrl: string | undefined;
  let pendingImage = false;
  const videoUrls: string[] = [];
  for (const sid of ins) {
    const s = byId.get(sid);
    const r = results[sid];
    if (s?.variant === "prompt") {
      const t = (s.prompt || "").trim();
      if (t) promptParts.push(t);
    }
    if (r?.kind === "image") { imageUrl ??= r.url; }
    else if (r?.kind === "video") { videoUrls.push(r.url); }
    else if (s?.variant === "char") { if (s.characterUrl) imageUrl ??= s.characterUrl; else pendingImage = true; }
    else if (s?.variant === "t2i") { pendingImage = true; } // 连了图节点但还没出图
  }
  const self = byId.get(targetId);
  const prompt = [...promptParts, (self?.prompt || "").trim()].filter(Boolean).join("\n");
  return { prompt, imageUrl, pendingImage, videoUrls };
}

export type GenTool = "generate_image" | "text_to_video" | "image_to_video" | "veo_text_to_video";
export type ToolDecision =
  | { ok: true; tool: GenTool; imageUrl?: string }
  | { ok: false; error: string };

/**
 * #1a 决定生成工具 —— 禁止静默 i2v→t2v 降级。
 *   i2v + 上游图已就绪      → image_to_video
 *   i2v + 连了图但没就绪    → 报错（先跑上游图），不偷偷降级
 *   i2v + 完全没连图        → text_to_video（本节点本就是「图/文生视频」）
 */
export function decideTool(variant: NodeVariant, inputs: ResolvedInputs): ToolDecision {
  switch (variant) {
    case "t2i":
      if (!inputs.prompt) return { ok: false, error: "文生图缺少提示词" };
      return { ok: true, tool: "generate_image" };
    case "veo":
      if (!inputs.prompt) return { ok: false, error: "Veo 缺少提示词" };
      return { ok: true, tool: "veo_text_to_video" };
    case "i2v":
      if (inputs.imageUrl) return { ok: true, tool: "image_to_video", imageUrl: inputs.imageUrl };
      if (inputs.pendingImage) return { ok: false, error: "上游图节点还没出图——先跑它再跑本节点（不静默降级为文生视频）" };
      if (!inputs.prompt) return { ok: false, error: "文/图生视频缺少提示词，且无上游图" };
      return { ok: true, tool: "text_to_video" };
    default:
      return { ok: false, error: `节点类型 ${variant} 不可直接生成` };
  }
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

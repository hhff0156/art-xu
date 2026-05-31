/**
 * POST /api/canvas/run — server-side ("headless") run of a node-canvas workflow.
 *
 * The LibTV-style Agent API: an external agent (OpenClaw, cron, curl) POSTs a
 * workflow graph and gets back the generated COS URLs with NO browser involved.
 * Reuses the same vault-media MCP + gallery + daily budget cap as the UI.
 *
 * Body:  { workflow: { nodes: WfNode[], edges: WfEdge[] }, source?: string }
 *        WfNode = { id, variant: prompt|t2i|i2v|veo|char|concat, prompt?, params?, resultUrl? }
 *        WfEdge = { source, target }
 * Reply: { ok, ran:[{nodeId,tool,kind,url,costUsd}], results:[...], stoppedReason?, budget }
 *
 * Every paid step is budget-checked BEFORE firing; if the daily cap would be
 * exceeded the run stops and returns partial results.
 */
import { NextResponse } from "next/server";
import { callMcpTool, extractMediaUrl } from "@/lib/vault-media";
import { appendGallery, registerMedia } from "@/lib/vault";
import { checkBudget, recordSpend, readBudget } from "@/lib/budget";
import { urlToCompressedBase64 } from "@/lib/media-bridge";
import { planRun, resolveInputs, decideTool, VARIANT_META, type NodeVariant, type WorkflowNode, type NodeResult } from "@/lib/canvas";
import { composeClips } from "@/lib/compose";
import path from "node:path";
import os from "node:os";

export const dynamic = "force-dynamic";
export const maxDuration = 600;

interface WfNode { id: string; variant: NodeVariant; prompt?: string; params?: Record<string, unknown>; resultUrl?: string; characterUrl?: string; }
interface WfEdge { source: string; target: string; }

const TOOL_TO_MODEL: Record<string, string> = {
  generate_image: "GPT-image-2",
  text_to_video: "Seedance 2.0",
  image_to_video: "Seedance 2.0",
  veo_text_to_video: "Veo 3.1",
};

export async function POST(req: Request) {
  let body: { workflow?: { nodes: WfNode[]; edges: WfEdge[] }; nodes?: WfNode[]; edges?: WfEdge[]; source?: string; register?: boolean };
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  const nodes = body.workflow?.nodes ?? body.nodes ?? [];
  const edges = body.workflow?.edges ?? body.edges ?? [];
  const source = body.source ?? "agent";
  const register = body.register === true; // #4 默认 false：agent 跑整张图不该给每个中间产物写永久表行
  if (!Array.isArray(nodes) || nodes.length === 0) {
    return NextResponse.json({ error: "workflow.nodes required" }, { status: 400 });
  }

  const byId = new Map(nodes.map((n) => [n.id, n]));
  const results: Record<string, { nodeId: string; tool: string; kind: "image" | "video"; url: string; costUsd: number; model: string }> = {};
  // Seed any pre-supplied results (e.g. a char/reference node with a fixed image URL)
  for (const n of nodes) {
    if (n.resultUrl) {
      results[n.id] = { nodeId: n.id, tool: "(provided)", kind: VARIANT_META[n.variant]?.kind === "video" ? "video" : "image", url: n.resultUrl, costUsd: 0, model: "—" };
    }
  }

  const wfNodes: WorkflowNode[] = nodes.map((n) => ({ id: n.id, variant: n.variant, prompt: n.prompt, params: n.params, characterUrl: n.characterUrl }));
  const { order, cyclic } = planRun(nodes.map((n) => ({ id: n.id, data: { variant: n.variant } })), edges);
  const ran: Array<{ nodeId: string; tool: string; kind: string; url: string; costUsd: number }> = [];
  let stoppedReason: string | undefined;
  if (cyclic.length) stoppedReason = `工作流有环，未运行环内节点：${cyclic.join(", ")}`;

  for (const id of order) {
    const n = byId.get(id);
    if (!n) continue;
    const inputs = resolveInputs(id, wfNodes, edges, results as Record<string, NodeResult | undefined>);

    // Concat node → local ffmpeg (free). Upstream video URLs via shared resolveInputs.
    if (n.variant === "concat") {
      if (inputs.videoUrls.length < 1) continue;
      try {
        const outId = `${id}-${Date.now()}`;
        const cr = await composeClips({ urls: inputs.videoUrls, outId, publicDir: path.join(process.cwd(), "public", "composed"), tmpDir: path.join(os.tmpdir(), "video-studio-compose", outId) });
        results[id] = { nodeId: id, tool: "compose", kind: "video", url: cr.publicUrl, costUsd: 0, model: "ffmpeg concat" };
        ran.push({ nodeId: id, tool: "compose", kind: "video", url: cr.publicUrl, costUsd: 0 });
      } catch (e) {
        stoppedReason = `node ${id}: 拼接失败 ${(e as Error).message}`;
        break;
      }
      continue;
    }

    const meta = VARIANT_META[n.variant];
    if (!meta || !meta.generatable) continue;

    // Shared core: decide tool (NO silent i2v→t2v downgrade — same semantics as UI).
    const decision = decideTool(n.variant, inputs);
    if (!decision.ok) { stoppedReason = `node ${id}: ${decision.error}`; break; }
    const tool = decision.tool;
    const params = n.params ?? {};
    const args: Record<string, unknown> = { ...params, prompt: inputs.prompt };
    if (tool === "image_to_video" && decision.imageUrl) {
      try {
        args.image_base64 = await urlToCompressedBase64(decision.imageUrl);
      } catch (e) {
        stoppedReason = `node ${id}: 取上游图失败 ${(e as Error).message}`;
        break;
      }
    }

    const bud = checkBudget(tool, params);
    if (!bud.ok) {
      stoppedReason = `预算超限，停在 ${id}：${bud.reason}`;
      break;
    }

    try {
      const raw = await callMcpTool(tool, args);
      const url = extractMediaUrl(raw);
      if (!url) {
        stoppedReason = `node ${id}: MCP 未返回媒体 URL`;
        break;
      }
      recordSpend(tool, bud.estUsd, source);
      const kind: "image" | "video" = tool === "generate_image" ? "image" : "video";
      const model = TOOL_TO_MODEL[tool] ?? tool;
      results[id] = { nodeId: id, tool, kind, url, costUsd: bud.estUsd, model };
      ran.push({ nodeId: id, tool, kind, url, costUsd: bud.estUsd });
      try {
        await appendGallery({ id: `${id}-${Date.now()}`, kind, model, tool, url, prompt: inputs.prompt, params, elapsed_s: 0, ts: new Date().toISOString() });
      } catch { /* gallery best-effort */ }
      // #4 仅当显式 register:true 才写永久 URL 表（默认 false）
      if (register) {
        try { await registerMedia({ kind, url, description: inputs.prompt, model }); }
        catch { /* register best-effort */ }
      }
    } catch (e) {
      stoppedReason = `node ${id}: ${(e as Error).message}`;
      break;
    }
  }

  return NextResponse.json({ ok: !stoppedReason, ran, results: Object.values(results), stoppedReason, cyclic, budget: readBudget() });
}

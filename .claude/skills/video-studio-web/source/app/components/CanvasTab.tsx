"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  ReactFlow,
  ReactFlowProvider,
  Background,
  BackgroundVariant,
  Controls,
  MiniMap,
  useNodesState,
  useEdgesState,
  addEdge,
  useReactFlow,
  type Node,
  type Edge,
  type Connection,
} from "@xyflow/react";
import "@xyflow/react/dist/style.css";
import { StudioNode } from "./canvas/StudioNode";
import { CanvasActionsContext } from "./canvas/context";
import {
  VARIANT_META,
  defaultParams,
  topoOrder,
  toObsidianCanvas,
  type NodeVariant,
  type StudioNodeData,
} from "@/lib/canvas";
import type { CharacterCard } from "./CharacterPanel";

const nodeTypes = { studio: StudioNode };

/** Browser-side fetch + canvas compress → base64 (mirrors GenerateForm.urlToCompressedBase64). */
async function urlToCompressedBase64(url: string): Promise<string> {
  const resp = await fetch(url, { mode: "cors" });
  if (!resp.ok) throw new Error(`fetch image ${resp.status}`);
  const blob = await resp.blob();
  const objUrl = URL.createObjectURL(blob);
  try {
    const img = new Image();
    img.crossOrigin = "anonymous";
    await new Promise<void>((res, rej) => {
      img.onload = () => res();
      img.onerror = () => rej(new Error("image decode failed"));
      img.src = objUrl;
    });
    const maxSide = 640;
    let { width, height } = img;
    if (width > maxSide || height > maxSide) {
      if (width >= height) { height = Math.round((height * maxSide) / width); width = maxSide; }
      else { width = Math.round((width * maxSide) / height); height = maxSide; }
    }
    const canvas = document.createElement("canvas");
    canvas.width = width; canvas.height = height;
    const ctx = canvas.getContext("2d");
    if (!ctx) throw new Error("canvas ctx unavailable");
    ctx.drawImage(img, 0, 0, width, height);
    return (canvas.toDataURL("image/jpeg", 0.62).split(",", 2)[1] ?? "");
  } finally {
    URL.revokeObjectURL(objUrl);
  }
}

let idCounter = 1;
const newId = () => `cn${idCounter++}`;

function seedNodes(): Node<StudioNodeData>[] {
  return [
    { id: "seed-p", type: "studio", position: { x: 0, y: 90 }, data: { variant: "prompt", prompt: "赛博朋克雨夜，霓虹倒映在积水路面，低角度电影感推镜，35mm", params: {}, status: "idle" } },
    { id: "seed-i", type: "studio", position: { x: 300, y: 40 }, data: { variant: "t2i", prompt: "", params: defaultParams("t2i"), status: "idle" } },
    { id: "seed-v", type: "studio", position: { x: 600, y: 130 }, data: { variant: "i2v", prompt: "缓慢推近，雨丝飘落，霓虹呼吸闪烁", params: defaultParams("i2v"), status: "idle" } },
  ];
}
function seedEdges(): Edge[] {
  return [
    { id: "se1", source: "seed-p", target: "seed-i", animated: true },
    { id: "se2", source: "seed-i", target: "seed-v", animated: true },
  ];
}

const PALETTE: NodeVariant[] = ["prompt", "t2i", "i2v", "veo", "char", "concat"];

function CanvasInner({ characters }: { characters: CharacterCard[] }) {
  const [nodes, setNodes, onNodesChange] = useNodesState<Node<StudioNodeData>>(seedNodes());
  const [edges, setEdges, onEdgesChange] = useEdgesState<Edge>(seedEdges());
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [toast, setToast] = useState<string | null>(null);
  const wrapRef = useRef<HTMLDivElement>(null);
  const rf = useReactFlow();

  const nodesRef = useRef(nodes); nodesRef.current = nodes;
  const edgesRef = useRef(edges); edgesRef.current = edges;

  const flash = useCallback((m: string) => { setToast(m); window.setTimeout(() => setToast((p) => (p === m ? null : p)), 1900); }, []);

  const patchNode = useCallback((id: string, patch: Partial<StudioNodeData>) => {
    setNodes((ns) => ns.map((n) => (n.id === id ? { ...n, data: { ...n.data, ...patch } } : n)));
  }, [setNodes]);

  const onConnect = useCallback((c: Connection) => {
    setEdges((es) => addEdge({ ...c, animated: true }, es));
  }, [setEdges]);

  /** First upstream node that carries an image (a t2i result or a char reference). */
  const upstreamImageUrl = useCallback((id: string): string | undefined => {
    const ins = edgesRef.current.filter((e) => e.target === id).map((e) => e.source);
    for (const sid of ins) {
      const s = nodesRef.current.find((n) => n.id === sid);
      if (!s) continue;
      if (s.data.resultKind === "image" && s.data.resultUrl) return s.data.resultUrl;
      if (s.data.variant === "char" && s.data.characterUrl) return s.data.characterUrl;
    }
    return undefined;
  }, []);

  const runNode = useCallback(async (id: string) => {
    const node = nodesRef.current.find((n) => n.id === id);
    if (!node) return;
    const v = node.data.variant;
    if (!VARIANT_META[v].generatable) { flash("该节点不需要生成"); return; }
    patchNode(id, { status: "running", error: undefined, resultUrl: undefined });
    try {
      // Prompt flows along edges: prepend text from any directly-connected upstream 提示词 node.
      const upPrompts = edgesRef.current
        .filter((e) => e.target === id)
        .map((e) => nodesRef.current.find((n) => n.id === e.source))
        .filter((s): s is Node<StudioNodeData> => !!s && s.data.variant === "prompt")
        .map((s) => String(s.data.prompt || "").trim())
        .filter(Boolean);
      const prompt = [...upPrompts, String(node.data.prompt || "").trim()].filter(Boolean).join("\n");

      let payload: Record<string, unknown>;
      if (v === "t2i") {
        payload = { tool: "generate_image", prompt, params: node.data.params };
      } else if (v === "veo") {
        payload = { tool: "veo_text_to_video", prompt, params: node.data.params };
      } else {
        // i2v: use upstream image if connected, else fall back to text_to_video
        const imgUrl = upstreamImageUrl(id);
        if (imgUrl) {
          const b64 = await urlToCompressedBase64(imgUrl);
          payload = { tool: "image_to_video", prompt, params: node.data.params, image_base64: b64, poster: imgUrl };
        } else {
          payload = { tool: "text_to_video", prompt, params: node.data.params };
        }
      }
      const res = await fetch("/api/generate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
      const j = await res.json();
      if (j.error) { patchNode(id, { status: "error", error: j.error }); return; }
      patchNode(id, { taskId: j.id, resultKind: j.kind });
    } catch (e) {
      patchNode(id, { status: "error", error: (e as Error).message });
    }
  }, [patchNode, upstreamImageUrl, flash]);

  // Poll running tasks (mirrors Studio's 2s polling)
  useEffect(() => {
    const running = nodes.filter((n) => n.data.status === "running" && n.data.taskId);
    if (running.length === 0) return;
    let cancelled = false;
    const tick = async () => {
      for (const n of running) {
        try {
          const res = await fetch(`/api/tasks/${n.data.taskId}`);
          if (!res.ok) { if (res.status === 404) patchNode(n.id, { status: "error", error: "任务记录丢失(404)，服务可能重启" }); continue; }
          const j = await res.json();
          if (cancelled) return;
          if (j.status === "done") patchNode(n.id, { status: "done", resultUrl: j.url, poster: j.poster, resultKind: j.kind });
          else if (j.status === "error" || j.status === "aborted") patchNode(n.id, { status: "error", error: j.error || j.status });
        } catch { /* transient */ }
      }
    };
    const h = window.setInterval(tick, 2000);
    tick();
    return () => { cancelled = true; window.clearInterval(h); };
  }, [nodes, patchNode]);

  const waitForNode = useCallback((id: string) => new Promise<void>((resolve) => {
    const deadline = Date.now() + 5 * 60 * 1000;
    const check = () => {
      const n = nodesRef.current.find((x) => x.id === id);
      if (!n || n.data.status !== "running" || Date.now() > deadline) return resolve();
      window.setTimeout(check, 500);
    };
    check();
  }), []);

  const runAll = useCallback(async () => {
    flash("开始运行工作流…");
    for (const id of topoOrder(nodesRef.current, edgesRef.current)) {
      const n = nodesRef.current.find((x) => x.id === id);
      if (n && VARIANT_META[n.data.variant].generatable) {
        await runNode(id);
        await waitForNode(id);
      }
    }
    flash("工作流运行结束 ✓");
  }, [runNode, waitForNode, flash]);

  const addNode = useCallback((v: NodeVariant) => {
    const rect = wrapRef.current?.getBoundingClientRect();
    const center = rect
      ? rf.screenToFlowPosition({ x: rect.left + rect.width / 2 + (Math.random() * 80 - 40), y: rect.top + rect.height / 2 + (Math.random() * 80 - 40) })
      : { x: 120, y: 120 };
    const id = newId();
    setNodes((ns) => ns.concat({ id, type: "studio", position: center, data: { variant: v, prompt: "", params: defaultParams(v), status: "idle" } }));
    setSelectedId(id);
    flash("已添加：" + VARIANT_META[v].label);
  }, [rf, setNodes, flash]);

  const deleteSelected = useCallback(() => {
    if (!selectedId) return;
    setNodes((ns) => ns.filter((n) => n.id !== selectedId));
    setEdges((es) => es.filter((e) => e.source !== selectedId && e.target !== selectedId));
    setSelectedId(null);
  }, [selectedId, setNodes, setEdges]);

  const exportCanvas = useCallback(() => {
    const cv = toObsidianCanvas(nodesRef.current, edgesRef.current);
    const blob = new Blob([JSON.stringify(cv, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "video-workflow.canvas";
    a.click();
    URL.revokeObjectURL(a.href);
    flash("已导出 .canvas（拖进 Obsidian 即可打开）");
  }, [flash]);

  const selected = nodes.find((n) => n.id === selectedId) || null;

  const actions = useMemo(() => ({ runNode }), [runNode]);

  return (
    <CanvasActionsContext.Provider value={actions}>
      <style>{CANVAS_CSS}</style>

      {/* toolbar */}
      <div className="rf-toolbar">
        <span className="field-label" style={{ margin: 0 }}>加节点</span>
        <div className="rf-palette">
          {PALETTE.map((v) => (
            <button key={v} className="pill" onClick={() => addNode(v)} title={VARIANT_META[v].model}>
              {VARIANT_META[v].icon} {VARIANT_META[v].label}
            </button>
          ))}
        </div>
        <div style={{ flex: 1 }} />
        <button className="btn btn-primary" onClick={runAll}>▶ 运行全部</button>
        <button className="btn" onClick={exportCanvas}>🧩 导出 .canvas</button>
        <button className="btn" onClick={() => rf.fitView({ padding: 0.2, duration: 300 })}>⤢ 适应</button>
      </div>

      <div className="rf-canvas" ref={wrapRef}>
        <ReactFlow
          nodes={nodes}
          edges={edges}
          nodeTypes={nodeTypes}
          onNodesChange={onNodesChange}
          onEdgesChange={onEdgesChange}
          onConnect={onConnect}
          onNodeClick={(_, n) => setSelectedId(n.id)}
          onPaneClick={() => setSelectedId(null)}
          fitView
          minZoom={0.3}
          maxZoom={2}
          proOptions={{ hideAttribution: false }}
        >
          <Background variant={BackgroundVariant.Dots} gap={22} size={1.2} color="var(--border-strong)" />
          <Controls />
          <MiniMap pannable zoomable nodeColor={(n) => VARIANT_META[(n.data as unknown as StudioNodeData).variant]?.accent ?? "#ccc"} />
        </ReactFlow>

        {/* inspector */}
        <div className="rf-inspector">
          {!selected ? (
            <div className="rf-insp-empty">点击任意节点<br />在此编辑模型与参数</div>
          ) : (
            <Inspector
              node={selected}
              characters={characters}
              onPrompt={(p) => patchNode(selected.id, { prompt: p })}
              onParam={(k, v) => patchNode(selected.id, { params: { ...selected.data.params, [k]: v } })}
              onRun={() => runNode(selected.id)}
              onDelete={deleteSelected}
            />
          )}
        </div>

        {toast && <div className="rf-toast">{toast}</div>}
      </div>

      <p className="text-[11px] mt-2" style={{ color: "var(--ink-soft)" }}>
        拖空白处平移 · 滚轮缩放 · 拖节点移动 · 从右侧 ○ 拖到左侧 ○ 连线 · 「运行全部」按依赖顺序真调 vault-media MCP（图节点产物自动喂给下游视频节点）
      </p>
    </CanvasActionsContext.Provider>
  );
}

function Inspector({ node, characters, onPrompt, onParam, onRun, onDelete }: {
  node: Node<StudioNodeData>;
  characters: CharacterCard[];
  onPrompt: (p: string) => void;
  onParam: (k: string, v: unknown) => void;
  onRun: () => void;
  onDelete: () => void;
}) {
  const d = node.data;
  const m = VARIANT_META[d.variant];
  return (
    <>
      <div style={{ display: "flex", alignItems: "center", gap: 8, paddingBottom: 9, borderBottom: "1px solid var(--border)" }}>
        <span className="rf-node-ico" style={{ background: "var(--surface-sunken)" }}>{m.icon}</span>
        <div style={{ flex: 1 }}>
          <div style={{ fontSize: 13, fontWeight: 600 }}>{m.label}</div>
          <div style={{ fontSize: 9, fontFamily: "var(--font-mono)", color: "var(--ink-soft)" }}>{m.model} · {node.id}</div>
        </div>
      </div>

      <div>
        <label className="field-label">提示词 / 描述</label>
        <textarea className="field-textarea" rows={3} value={d.prompt} onChange={(e) => onPrompt(e.target.value)} style={{ fontSize: 12, minHeight: 64 }} />
      </div>

      {d.variant === "t2i" && (
        <Field label="尺寸"><Select value={String(d.params.size ?? "1536x1024")} opts={["1024x1024", "1536x1024", "1024x1536"]} onChange={(v) => onParam("size", v)} /></Field>
      )}
      {d.variant === "i2v" && (
        <>
          <Field label="时长 (s)"><Select value={String(d.params.duration ?? 5)} opts={["4", "5", "6", "8", "10"]} onChange={(v) => onParam("duration", Number(v))} /></Field>
          <Field label="分辨率"><Select value={String(d.params.resolution ?? "720p")} opts={["480p", "720p", "1080p"]} onChange={(v) => onParam("resolution", v)} /></Field>
          <Field label="比例"><Select value={String(d.params.ratio ?? "16:9")} opts={["16:9", "9:16", "1:1", "4:3", "21:9"]} onChange={(v) => onParam("ratio", v)} /></Field>
        </>
      )}
      {d.variant === "veo" && (
        <>
          <Field label="画质"><Select value={d.params.fast ? "fast" : "high"} opts={["fast", "high"]} onChange={(v) => onParam("fast", v === "fast")} /></Field>
          <Field label="方向"><Select value={d.params.landscape ? "landscape" : "portrait"} opts={["landscape", "portrait"]} onChange={(v) => onParam("landscape", v === "landscape")} /></Field>
        </>
      )}
      {d.variant === "char" && characters.length > 0 && (
        <div className="text-[11px]" style={{ color: "var(--ink-soft)" }}>提示：角色卡接线（P4）将自动把参考图喂给下游视频节点。当前 {characters.length} 张角色卡可用。</div>
      )}

      <div style={{ marginTop: "auto", display: "flex", flexDirection: "column", gap: 7, paddingTop: 6 }}>
        {m.generatable && <button className="btn" onClick={onRun}>✦ {d.status === "done" ? "重跑此节点" : "生成此节点"}</button>}
        <button className="btn btn-danger" onClick={onDelete}>🗑 删除节点</button>
      </div>
    </>
  );
}

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (<div><label className="field-label">{label}</label>{children}</div>);
}
function Select({ value, opts, onChange }: { value: string; opts: string[]; onChange: (v: string) => void }) {
  return (
    <select className="field-select" value={value} onChange={(e) => onChange(e.target.value)} style={{ fontSize: 12, padding: "6px 8px" }}>
      {opts.map((o) => <option key={o} value={o}>{o}</option>)}
    </select>
  );
}

export function CanvasTab({ characters }: { characters: CharacterCard[] }) {
  return (
    <ReactFlowProvider>
      <CanvasInner characters={characters} />
    </ReactFlowProvider>
  );
}

const CANVAS_CSS = `
.rf-toolbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px;}
.rf-palette{display:flex;gap:6px;flex-wrap:wrap;}
.rf-canvas{position:relative;height:calc(100vh - 250px);min-height:460px;border:1px solid var(--border);border-radius:12px;overflow:hidden;background:var(--surface-sunken);}
.rf-node{width:230px;background:var(--surface);border:1px solid var(--border);border-left:4px solid var(--na,#999);border-radius:12px;box-shadow:0 1px 2px rgba(0,0,0,.04),0 6px 18px rgba(0,0,0,.06);font-family:var(--font-sans);}
.rf-node[data-selected="true"]{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft),0 8px 22px rgba(0,0,0,.12);}
.rf-node-head{display:flex;align-items:center;gap:8px;padding:9px 11px;border-bottom:1px solid var(--border);}
.rf-node-ico{width:24px;height:24px;border-radius:6px;display:grid;place-items:center;font-size:13px;background:var(--surface-sunken);flex:none;}
.rf-node-title{font-size:13px;font-weight:600;color:var(--ink);flex:1;line-height:1.1;}
.rf-node-model{font-size:9px;font-family:var(--font-mono);color:var(--ink-soft);white-space:nowrap;}
.rf-node-body{padding:10px 11px;display:flex;flex-direction:column;gap:8px;}
.rf-prompt{font-size:11.5px;line-height:1.5;color:var(--ink-soft);background:var(--surface-sunken);border:1px solid var(--border);border-radius:8px;padding:7px 8px;min-height:38px;white-space:pre-wrap;word-break:break-word;}
.rf-running{display:flex;align-items:center;gap:8px;justify-content:center;padding:12px;font-size:11.5px;color:var(--ink-soft);background:var(--surface-sunken);border:1px dashed var(--border-strong);border-radius:8px;}
.rf-spinner{width:14px;height:14px;border:2px solid var(--border-strong);border-top-color:var(--accent);border-radius:50%;animation:rf-spin .8s linear infinite;flex:none;}
@keyframes rf-spin{to{transform:rotate(360deg);}}
.rf-preview{position:relative;border-radius:8px;overflow:hidden;border:1px solid var(--border);aspect-ratio:16/10;background:var(--surface-sunken);}
.rf-media{width:100%;height:100%;object-fit:cover;display:block;}
.rf-meta{position:absolute;left:0;right:0;bottom:0;font-family:var(--font-mono);font-size:8.5px;color:#fff;padding:3px 6px;background:linear-gradient(transparent,rgba(0,0,0,.5));}
.rf-error{font-size:11px;color:var(--err);background:#fbeeee;border:1px solid #eccaca;border-radius:8px;padding:8px;line-height:1.4;}
.rf-gen{width:100%;font-size:12px;padding:7px;}
.rf-chips{display:flex;flex-wrap:wrap;gap:4px;}
.rf-chip{font-size:9.5px;color:var(--ink-soft);background:var(--surface-sunken);border:1px solid var(--border);border-radius:999px;padding:1px 7px;}
.rf-handle{width:11px;height:11px;background:var(--surface);border:2.5px solid var(--na,var(--accent));}
.rf-inspector{position:absolute;top:12px;right:12px;width:230px;background:var(--surface);border:1px solid var(--border);border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.12);padding:13px;display:flex;flex-direction:column;gap:11px;z-index:5;max-height:calc(100% - 24px);overflow:auto;}
.rf-insp-empty{color:var(--ink-soft);font-size:11.5px;text-align:center;padding:16px 4px;line-height:1.7;}
.rf-toast{position:absolute;bottom:14px;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--bg);font-size:12px;padding:8px 15px;border-radius:9px;box-shadow:0 8px 24px rgba(0,0,0,.2);z-index:6;}
.react-flow__node{cursor:grab;}
.react-flow__node.dragging{cursor:grabbing;}
`;

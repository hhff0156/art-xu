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
  planRun,
  toObsidianCanvas,
  canConnect,
  resolveInputs,
  decideTool,
  type NodeVariant,
  type StudioNodeData,
  type WorkflowNode,
  type NodeResult,
} from "@/lib/canvas";
import type { CharacterCard } from "./CharacterPanel";
import { MediaLightbox, type MediaItem } from "./MediaLightbox";

const nodeTypes = { studio: StudioNode };

// image→video compression now happens SERVER-side (/api/generate via image_url);
// see lib/media-bridge.ts. (Browser can't canvas-compress a COS image — CORS.)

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
  const [wfName, setWfName] = useState("我的视频工作流");
  const [saved, setSaved] = useState<Array<{ name: string; updated: string }>>([]);
  const [lightbox, setLightbox] = useState<MediaItem | null>(null);
  const wrapRef = useRef<HTMLDivElement>(null);
  const rf = useReactFlow();

  // eslint-disable-next-line react-hooks/refs -- latest-ref pattern; nodesRef.current is read only in callbacks (saveWf / upstream walk / etc.), never during render
  const nodesRef = useRef(nodes); nodesRef.current = nodes;
  // eslint-disable-next-line react-hooks/refs -- latest-ref pattern; edgesRef.current is read only in callbacks, never during render
  const edgesRef = useRef(edges); edgesRef.current = edges;

  const flash = useCallback((m: string) => { setToast(m); window.setTimeout(() => setToast((p) => (p === m ? null : p)), 1900); }, []);

  const patchNode = useCallback((id: string, patch: Partial<StudioNodeData>) => {
    setNodes((ns) => ns.map((n) => (n.id === id ? { ...n, data: { ...n.data, ...patch } } : n)));
  }, [setNodes]);

  const onConnect = useCallback((c: Connection) => {
    setEdges((es) => addEdge({ ...c, animated: true }, es));
  }, [setEdges]);

  const isValidConnection = useCallback((c: Connection | Edge): boolean => {
    const s = nodesRef.current.find((n) => n.id === c.source);
    const t = nodesRef.current.find((n) => n.id === c.target);
    return !!s && !!t && canConnect(s.data.variant, t.data.variant);
  }, []);

  /** Normalize the live React Flow graph into the shared-core view (WorkflowNode[] + results map). */
  const buildWfView = useCallback((): { wfNodes: WorkflowNode[]; results: Record<string, NodeResult> } => {
    const wfNodes: WorkflowNode[] = nodesRef.current.map((n) => ({
      id: n.id, variant: n.data.variant, prompt: n.data.prompt, params: n.data.params, characterUrl: n.data.characterUrl,
    }));
    const results: Record<string, NodeResult> = {};
    for (const n of nodesRef.current) {
      if (n.data.resultUrl && (n.data.resultKind === "image" || n.data.resultKind === "video")) {
        results[n.id] = { url: n.data.resultUrl, kind: n.data.resultKind };
      }
    }
    return { wfNodes, results };
  }, []);

  // Concat node → /api/compose (local ffmpeg, free). Upstream video URLs via shared resolveInputs.
  const runConcat = useCallback(async (id: string) => {
    const { wfNodes, results } = buildWfView();
    const urls = resolveInputs(id, wfNodes, edgesRef.current, results).videoUrls;
    if (urls.length < 1) { flash("拼接：先把已生成的视频节点连进来"); return; }
    patchNode(id, { status: "running", error: undefined, resultUrl: undefined });
    try {
      const res = await fetch("/api/compose", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ urls }) });
      const j = await res.json();
      if (j.error) { patchNode(id, { status: "error", error: j.error }); return; }
      patchNode(id, { taskId: j.id, resultKind: "video" });
    } catch (e) {
      patchNode(id, { status: "error", error: (e as Error).message });
    }
  }, [patchNode, flash, buildWfView]);

  const runNode = useCallback(async (id: string) => {
    const node = nodesRef.current.find((n) => n.id === id);
    if (!node) return;
    const v = node.data.variant;
    if (v === "concat") { await runConcat(id); return; }
    if (!VARIANT_META[v].generatable) { flash("该节点无需生成（提示词/角色直接连给下游）"); return; }
    // Shared core: resolve upstream → decide tool (NO silent i2v→t2v downgrade).
    const { wfNodes, results } = buildWfView();
    const inputs = resolveInputs(id, wfNodes, edgesRef.current, results);
    const decision = decideTool(v, inputs);
    if (!decision.ok) { patchNode(id, { status: "error", error: decision.error }); flash(decision.error); return; }

    patchNode(id, { status: "running", error: undefined, resultUrl: undefined });
    try {
      // image_url lets the SERVER fetch+compress the COS image (browser fetch is CORS-blocked).
      const payload: Record<string, unknown> =
        decision.tool === "image_to_video"
          ? { tool: "image_to_video", prompt: inputs.prompt, params: node.data.params, image_url: decision.imageUrl, poster: decision.imageUrl }
          : { tool: decision.tool, prompt: inputs.prompt, params: node.data.params };
      const res = await fetch("/api/generate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
      const j = await res.json();
      if (j.error) { patchNode(id, { status: "error", error: j.error }); return; }
      patchNode(id, { taskId: j.id, resultKind: j.kind });
    } catch (e) {
      patchNode(id, { status: "error", error: (e as Error).message });
    }
  }, [patchNode, buildWfView, flash, runConcat]);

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
    const { order, cyclic } = planRun(nodesRef.current, edgesRef.current);
    if (cyclic.length) flash(`⚠ 工作流有环（${cyclic.length} 个节点），环内节点已跳过`);
    else flash("开始运行工作流…");
    for (const id of order) {
      const n = nodesRef.current.find((x) => x.id === id);
      if (n && (VARIANT_META[n.data.variant].generatable || n.data.variant === "concat")) {
        await runNode(id);
        await waitForNode(id);
      }
    }
    flash(cyclic.length ? `运行结束 ✓（${cyclic.length} 个环内节点未跑）` : "工作流运行结束 ✓");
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

  // #4 手动收录单节点产物到 图片URL.md / 视频URL.md（默认不自动登记，符合 CLAUDE.md 媒体规则#3）
  const pinNode = useCallback(async (id: string) => {
    const n = nodesRef.current.find((x) => x.id === id);
    if (!n?.data.resultUrl || !n.data.resultKind) { flash("该节点还没有产物可收录"); return; }
    try {
      const res = await fetch("/api/canvas/register", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: n.data.resultUrl, kind: n.data.resultKind, description: n.data.prompt || "", model: VARIANT_META[n.data.variant].model, poster: n.data.poster }),
      });
      const j = await res.json();
      if (j.error) { flash("收录失败：" + j.error); return; }
      flash("已收录到 " + (n.data.resultKind === "video" ? "视频URL.md" : "图片URL.md"));
    } catch (e) { flash("收录失败：" + (e as Error).message); }
  }, [flash]);

  const exportCanvas = useCallback(() => {
    const cv = toObsidianCanvas(nodesRef.current, edgesRef.current, { name: wfName, generatedAt: new Date().toISOString() });
    const blob = new Blob([JSON.stringify(cv, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "video-workflow.canvas";
    a.click();
    URL.revokeObjectURL(a.href);
    flash("已导出 .canvas（拖进 Obsidian 即可打开）");
  }, [flash, wfName]);

  // ── P3 persistence: save (workflow.json + .canvas mirror) / open / list
  const reloadSaved = useCallback(async () => {
    try { const r = await fetch("/api/canvas"); const j = await r.json(); setSaved(j.workflows ?? []); } catch { /* ignore */ }
  }, []);
  // eslint-disable-next-line react-hooks/set-state-in-effect -- mount-time load of saved workflows (idiomatic)
  useEffect(() => { reloadSaved(); }, [reloadSaved]);

  const saveWf = useCallback(async () => {
    try {
      const r = await fetch("/api/canvas", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ name: wfName, nodes: nodesRef.current, edges: edgesRef.current }) });
      const j = await r.json();
      if (j.error) { flash("保存失败：" + j.error); return; }
      flash(`已保存「${j.name}」+ Obsidian .canvas 镜像`);
      reloadSaved();
    } catch (e) { flash("保存失败：" + (e as Error).message); }
  }, [wfName, flash, reloadSaved]);

  const loadWf = useCallback(async (name: string) => {
    if (!name) return;
    try {
      const r = await fetch(`/api/canvas?name=${encodeURIComponent(name)}`);
      const j = await r.json();
      if (j.error || !Array.isArray(j.nodes)) { flash("打开失败"); return; }
      let maxN = 0;
      for (const n of j.nodes) { const mm = /^cn(\d+)$/.exec(n.id || ""); if (mm) maxN = Math.max(maxN, Number(mm[1])); }
      idCounter = Math.max(idCounter, maxN + 1); // avoid id collisions with new nodes
      setNodes(j.nodes as Node<StudioNodeData>[]);
      setEdges((j.edges ?? []) as Edge[]);
      setWfName(j.name ?? name);
      setSelectedId(null);
      flash(`已打开「${j.name ?? name}」`);
      window.setTimeout(() => rf.fitView({ padding: 0.2, duration: 300 }), 60);
    } catch (e) { flash("打开失败：" + (e as Error).message); }
  }, [flash, setNodes, setEdges, rf]);

  const selected = nodes.find((n) => n.id === selectedId) || null;

  const actions = useMemo(() => ({ runNode, openMedia: setLightbox }), [runNode]);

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
        <input className="field-input" value={wfName} onChange={(e) => setWfName(e.target.value)} title="工作流名" style={{ width: 148, padding: "5px 8px", fontSize: 12 }} />
        <button className="btn" onClick={saveWf}>💾 保存</button>
        <select className="field-select" value="" onChange={(e) => { loadWf(e.target.value); }} style={{ width: 96, padding: "5px 8px", fontSize: 12 }} title="打开已存工作流">
          <option value="">打开…</option>
          {saved.map((w) => <option key={w.name} value={w.name}>{w.name}</option>)}
        </select>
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
          isValidConnection={isValidConnection}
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
              onData={(patch) => patchNode(selected.id, patch)}
              onRun={() => runNode(selected.id)}
              onPin={() => pinNode(selected.id)}
              onDelete={deleteSelected}
            />
          )}
        </div>

        {toast && <div className="rf-toast">{toast}</div>}
      </div>

      <p className="text-[11px] mt-2" style={{ color: "var(--ink-soft)" }}>
        拖空白处平移 · 滚轮缩放 · 拖节点移动 · 从右侧 ○ 拖到左侧 ○ 连线 · 「运行全部」按依赖顺序真调 vault-media MCP（图节点产物自动喂给下游视频节点）
      </p>

      {lightbox && <MediaLightbox item={lightbox} onClose={() => setLightbox(null)} />}
    </CanvasActionsContext.Provider>
  );
}

function Inspector({ node, characters, onPrompt, onParam, onData, onRun, onPin, onDelete }: {
  node: Node<StudioNodeData>;
  characters: CharacterCard[];
  onPrompt: (p: string) => void;
  onParam: (k: string, v: unknown) => void;
  onData: (patch: Partial<StudioNodeData>) => void;
  onRun: () => void;
  onPin: () => void;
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
      {d.variant === "char" && (
        <div>
          <label className="field-label">角色卡（参考图喂下游视频）</label>
          {characters.length === 0 ? (
            <div className="text-[11px]" style={{ color: "var(--ink-soft)" }}>还没有角色卡 — 去「角色卡」面板建一个（带参考图）。</div>
          ) : (
            <select
              className="field-select"
              value={d.characterId ? String(d.characterId) : ""}
              onChange={(e) => {
                const c = characters.find((x) => x.id === e.target.value);
                onData({ characterId: c?.id, characterUrl: c?.reference_image_url, prompt: c?.description || d.prompt });
              }}
              style={{ fontSize: 12, padding: "6px 8px" }}
            >
              <option value="">— 选择 —</option>
              {characters.map((c) => (
                <option key={c.id} value={c.id}>{c.name}{c.reference_image_url ? "" : "（无参考图）"}</option>
              ))}
            </select>
          )}
        </div>
      )}

      <div style={{ marginTop: "auto", display: "flex", flexDirection: "column", gap: 7, paddingTop: 6 }}>
        {(m.generatable || d.variant === "concat") && (
          <button className="btn" onClick={onRun}>
            {d.variant === "concat" ? "✂ 合成此节点" : `✦ ${d.status === "done" ? "重跑此节点" : "生成此节点"}`}
          </button>
        )}
        {d.status === "done" && d.resultUrl && (
          <button className="btn" onClick={onPin}>📌 收录到 vault（URL 表）</button>
        )}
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
.rf-result{cursor:pointer;}
.rf-play{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:36px;height:36px;border-radius:50%;background:rgba(0,0,0,.55);color:#fff;display:grid;place-items:center;font-size:14px;padding-left:2px;pointer-events:none;box-shadow:0 2px 10px rgba(0,0,0,.35);transition:background .15s,transform .15s;}
.rf-result:hover .rf-play{background:var(--accent);transform:translate(-50%,-50%) scale(1.08);}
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

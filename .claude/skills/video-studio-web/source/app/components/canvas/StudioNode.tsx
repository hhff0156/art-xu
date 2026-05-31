"use client";

import { useContext } from "react";
import { Handle, Position, type NodeProps } from "@xyflow/react";
import { VARIANT_META, type StudioNodeData } from "@/lib/canvas";
import { CanvasActionsContext } from "./context";

export function StudioNode({ id, data, selected }: NodeProps) {
  const d = data as unknown as StudioNodeData;
  const m = VARIANT_META[d.variant];
  const { runNode, openMedia } = useContext(CanvasActionsContext);

  return (
    <div className="rf-node" data-selected={selected ? "true" : "false"} style={{ ["--na" as string]: m.accent }}>
      {m.hasIn && <Handle type="target" position={Position.Left} className="rf-handle" />}

      <div className="rf-node-head">
        <span className="rf-node-ico">{m.icon}</span>
        <span className="rf-node-title">{m.label}</span>
        <span className="rf-node-model">{m.model}</span>
      </div>

      <div className="rf-node-body">
        {d.variant === "prompt" ? (
          <div className="rf-prompt">{d.prompt || "（输入提示词…）"}</div>
        ) : d.variant === "char" ? (
          d.characterUrl ? (
            <div className="rf-preview">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={d.characterUrl} alt="" className="rf-media" />
              <span className="rf-meta">角色参考</span>
            </div>
          ) : (
            <div className="rf-prompt">{d.prompt || "（在检查器里选一张角色卡作参考）"}</div>
          )
        ) : d.status === "running" ? (
          <div className="rf-running"><span className="rf-spinner" />生成中 · {m.model}…</div>
        ) : d.status === "done" && d.resultUrl ? (
          <div
            className="rf-preview rf-result nodrag nopan nowheel"
            onClick={(e) => {
              e.stopPropagation();
              openMedia({
                kind: d.resultKind === "video" ? "video" : "image",
                url: d.resultUrl!,
                poster: d.poster,
                alt: m.label,
                meta: { prompt: d.prompt, model: m.model, params: d.params },
              });
            }}
            title={d.resultKind === "video" ? "点击播放视频" : "点击查看大图"}
          >
            {d.resultKind === "video" ? (
              <video src={d.resultUrl} poster={d.poster} muted loop playsInline className="rf-media" />
            ) : (
              // eslint-disable-next-line @next/next/no-img-element
              <img src={d.resultUrl} alt="" className="rf-media" />
            )}
            {d.resultKind === "video" && <span className="rf-play" aria-hidden="true">▶</span>}
            <span className="rf-meta">{m.model}</span>
          </div>
        ) : d.status === "error" ? (
          <div className="rf-error">⚠ {String(d.error || "生成失败").slice(0, 70)}</div>
        ) : (
          <button
            className="btn btn-primary rf-gen"
            onClick={(e) => { e.stopPropagation(); runNode(id); }}
          >
            ✦ 生成 · {m.model}
          </button>
        )}

        {d.variant !== "prompt" && d.variant !== "char" && d.params && Object.keys(d.params).length > 0 && (
          <div className="rf-chips">
            {Object.entries(d.params).map(([k, v]) => (
              <span key={k} className="rf-chip">{String(v)}</span>
            ))}
          </div>
        )}
      </div>

      {m.hasOut && <Handle type="source" position={Position.Right} className="rf-handle" />}
    </div>
  );
}

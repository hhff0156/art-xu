"use client";

import type { MediaItem } from "./MediaLightbox";

/**
 * A media card that renders one of:
 *   - "running": skeleton + "已等 N 秒 · 平均 K 秒" + abort button
 *   - "done":    thumbnail (image or video) + caption + actions
 *   - "error":   red-tinted card with error text
 *
 * Sized at 16:10 for video, square-ish for image.
 */

export interface CardProps {
  status: "queued" | "running" | "done" | "error" | "aborted";
  kind: "image" | "video";
  prompt?: string;
  url?: string;
  poster?: string;
  model?: string;
  params?: Record<string, unknown>;
  elapsed_s?: number;
  mean_elapsed_s?: number | null;
  error?: string;
  onOpen?: (item: MediaItem) => void;
  onAbort?: () => void;
  onCopy?: () => void;
  onUseAsRef?: () => void;
  copied?: boolean;
}

export function MediaCard(props: CardProps) {
  const ratio = props.kind === "video" ? "16/10" : "1/1";

  if (props.status === "running" || props.status === "queued") {
    return (
      <div
        className="card flex flex-col overflow-hidden"
        style={{ borderColor: "var(--border)" }}
      >
        <div className="skeleton w-full" style={{ aspectRatio: ratio }} />
        <div className="p-3 flex flex-col gap-1.5">
          <div className="flex items-center justify-between">
            <span className="flex items-center gap-2 text-xs" style={{ color: "var(--ink-soft)" }}>
              <span className="pulse-dot" />
              <span>{props.status === "queued" ? "排队中…" : "生成中…"}</span>
            </span>
            {props.onAbort && (
              <button onClick={props.onAbort} className="btn btn-ghost text-xs">
                ✕ 停止
              </button>
            )}
          </div>
          <div className="text-[11px] font-mono" style={{ color: "var(--ink-soft)" }}>
            已等 {props.elapsed_s ?? 0}s
            {props.mean_elapsed_s ? ` · 平均 ${props.mean_elapsed_s}s` : ""}
          </div>
          {props.prompt && (
            <div className="text-xs line-clamp-2" style={{ color: "var(--ink-soft)" }}>
              {props.prompt}
            </div>
          )}
        </div>
      </div>
    );
  }

  if (props.status === "error" || props.status === "aborted") {
    return (
      <div className="card flex flex-col overflow-hidden" style={{ borderColor: "var(--err)" }}>
        <div
          className="w-full flex items-center justify-center"
          style={{ aspectRatio: ratio, background: "var(--surface-sunken)" }}
        >
          <span style={{ color: "var(--err)" }} className="text-3xl">
            {props.status === "aborted" ? "⏹" : "⚠"}
          </span>
        </div>
        <div className="p-3 flex flex-col gap-1.5">
          <div className="text-xs font-medium" style={{ color: "var(--err)" }}>
            {props.status === "aborted" ? "已停止" : "生成失败"}
          </div>
          {props.error && (
            <div className="text-[11px]" style={{ color: "var(--ink-soft)" }}>
              {props.error.slice(0, 200)}
            </div>
          )}
        </div>
      </div>
    );
  }

  // done
  return (
    <div className="card flex flex-col overflow-hidden">
      <button
        type="button"
        onClick={() =>
          props.onOpen?.({
            kind: props.kind,
            url: props.url!,
            poster: props.poster,
            meta: {
              prompt: props.prompt,
              model: props.model,
              params: props.params,
              elapsed_s: props.elapsed_s,
            },
          })
        }
        className="w-full block cursor-zoom-in relative group"
        style={{ aspectRatio: ratio, background: "var(--surface-sunken)" }}
      >
        {props.kind === "image" ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img
            src={props.url!}
            alt={props.prompt ?? ""}
            className="w-full h-full object-cover transition-transform group-hover:scale-[1.02]"
            loading="lazy"
          />
        ) : (
          <>
            {props.poster ? (
              // eslint-disable-next-line @next/next/no-img-element
              <img
                src={props.poster}
                alt=""
                className="w-full h-full object-cover transition-transform group-hover:scale-[1.02]"
                loading="lazy"
              />
            ) : (
              <video
                src={props.url}
                className="w-full h-full object-cover bg-black"
                preload="metadata"
                muted
              />
            )}
            <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
              <div
                className="w-12 h-12 rounded-full flex items-center justify-center"
                style={{ background: "rgba(0,0,0,0.55)" }}
              >
                <svg width="20" height="20" viewBox="0 0 24 24" fill="white">
                  <path d="M8 5v14l11-7z" />
                </svg>
              </div>
            </div>
            <span
              className="absolute bottom-1.5 right-2 text-[10px] font-medium text-white px-1.5 py-0.5 rounded"
              style={{ background: "rgba(0,0,0,0.55)" }}
            >
              VIDEO
            </span>
          </>
        )}
      </button>
      <div className="p-3 flex flex-col gap-1.5">
        <div className="flex items-center gap-2 text-[11px]" style={{ color: "var(--ink-soft)" }}>
          <span>{props.model}</span>
          {props.elapsed_s !== undefined && <span>· {props.elapsed_s}s</span>}
        </div>
        {props.prompt && (
          <div className="text-xs line-clamp-2" style={{ color: "var(--ink)" }}>
            {props.prompt}
          </div>
        )}
        <div className="flex items-center gap-1.5 mt-1">
          {props.onCopy && (
            <button onClick={props.onCopy} className="btn btn-ghost text-[11px]">
              {props.copied ? "✓ 已复制" : "复制内联"}
            </button>
          )}
          {props.kind === "image" && props.onUseAsRef && (
            <button onClick={props.onUseAsRef} className="btn btn-ghost text-[11px]">
              → 用作参考图
            </button>
          )}
        </div>
      </div>
    </div>
  );
}

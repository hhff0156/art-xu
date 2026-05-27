"use client";

import type { MediaItem } from "./MediaLightbox";

export interface CardProps {
  status: "queued" | "running" | "done" | "error" | "aborted";
  kind: "image" | "video";
  prompt?: string;
  url?: string;
  poster?: string;
  model?: string;
  params?: Record<string, unknown>;
  aspect_tag?: string;
  story_title?: string;
  genre?: string;
  elapsed_s?: number;
  mean_elapsed_s?: number | null;
  error?: string;
  onOpen?: (item: MediaItem) => void;
  onAbort?: () => void;
  onCopy?: () => void;
  onPin?: () => void;
  onUseAsMotionSource?: () => void;
  onRetry?: () => void;
  copied?: boolean;
  pinned?: boolean;
}

export function MediaCard(props: CardProps) {
  // Aspect for the card thumbnail container — use aspect_tag if available.
  const tag = props.aspect_tag ?? "";
  let cardAspect = "1/1";
  if (tag.startsWith("2:3") || tag.startsWith("9:16")) cardAspect = "2/3";
  else if (tag.startsWith("16:9")) cardAspect = "16/9";
  else if (tag.startsWith("1:1")) cardAspect = "1/1";
  else if (tag.startsWith("motion")) cardAspect = "1/1";

  if (props.status === "running" || props.status === "queued") {
    return (
      <div className="card flex flex-col overflow-hidden" style={{ borderColor: "var(--border)" }}>
        <div className="skeleton w-full" style={{ aspectRatio: cardAspect }} />
        <div className="p-3 flex flex-col gap-1.5">
          <div className="flex items-center justify-between">
            <span className="flex items-center gap-2 text-xs" style={{ color: "var(--ink-soft)" }}>
              <span className="pulse-dot" />
              <span>
                {props.status === "queued" ? "排队中…" : "生成中…"}
                {props.aspect_tag && <span className="ml-1.5 font-mono">[{props.aspect_tag}]</span>}
              </span>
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
          style={{ aspectRatio: cardAspect, background: "var(--surface-sunken)" }}
        >
          <span style={{ color: "var(--err)" }} className="text-3xl">
            {props.status === "aborted" ? "⏹" : "⚠"}
          </span>
        </div>
        <div className="p-3 flex flex-col gap-1.5">
          <div className="flex items-center justify-between">
            <div className="text-xs font-medium" style={{ color: "var(--err)" }}>
              {props.status === "aborted" ? "已停止" : "生成失败"}
              {props.aspect_tag && <span className="ml-1.5 font-mono opacity-60">[{props.aspect_tag}]</span>}
            </div>
            {props.onRetry && (
              <button onClick={props.onRetry} className="btn btn-ghost text-[11px]">
                ↻ 重试
              </button>
            )}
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
              aspect_tag: props.aspect_tag,
              story_title: props.story_title,
              genre: props.genre,
            },
          })
        }
        className="w-full block cursor-zoom-in relative group"
        style={{ aspectRatio: cardAspect, background: "var(--surface-sunken)" }}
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
        {props.aspect_tag && (
          <span
            className="absolute top-1.5 left-2 text-[10px] font-medium text-white px-1.5 py-0.5 rounded"
            style={{ background: "rgba(0,0,0,0.55)" }}
          >
            {props.aspect_tag}
          </span>
        )}
      </button>
      <div className="p-3 flex flex-col gap-1.5">
        <div className="flex items-center gap-2 text-[11px]" style={{ color: "var(--ink-soft)" }}>
          <span>{props.model}</span>
          {props.elapsed_s !== undefined && <span>· {props.elapsed_s}s</span>}
        </div>
        {props.story_title && (
          <div className="text-xs font-medium" style={{ color: "var(--ink)" }}>
            {props.story_title}
            {props.genre && <span className="ml-1 text-[11px]" style={{ color: "var(--ink-soft)" }}>· {props.genre}</span>}
          </div>
        )}
        {props.prompt && !props.story_title && (
          <div className="text-xs line-clamp-2" style={{ color: "var(--ink)" }}>
            {props.prompt}
          </div>
        )}
        <div className="flex items-center gap-1.5 mt-1 flex-wrap">
          {props.onCopy && (
            <button onClick={props.onCopy} className="btn btn-ghost text-[11px]">
              {props.copied ? "✓ 已复制" : "复制内联"}
            </button>
          )}
          {props.onPin && (
            <button onClick={props.onPin} className="btn btn-ghost text-[11px]" disabled={props.pinned}>
              {props.pinned ? "✓ 已钉" : "📌 钉到登记表"}
            </button>
          )}
          {props.kind === "image" && props.onUseAsMotionSource && (
            <button onClick={props.onUseAsMotionSource} className="btn btn-ghost text-[11px]">
              → 做运动海报
            </button>
          )}
        </div>
      </div>
    </div>
  );
}

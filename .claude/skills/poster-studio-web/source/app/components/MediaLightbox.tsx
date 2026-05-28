"use client";
import { useEffect } from "react";

export interface MediaItem {
  kind: "image" | "video";
  url: string;
  poster?: string;
  alt?: string;
  meta?: {
    prompt?: string;
    model?: string;
    params?: Record<string, unknown>;
    elapsed_s?: number;
    aspect_tag?: string;
    story_title?: string;
    genre?: string;
  };
}

export function MediaLightbox({ item, onClose }: { item: MediaItem; onClose: () => void }) {
  useEffect(() => {
    const onEsc = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onEsc);
    document.body.style.overflow = "hidden";
    return () => {
      window.removeEventListener("keydown", onEsc);
      document.body.style.overflow = "";
    };
  }, [onClose]);

  return (
    <div
      onClick={onClose}
      className="fixed inset-0 z-50 flex items-center justify-center p-6 cursor-zoom-out"
      style={{ background: "rgba(0, 0, 0, 0.88)" }}
    >
      <button
        onClick={onClose}
        type="button"
        className="absolute top-4 right-4 text-white/70 hover:text-white text-2xl leading-none w-9 h-9 flex items-center justify-center rounded-full hover:bg-white/10"
        aria-label="关闭"
      >
        ×
      </button>
      <div
        onClick={(e) => e.stopPropagation()}
        className="cursor-default max-w-[95vw] max-h-[85vh] flex items-center justify-center"
      >
        {item.kind === "image" ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img
            src={item.url}
            alt={item.alt ?? ""}
            className="max-w-[95vw] max-h-[85vh] object-contain rounded-md shadow-2xl"
          />
        ) : (
          <video
            src={item.url}
            poster={item.poster}
            controls
            autoPlay
            loop
            className="max-w-[95vw] max-h-[85vh] rounded-md shadow-2xl bg-black"
          />
        )}
      </div>
      <div className="absolute bottom-4 left-1/2 -translate-x-1/2 max-w-[80vw] flex flex-col items-center gap-1.5">
        {item.meta?.story_title && (
          <div className="text-sm text-white/90 font-medium">
            {item.meta.story_title}
            {item.meta.genre && <span className="text-white/55"> · {item.meta.genre}</span>}
            {item.meta.aspect_tag && <span className="text-white/55"> · {item.meta.aspect_tag}</span>}
          </div>
        )}
        {item.meta?.prompt && (
          <div
            onClick={(e) => e.stopPropagation()}
            className="text-xs text-white/80 max-w-full text-center leading-relaxed px-3 py-1.5 rounded line-clamp-3"
            style={{ background: "rgba(255,255,255,0.06)" }}
          >
            {item.meta.prompt}
          </div>
        )}
        <a
          href={item.url}
          target="_blank"
          rel="noopener noreferrer"
          onClick={(e) => e.stopPropagation()}
          className="text-[11px] text-white/50 hover:text-white/90 font-mono underline truncate max-w-[80vw]"
        >
          {item.url}
        </a>
      </div>
    </div>
  );
}

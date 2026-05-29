"use client";
import { useEffect } from "react";

export interface MediaItem {
  kind: "image" | "video" | "audio";
  url: string;
  poster?: string;
  alt?: string;
}

export function MediaLightbox({
  item,
  onClose,
}: {
  item: MediaItem;
  onClose: () => void;
}) {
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
      style={{ background: "rgba(0, 0, 0, 0.85)" }}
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
        className="cursor-default max-w-[95vw] max-h-[90vh] flex items-center justify-center"
      >
        {item.kind === "image" ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img
            src={item.url}
            alt={item.alt ?? ""}
            className="max-w-[95vw] max-h-[90vh] object-contain rounded-md shadow-2xl"
          />
        ) : (
          <video
            src={item.url}
            poster={item.poster}
            controls
            autoPlay
            className="max-w-[95vw] max-h-[90vh] rounded-md shadow-2xl bg-black"
          />
        )}
      </div>
      <a
        href={item.url}
        target="_blank"
        rel="noopener noreferrer"
        onClick={(e) => e.stopPropagation()}
        className="absolute bottom-4 left-1/2 -translate-x-1/2 text-xs text-white/60 hover:text-white/90 font-mono underline truncate max-w-[80vw]"
      >
        {item.url}
      </a>
    </div>
  );
}

export function MediaThumb({
  item,
  onClick,
}: {
  item: MediaItem;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className="group relative block rounded-lg overflow-hidden cursor-zoom-in shrink-0"
      style={{
        width: "calc(50% - 6px)",
        minWidth: "240px",
        aspectRatio: "16 / 10",
        background: "var(--surface)",
        border: "1px solid var(--border)",
      }}
      title={item.url}
    >
      {item.kind === "image" ? (
        // eslint-disable-next-line @next/next/no-img-element
        <img
          src={item.url}
          alt={item.alt ?? ""}
          className="w-full h-full object-cover transition-transform group-hover:scale-105"
          loading="lazy"
        />
      ) : (
        <>
          {item.poster ? (
            // eslint-disable-next-line @next/next/no-img-element
            <img
              src={item.poster}
              alt=""
              className="w-full h-full object-cover transition-transform group-hover:scale-105"
              loading="lazy"
            />
          ) : (
            <video
              src={item.url}
              className="w-full h-full object-cover bg-black"
              preload="metadata"
              muted
            />
          )}
          {/* Play overlay */}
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
  );
}

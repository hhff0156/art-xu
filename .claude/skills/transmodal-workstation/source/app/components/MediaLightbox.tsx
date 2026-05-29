"use client";
import { useEffect } from "react";
import type { MediaStatus } from "@/lib/mediaStore";

export interface MediaItem {
  kind: "image" | "video" | "audio";
  url: string;
  poster?: string;
  alt?: string;
}

/** A small gold/outline star toggle reused by thumb + lightbox. */
function StarButton({
  status,
  onToggle,
  size = 28,
  className = "",
}: {
  status: MediaStatus;
  onToggle: () => void;
  size?: number;
  className?: string;
}) {
  const starred = status === "star";
  return (
    <button
      type="button"
      onClick={(e) => {
        e.stopPropagation();
        onToggle();
      }}
      aria-label={starred ? "取消标星" : "标星"}
      title={starred ? "已标星（保留）· 点击取消" : "标星保留（其余落草稿）"}
      className={`flex items-center justify-center rounded-full transition ${className}`}
      style={{
        width: size,
        height: size,
        background: starred ? "rgba(0,0,0,0.35)" : "rgba(0,0,0,0.45)",
        backdropFilter: "blur(2px)",
      }}
    >
      <svg
        width={size * 0.6}
        height={size * 0.6}
        viewBox="0 0 24 24"
        fill={starred ? "#fbbf24" : "none"}
        stroke={starred ? "#fbbf24" : "white"}
        strokeWidth="2"
        strokeLinejoin="round"
      >
        <path d="M12 2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.8 5.9 20.6l1.4-6.8L2.2 9.1l6.9-.8L12 2z" />
      </svg>
    </button>
  );
}

export function MediaLightbox({
  item,
  status,
  onToggleStar,
  onClose,
}: {
  item: MediaItem;
  status?: MediaStatus;
  onToggleStar?: () => void;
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
      {onToggleStar && (
        <div className="absolute top-4 left-4 flex items-center gap-2">
          <StarButton status={status} onToggle={onToggleStar} size={36} />
          {status === "draft" && (
            <span className="text-xs text-white/60">已存草稿</span>
          )}
        </div>
      )}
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
  status,
  onToggleStar,
}: {
  item: MediaItem;
  onClick: () => void;
  status?: MediaStatus;
  onToggleStar?: () => void;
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
        border:
          status === "star"
            ? "2px solid #fbbf24"
            : "1px solid var(--border)",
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

      {/* Star toggle (top-right) */}
      {onToggleStar && (
        <div className="absolute top-1.5 right-1.5 opacity-90 group-hover:opacity-100">
          <StarButton status={status} onToggle={onToggleStar} size={26} />
        </div>
      )}
      {/* Draft badge (top-left) */}
      {status === "draft" && (
        <span
          className="absolute top-1.5 left-1.5 text-[10px] font-medium text-white px-1.5 py-0.5 rounded"
          style={{ background: "rgba(0,0,0,0.5)" }}
        >
          草稿
        </span>
      )}
    </button>
  );
}

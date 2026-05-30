"use client";

import { useEffect, useState } from "react";

export interface GalleryEntry {
  id: string;
  kind: "image" | "video";
  model: string;
  tool: string;
  url: string;
  poster?: string;
  prompt: string;
  params: Record<string, unknown>;
  brief_id?: string;
  aspect_tag?: string;
  story_title?: string;
  genre?: string;
  director_anchor?: string;
  elapsed_s: number;
  ts: string;
}

interface GalleryProps {
  refreshKey: number;
  onUseAsMotionSource: (url: string) => void;
  onOpen: (entry: GalleryEntry) => void;
}

export function GalleryDrawer({ refreshKey, onUseAsMotionSource, onOpen }: GalleryProps) {
  const [entries, setEntries] = useState<GalleryEntry[]>([]);
  const [loading, setLoading] = useState(false);
  const [kindFilter, setKindFilter] = useState<"all" | "image" | "video">("all");
  const [storyFilter, setStoryFilter] = useState<string>("all");

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- loading flag before fetch (idiomatic)
    setLoading(true);
    fetch("/api/gallery?limit=200")
      .then((r) => r.json())
      .then((j) => {
        setEntries(j.entries ?? []);
      })
      .catch(() => {
        /* ignore */
      })
      .finally(() => setLoading(false));
  }, [refreshKey]);

  const stories = Array.from(new Set(entries.map((e) => e.story_title).filter(Boolean))) as string[];

  const filtered = entries.filter((e) => {
    if (kindFilter !== "all" && e.kind !== kindFilter) return false;
    if (storyFilter !== "all" && e.story_title !== storyFilter) return false;
    return true;
  });

  return (
    <aside
      className="w-[280px] shrink-0 h-[calc(100vh-64px)] sticky top-[64px] border-r overflow-y-auto"
      style={{ borderColor: "var(--border)", background: "var(--surface)" }}
    >
      <div className="p-3 border-b sticky top-0 z-10" style={{ borderColor: "var(--border)", background: "var(--surface)" }}>
        <div className="flex items-center justify-between mb-2">
          <div className="text-sm font-medium" style={{ color: "var(--ink)" }}>
            画廊 <span className="text-xs font-normal" style={{ color: "var(--ink-soft)" }}>({entries.length})</span>
          </div>
          {loading && <span className="pulse-dot" />}
        </div>
        <div className="flex items-center gap-1 mb-2">
          {(["all", "image", "video"] as const).map((k) => (
            <button
              key={k}
              data-active={kindFilter === k}
              onClick={() => setKindFilter(k)}
              className="pill text-[10px]"
            >
              {k === "all" ? "全部" : k === "image" ? "图" : "运动"}
            </button>
          ))}
        </div>
        {stories.length > 0 && (
          <select
            className="field-select text-xs"
            value={storyFilter}
            onChange={(e) => setStoryFilter(e.target.value)}
          >
            <option value="all">全部故事</option>
            {stories.map((s) => (
              <option key={s} value={s}>{s}</option>
            ))}
          </select>
        )}
      </div>

      <div className="p-3 flex flex-col gap-3">
        {filtered.length === 0 && !loading && (
          <div className="text-xs text-center py-8" style={{ color: "var(--ink-mute)" }}>
            还没有作品。<br />到右侧生成第一张吧。
          </div>
        )}
        {filtered.map((e) => (
          <GalleryRow
            key={e.id}
            entry={e}
            onClick={() => onOpen(e)}
            onUseAsMotionSource={() => onUseAsMotionSource(e.url)}
          />
        ))}
      </div>
    </aside>
  );
}

function GalleryRow({ entry, onClick, onUseAsMotionSource }: { entry: GalleryEntry; onClick: () => void; onUseAsMotionSource: () => void }) {
  const dateStr = new Date(entry.ts).toLocaleString("zh-CN", {
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
  });
  return (
    <div className="card overflow-hidden">
      <button
        type="button"
        onClick={onClick}
        className="w-full block cursor-zoom-in"
        style={{ aspectRatio: "2/3", background: "var(--surface-sunken)" }}
      >
        {entry.kind === "image" ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img src={entry.url} alt={entry.prompt} className="w-full h-full object-cover" loading="lazy" />
        ) : entry.poster ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img src={entry.poster} alt="" className="w-full h-full object-cover" loading="lazy" />
        ) : (
          <video src={entry.url} className="w-full h-full object-cover bg-black" preload="metadata" muted />
        )}
      </button>
      <div className="px-2 py-1.5 flex flex-col gap-0.5">
        {entry.story_title && (
          <div className="text-[11px] font-medium truncate" style={{ color: "var(--ink)" }}>
            {entry.story_title}
          </div>
        )}
        <div className="text-[10px] flex items-center gap-1 font-mono" style={{ color: "var(--ink-mute)" }}>
          <span>{dateStr}</span>
          {entry.aspect_tag && <span>· {entry.aspect_tag}</span>}
        </div>
        {entry.kind === "image" && (
          <button
            onClick={onUseAsMotionSource}
            className="btn btn-ghost text-[10px] mt-0.5 self-start"
            title="把这张图作为运动海报的源图"
          >
            → 运动
          </button>
        )}
      </div>
    </div>
  );
}

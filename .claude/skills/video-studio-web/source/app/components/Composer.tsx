"use client";

/**
 * Composer — 选 N 段视频拼成一段 mp4。
 *
 * 这是 v0.1 的"剪辑"维度雏形。当前只支持顺序拼接(不支持 trim / transition /
 * caption / 音乐)。后续 v0.2 可叠加这些能力。
 *
 * 工作流:
 *   1. 左侧列出所有 gallery 里的 video clip(checkbox 选)
 *   2. 右侧"序列"展示已选,可上下移动 / 删除
 *   3. 点"合成" → 后端 ffmpeg concat → 出 mp4 + 预览 + 下载
 *
 * 后端依赖系统 ffmpeg。第一次进 tab 时 GET /api/compose 探活,缺失时显示安装提示。
 */

import { useCallback, useEffect, useMemo, useState } from "react";
import { MediaLightbox, type MediaItem } from "./MediaLightbox";

interface GalleryClip {
  id: string;
  kind: "image" | "video";
  url: string;
  poster?: string;
  prompt: string;
  model: string;
  params: Record<string, unknown>;
  elapsed_s: number;
  ts: string;
}

interface FfmpegStatus {
  loading: boolean;
  ok: boolean;
  version?: string;
  error?: string;
}

interface ComposeTask {
  id: string;
  status: "queued" | "running" | "done" | "error" | "aborted";
  url?: string;
  error?: string;
  elapsed_s: number;
  mean_elapsed_s?: number | null;
}

export function Composer({
  gallery,
  onOpen,
}: {
  gallery: GalleryClip[];
  onOpen?: (item: MediaItem) => void;
}) {
  const videos = gallery.filter((g) => g.kind === "video");
  const [sequence, setSequence] = useState<string[]>([]);
  const [reencode, setReencode] = useState(false);
  const [task, setTask] = useState<ComposeTask | null>(null);
  const [ffStatus, setFfStatus] = useState<FfmpegStatus>({ loading: true, ok: false });
  const [lightbox, setLightbox] = useState<MediaItem | null>(null);

  // Probe ffmpeg availability on mount
  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const res = await fetch("/api/compose");
        const j = await res.json();
        if (cancelled) return;
        setFfStatus({ loading: false, ok: !!j.ok, version: j.version, error: j.error });
      } catch (e) {
        if (cancelled) return;
        setFfStatus({ loading: false, ok: false, error: (e as Error).message });
      }
    })();
    return () => {
      cancelled = true;
    };
  }, []);

  // Poll active task
  useEffect(() => {
    if (!task || task.status === "done" || task.status === "error" || task.status === "aborted") return;
    let cancelled = false;
    const tick = async () => {
      try {
        const res = await fetch(`/api/tasks/${task.id}`);
        if (!res.ok) return;
        const j = await res.json();
        if (cancelled) return;
        setTask({
          id: j.id,
          status: j.status,
          url: j.url,
          error: j.error,
          elapsed_s: j.elapsed_s,
          mean_elapsed_s: j.mean_elapsed_s,
        });
      } catch {}
    };
    const handle = setInterval(tick, 1500);
    tick();
    return () => {
      cancelled = true;
      clearInterval(handle);
    };
  }, [task]);

  const seqClips = useMemo(
    () => sequence.map((id) => videos.find((v) => v.id === id)).filter((v): v is GalleryClip => !!v),
    [sequence, videos],
  );

  const toggle = useCallback((id: string) => {
    setSequence((prev) => (prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id]));
  }, []);
  const moveUp = useCallback((idx: number) => {
    setSequence((prev) => {
      if (idx <= 0) return prev;
      const next = [...prev];
      [next[idx - 1], next[idx]] = [next[idx], next[idx - 1]];
      return next;
    });
  }, []);
  const moveDown = useCallback((idx: number) => {
    setSequence((prev) => {
      if (idx >= prev.length - 1) return prev;
      const next = [...prev];
      [next[idx], next[idx + 1]] = [next[idx + 1], next[idx]];
      return next;
    });
  }, []);
  const removeAt = useCallback((idx: number) => {
    setSequence((prev) => prev.filter((_, i) => i !== idx));
  }, []);
  const clearSeq = useCallback(() => setSequence([]), []);

  const submit = useCallback(async () => {
    if (seqClips.length < 2) {
      alert("至少选 2 段视频才能拼接");
      return;
    }
    try {
      const res = await fetch("/api/compose", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          urls: seqClips.map((c) => c.url),
          reencode,
        }),
      });
      const j = await res.json();
      if (!res.ok || j.error) {
        alert(`合成失败:\n${j.error}`);
        return;
      }
      setTask({
        id: j.id,
        status: "running",
        elapsed_s: 0,
        mean_elapsed_s: null,
      });
    } catch (e) {
      alert(`合成失败: ${(e as Error).message}`);
    }
  }, [seqClips, reencode]);

  const abort = useCallback(async () => {
    if (!task) return;
    try {
      await fetch(`/api/tasks/${task.id}`, { method: "DELETE" });
    } catch {}
  }, [task]);

  // ffmpeg not installed?
  if (!ffStatus.loading && !ffStatus.ok) {
    return (
      <div className="card p-6 max-w-2xl">
        <h2 className="text-base font-semibold mb-3">⚠️ 需要安装 ffmpeg</h2>
        <p className="text-sm mb-4" style={{ color: "var(--ink-soft)" }}>
          合成功能用系统 ffmpeg 拼接多段 mp4(快、稳、跨平台)。本机暂时没装,装一次就能用了:
        </p>
        <div className="font-mono text-xs p-3 rounded mb-3" style={{ background: "var(--surface-sunken)" }}>
          <div># macOS</div>
          <div>brew install ffmpeg</div>
          <div className="mt-2"># Ubuntu / Debian</div>
          <div>sudo apt install ffmpeg</div>
          <div className="mt-2"># Windows (PowerShell)</div>
          <div>winget install ffmpeg</div>
        </div>
        <p className="text-xs mb-4" style={{ color: "var(--ink-soft)" }}>
          装完直接点下面"重试" — Node 进程会重新检测 PATH 和常见路径。
        </p>
        <button
          className="btn"
          onClick={async () => {
            setFfStatus({ loading: true, ok: false });
            const res = await fetch("/api/compose");
            const j = await res.json();
            setFfStatus({ loading: false, ok: !!j.ok, version: j.version, error: j.error });
          }}
        >
          ⟳ 重试检测
        </button>
        {ffStatus.error && (
          <details className="mt-4 text-[11px]" style={{ color: "var(--ink-soft)" }}>
            <summary className="cursor-pointer">探针错误详情</summary>
            <pre className="mt-2 whitespace-pre-wrap break-all">{ffStatus.error}</pre>
          </details>
        )}
      </div>
    );
  }

  return (
    <div className="flex flex-col gap-6">
      {/* Header / explanation */}
      <div className="card p-4">
        <div className="flex items-center justify-between gap-4 flex-wrap">
          <div>
            <h2 className="text-base font-semibold">✂️ 合成拼接</h2>
            <p className="text-xs mt-1" style={{ color: "var(--ink-soft)" }}>
              选 2-30 段已生成的视频,顺序拼成一整段 mp4。底层走系统 ffmpeg
              {ffStatus.version ? ` ${ffStatus.version}` : ""}。
            </p>
          </div>
          <label className="flex items-center gap-2 text-xs cursor-pointer">
            <input
              type="checkbox"
              checked={reencode}
              onChange={(e) => setReencode(e.target.checked)}
            />
            <span style={{ color: "var(--ink-soft)" }}>
              强制重编码(慢但兼容,不同分辨率/编码混拼时勾上)
            </span>
          </label>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-[1fr_360px] gap-5">
        {/* Left: pickable gallery */}
        <div>
          <h3 className="text-sm font-medium mb-3" style={{ color: "var(--ink-soft)" }}>
            画廊视频 · {videos.length}{" "}
            <span className="font-normal">
              ({sequence.length} 已选)
            </span>
          </h3>
          {videos.length === 0 ? (
            <p className="text-sm p-6" style={{ color: "var(--ink-soft)" }}>
              画廊里还没有视频。先去前面 tab 生成几段,再回来拼。
            </p>
          ) : (
            <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
              {videos.map((v) => {
                const idx = sequence.indexOf(v.id);
                const selected = idx >= 0;
                return (
                  <button
                    key={v.id}
                    type="button"
                    onClick={() => toggle(v.id)}
                    className="card overflow-hidden flex flex-col text-left relative"
                    style={{
                      borderColor: selected ? "var(--accent)" : "var(--border)",
                      boxShadow: selected ? "0 0 0 2px var(--accent-soft)" : undefined,
                    }}
                  >
                    <div
                      className="w-full"
                      style={{ aspectRatio: "16/10", background: "var(--surface-sunken)" }}
                    >
                      {v.poster ? (
                        // eslint-disable-next-line @next/next/no-img-element
                        <img
                          src={v.poster}
                          alt=""
                          className="w-full h-full object-cover"
                          loading="lazy"
                        />
                      ) : (
                        <video
                          src={v.url}
                          className="w-full h-full object-cover bg-black"
                          preload="metadata"
                          muted
                        />
                      )}
                    </div>
                    {selected && (
                      <span
                        className="absolute top-2 right-2 w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold"
                        style={{ background: "var(--accent)", color: "white" }}
                      >
                        {idx + 1}
                      </span>
                    )}
                    <div className="p-2.5">
                      <div className="text-[11px] line-clamp-2" style={{ color: "var(--ink-soft)" }}>
                        {v.prompt || "(无 prompt)"}
                      </div>
                      <div className="text-[10px] mt-1" style={{ color: "var(--ink-soft)" }}>
                        {v.model} · {v.elapsed_s}s
                      </div>
                    </div>
                  </button>
                );
              })}
            </div>
          )}
        </div>

        {/* Right: sequence + render */}
        <aside className="card p-4 flex flex-col gap-3 self-start sticky top-20" style={{ maxHeight: "calc(100vh - 6rem)" }}>
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-medium">序列 · {sequence.length}</h3>
            {sequence.length > 0 && (
              <button onClick={clearSeq} className="btn btn-ghost text-xs">
                清空
              </button>
            )}
          </div>

          {sequence.length === 0 ? (
            <p className="text-xs p-3" style={{ color: "var(--ink-soft)" }}>
              在左侧点视频卡片加入序列。卡片右上的数字是它在最终视频里的顺序。
            </p>
          ) : (
            <ul className="flex flex-col gap-1.5 overflow-y-auto" style={{ maxHeight: "60vh" }}>
              {seqClips.map((c, idx) => (
                <li
                  key={`${c.id}-${idx}`}
                  className="card-sunken p-2 flex items-center gap-2 text-xs"
                >
                  <span
                    className="w-5 h-5 rounded-full flex items-center justify-center font-bold shrink-0"
                    style={{ background: "var(--accent)", color: "white", fontSize: "10px" }}
                  >
                    {idx + 1}
                  </span>
                  {c.poster && (
                    // eslint-disable-next-line @next/next/no-img-element
                    <img
                      src={c.poster}
                      alt=""
                      className="w-10 h-10 object-cover rounded shrink-0"
                    />
                  )}
                  <span className="flex-1 truncate" title={c.prompt}>
                    {c.prompt || "(无 prompt)"}
                  </span>
                  <div className="flex flex-col gap-0.5 shrink-0">
                    <button
                      onClick={() => moveUp(idx)}
                      disabled={idx === 0}
                      className="text-[10px] leading-none px-1"
                      style={{ color: "var(--ink-soft)" }}
                      title="上移"
                    >
                      ▲
                    </button>
                    <button
                      onClick={() => moveDown(idx)}
                      disabled={idx === seqClips.length - 1}
                      className="text-[10px] leading-none px-1"
                      style={{ color: "var(--ink-soft)" }}
                      title="下移"
                    >
                      ▼
                    </button>
                  </div>
                  <button
                    onClick={() => removeAt(idx)}
                    className="text-xs shrink-0"
                    style={{ color: "var(--ink-soft)" }}
                    title="移除"
                  >
                    ✕
                  </button>
                </li>
              ))}
            </ul>
          )}

          <button
            onClick={submit}
            disabled={sequence.length < 2 || !!(task && task.status === "running")}
            className="btn btn-primary"
          >
            {task?.status === "running" ? "拼接中…" : `🎬 合成 ${sequence.length} 段`}
          </button>

          {/* Active task panel */}
          {task && (
            <div className="card-sunken p-3 flex flex-col gap-2 text-xs">
              {task.status === "running" && (
                <>
                  <div className="flex items-center justify-between">
                    <span className="flex items-center gap-1.5">
                      <span className="pulse-dot" />
                      拼接中
                    </span>
                    <button onClick={abort} className="btn btn-ghost text-xs">
                      ✕ 停止
                    </button>
                  </div>
                  <div className="text-[11px] font-mono" style={{ color: "var(--ink-soft)" }}>
                    已等 {task.elapsed_s}s
                    {task.mean_elapsed_s ? ` · 平均 ${task.mean_elapsed_s}s` : ""}
                  </div>
                  {task.error && task.error.length < 80 && (
                    <div className="text-[11px]" style={{ color: "var(--ink-soft)" }}>
                      {task.error}
                    </div>
                  )}
                </>
              )}
              {task.status === "done" && task.url && (
                <>
                  <div style={{ color: "var(--ok)" }}>✓ 合成完成 · 用时 {task.elapsed_s}s</div>
                  <video
                    src={task.url}
                    controls
                    className="w-full rounded"
                    style={{ background: "black", maxHeight: "200px" }}
                  />
                  <div className="flex gap-2 flex-wrap">
                    <button
                      className="btn btn-ghost text-xs"
                      onClick={() => onOpen?.({ kind: "video", url: task.url! })}
                    >
                      ⤢ 全屏看
                    </button>
                    <a
                      href={task.url}
                      download
                      className="btn btn-ghost text-xs"
                    >
                      ↓ 下载 mp4
                    </a>
                    <button
                      className="btn btn-ghost text-xs"
                      onClick={async () => {
                        const tag = `<video controls src="${location.origin}${task.url}" width="640"></video>`;
                        await navigator.clipboard.writeText(tag);
                        alert("已复制 <video> 内联标签。注意:URL 是 localhost,只能在本机看。要持久化分享,请用任意上传工具传到 COS / 其它图床。");
                      }}
                    >
                      复制内联
                    </button>
                  </div>
                  <p className="text-[10px]" style={{ color: "var(--ink-soft)" }}>
                    文件落 ~/work/video-studio/public/composed/{task.id}.mp4 · 重启 dev server 不会丢
                  </p>
                </>
              )}
              {task.status === "error" && (
                <>
                  <div style={{ color: "var(--err)" }}>⚠ 失败</div>
                  <pre className="text-[11px] whitespace-pre-wrap break-words" style={{ color: "var(--ink-soft)" }}>
                    {task.error?.slice(0, 400) ?? "(无错误信息)"}
                  </pre>
                  {!reencode && (
                    <button
                      className="btn text-xs"
                      onClick={() => {
                        setReencode(true);
                        setTask(null);
                      }}
                    >
                      勾选"重编码"再试
                    </button>
                  )}
                </>
              )}
              {task.status === "aborted" && (
                <div style={{ color: "var(--ink-soft)" }}>⏹ 已停止</div>
              )}
            </div>
          )}
        </aside>
      </div>

      {lightbox && <MediaLightbox item={lightbox} onClose={() => setLightbox(null)} />}
    </div>
  );
}

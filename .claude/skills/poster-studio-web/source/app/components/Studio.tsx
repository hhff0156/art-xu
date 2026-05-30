"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { TopBar } from "./TopBar";
import { PosterForm, DEFAULT_FORM, PosterFormState, formToBrief, validateForm } from "./PosterForm";
import { PromptPreview } from "./PromptPreview";
import { GalleryDrawer, GalleryEntry } from "./GalleryDrawer";
import { MediaCard } from "./MediaCard";
import { MediaLightbox, MediaItem } from "./MediaLightbox";
import { MotionTab, MotionPresetInfo } from "./MotionTab";

interface TaskState {
  id: string;
  status: "queued" | "running" | "done" | "error" | "aborted";
  url?: string;
  poster?: string;
  prompt?: string;
  model?: string;
  params?: Record<string, unknown>;
  aspect_tag?: string;
  story_title?: string;
  genre?: string;
  elapsed_s?: number;
  mean_elapsed_s?: number | null;
  error?: string;
  pinned?: boolean;
  copied?: boolean;
  // For retry
  retryArgs?: {
    mode: "single" | "four-up" | "motion";
    payload: Record<string, unknown>;
  };
}

type Tab = "single" | "four-up" | "motion";

export function Studio() {
  const title = process.env.NEXT_PUBLIC_TITLE ?? "海报工作台";

  // ---- health
  const [health, setHealth] = useState<{
    loading: boolean;
    ok: boolean;
    tools?: string[];
    error?: string;
    studioUser?: string | null;
    vaultRoot?: string | null;
  }>({ loading: true, ok: false });

  useEffect(() => {
    fetch("/api/health")
      .then((r) => r.json())
      .then((j) => setHealth({ loading: false, ok: j.ok, tools: j.tools, error: j.error, studioUser: j.studioUser, vaultRoot: j.vaultRoot }))
      .catch((e) => setHealth({ loading: false, ok: false, error: (e as Error).message }));
  }, []);

  // ---- meta (genres / directors / etc.)
  const [meta, setMeta] = useState<{
    genres: string[];
    directors: string[];
    recommended: Record<string, string[]>;
    motion_presets: MotionPresetInfo[];
  } | null>(null);

  useEffect(() => {
    fetch("/api/meta")
      .then((r) => r.json())
      .then(setMeta)
      .catch(() => {
        /* noop */
      });
  }, []);

  // ---- form state
  const [form, setForm] = useState<PosterFormState>(DEFAULT_FORM);

  // ---- tab
  const [tab, setTab] = useState<Tab>("single");

  // ---- results (most-recent first)
  const [tasks, setTasks] = useState<TaskState[]>([]);

  // ---- lightbox
  const [lightboxItem, setLightboxItem] = useState<MediaItem | null>(null);

  // ---- gallery refresh trigger
  const [galleryKey, setGalleryKey] = useState(0);

  // ---- motion tab: which source url is queued (from gallery click)
  const [motionSourceUrl, setMotionSourceUrl] = useState<string>("");

  // ---- toast
  const [toast, setToast] = useState<string | null>(null);

  // ---- 会话控制(和超模台 ChatView 一致):清空当前时 bump 一下 formKey,
  // 强制 PosterForm / MotionTab 等子组件重挂载丢内部输入 state
  const [formKey, setFormKey] = useState(0);
  function newConvTab() {
    window.open(location.pathname + location.search, "_blank", "noopener");
  }
  function clearCurrent() {
    if (!confirm("清空本 tab 的表单和本次生成任务?(画廊不受影响)")) return;
    setForm(DEFAULT_FORM);
    setTasks([]);
    setLightboxItem(null);
    setMotionSourceUrl("");
    setToast(null);
    setTab("single");
    setFormKey((k) => k + 1);
  }
  useEffect(() => {
    if (!toast) return;
    const handle = setTimeout(() => setToast(null), 3000);
    return () => clearTimeout(handle);
  }, [toast]);

  // ---- live preview brief (avoid sending until form has enough data)
  const previewBrief = useMemo(() => {
    if (!form.story_title || !form.logline || !form.key_object || !form.genre || !form.director_anchor) return null;
    return formToBrief(form);
  }, [form]);

  // ---- poll tasks
  const pollingRef = useRef<Set<string>>(new Set());

  useEffect(() => {
    const pendingIds = tasks
      .filter((t) => t.status === "queued" || t.status === "running")
      .map((t) => t.id);
    for (const id of pendingIds) {
      if (pollingRef.current.has(id)) continue;
      pollingRef.current.add(id);
      void pollTask(id);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tasks]);

  async function pollTask(id: string) {
    while (true) {
      try {
        const res = await fetch(`/api/tasks/${id}`);
        if (!res.ok) {
          updateTask(id, { status: "error", error: `task fetch HTTP ${res.status}` });
          break;
        }
        const j = await res.json();
        updateTask(id, {
          status: j.status,
          url: j.url,
          poster: j.poster,
          error: j.error,
          elapsed_s: j.elapsed_s,
          mean_elapsed_s: j.mean_elapsed_s,
          prompt: j.prompt,
          params: j.params,
          aspect_tag: j.aspect_tag,
          story_title: j.story_title,
          genre: j.genre,
        });
        if (j.status === "done" || j.status === "error" || j.status === "aborted") {
          setGalleryKey((k) => k + 1);
          break;
        }
      } catch (e) {
        // Network failure — retry after a delay
        console.warn("poll", id, e);
      }
      await new Promise((r) => setTimeout(r, 2000));
    }
    pollingRef.current.delete(id);
  }

  function updateTask(id: string, patch: Partial<TaskState>) {
    setTasks((prev) => prev.map((t) => (t.id === id ? { ...t, ...patch } : t)));
  }

  async function abortTask(id: string) {
    try {
      await fetch(`/api/tasks/${id}`, { method: "DELETE" });
    } catch {
      /* ignore */
    }
  }

  function addTasksFromIds(ids: string[], retryArgs?: TaskState["retryArgs"]) {
    setTasks((prev) => [
      ...ids.map<TaskState>((id) => ({
        id,
        status: "queued",
        story_title: form.story_title,
        genre: form.genre,
        retryArgs,
      })),
      ...prev,
    ]);
  }

  async function generateSingle() {
    const err = validateForm(form);
    if (err) { setToast(err); return; }
    const payload = {
      mode: "single" as const,
      brief: formToBrief(form),
      quality: form.quality,
    };
    try {
      const res = await fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const j = await res.json();
      if (!res.ok) { setToast(`生成失败:${j.error ?? `HTTP ${res.status}`}`); return; }
      addTasksFromIds(j.task_ids, { mode: "single", payload });
    } catch (e) {
      setToast(`网络错误:${(e as Error).message}`);
    }
  }

  async function generateFourUp() {
    const err = validateForm(form);
    if (err) { setToast(err); return; }
    const payload = {
      mode: "four-up" as const,
      brief: formToBrief(form),
      quality: form.quality,
    };
    try {
      const res = await fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const j = await res.json();
      if (!res.ok) { setToast(`生成失败:${j.error ?? `HTTP ${res.status}`}`); return; }
      addTasksFromIds(j.task_ids, { mode: "four-up", payload });
    } catch (e) {
      setToast(`网络错误:${(e as Error).message}`);
    }
  }

  async function generateMotion(args: {
    source_url: string;
    preset_id: string;
    story_title?: string;
    genre?: string;
    director_anchor?: string;
    ratio?: string;
    resolution?: string;
    duration?: number;
  }) {
    const payload = { mode: "motion" as const, ...args };
    try {
      const res = await fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const j = await res.json();
      if (!res.ok) { setToast(`生成失败:${j.error ?? `HTTP ${res.status}`}`); return; }
      addTasksFromIds(j.task_ids, { mode: "motion", payload });
    } catch (e) {
      setToast(`网络错误:${(e as Error).message}`);
    }
  }

  async function retryTask(t: TaskState) {
    if (!t.retryArgs) { setToast("没有重试参数,请重新填表生成"); return; }
    try {
      const res = await fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(t.retryArgs.payload),
      });
      const j = await res.json();
      if (!res.ok) { setToast(`重试失败:${j.error ?? `HTTP ${res.status}`}`); return; }
      addTasksFromIds(j.task_ids, t.retryArgs);
      // Mark old task as superseded (still visible but unchanged)
    } catch (e) {
      setToast(`网络错误:${(e as Error).message}`);
    }
  }

  async function copyInline(t: TaskState) {
    if (!t.url) return;
    const text = taskKind(t) === "video" ? `<video controls poster="${t.poster ?? ""}" src="${t.url}" width="640"></video>` : `![](${t.url})`;
    try {
      await navigator.clipboard.writeText(text);
      updateTask(t.id, { copied: true });
      setTimeout(() => updateTask(t.id, { copied: false }), 1500);
    } catch {
      setToast("剪贴板访问被拒绝");
    }
  }

  async function pinToVault(t: TaskState) {
    if (!t.url) return;
    const isVideo = t.params && (t.aspect_tag?.startsWith("motion") ?? false);
    const kind: "image" | "video" = t.aspect_tag?.startsWith("motion") || isVideo ? "video" : "image";
    const desc = `${t.story_title ?? "(无标题)"} · ${t.genre ?? ""} · ${t.aspect_tag ?? ""}`.replace(/\s·\s\s/g, " · ").trim();
    try {
      const res = await fetch("/api/promote", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          kind,
          url: t.url,
          description: desc,
          model: t.model ?? (kind === "video" ? "Seedance 2.0" : "GPT-image-2"),
          poster: t.poster,
        }),
      });
      const j = await res.json();
      if (!res.ok) { setToast(`钉失败:${j.error ?? `HTTP ${res.status}`}`); return; }
      updateTask(t.id, { pinned: true });
      setToast(`已钉到 ${j.path}`);
    } catch (e) {
      setToast(`网络错误:${(e as Error).message}`);
    }
  }

  function useGalleryAsMotion(url: string) {
    setMotionSourceUrl(url);
    setTab("motion");
    setToast("已切到运动海报 tab,源图已填入");
  }

  function openGalleryEntry(entry: GalleryEntry) {
    setLightboxItem({
      kind: entry.kind,
      url: entry.url,
      poster: entry.poster,
      meta: {
        prompt: entry.prompt,
        model: entry.model,
        params: entry.params,
        elapsed_s: entry.elapsed_s,
        aspect_tag: entry.aspect_tag,
        story_title: entry.story_title,
        genre: entry.genre,
      },
    });
  }

  // -------- task kind helper
  function taskKind(t: TaskState): "image" | "video" {
    return t.aspect_tag?.startsWith("motion") ? "video" : "image";
  }

  // -------- render

  return (
    <div className="min-h-screen flex flex-col">
      <TopBar title={title} health={health} onNewConv={newConvTab} onClearCurrent={clearCurrent} />

      <div className="flex-1 flex">
        <GalleryDrawer
          refreshKey={galleryKey}
          onUseAsMotionSource={useGalleryAsMotion}
          onOpen={openGalleryEntry}
        />

        <main className="flex-1 max-w-[1100px] mx-auto px-6 py-6 flex flex-col gap-6">
          {/* Tab nav */}
          <div className="flex items-center justify-between">
            <div className="tab-nav">
              <button
                data-active={tab === "single"}
                onClick={() => setTab("single")}
                className="tab-btn"
              >
                单稿生成
              </button>
              <button
                data-active={tab === "four-up"}
                onClick={() => setTab("four-up")}
                className="tab-btn"
              >
                一稿四出
              </button>
              <button
                data-active={tab === "motion"}
                onClick={() => setTab("motion")}
                className="tab-btn"
              >
                运动海报
              </button>
            </div>
            <div className="text-xs" style={{ color: "var(--ink-mute)" }}>
              {tasks.length > 0 && `进行中 / 完成 ${tasks.length} 个任务`}
            </div>
          </div>

          {/* Form panel */}
          {(tab === "single" || tab === "four-up") && (
            <>
              <PosterForm
                state={form}
                onChange={setForm}
                meta={meta ? { genres: meta.genres, directors: meta.directors, recommended: meta.recommended } : undefined}
                showAspect={tab === "single"}
              />
              {previewBrief && (
                <PromptPreview brief={tab === "four-up" ? { ...previewBrief, aspect: "2:3" } : previewBrief} />
              )}
              <div className="flex justify-end">
                {tab === "single" ? (
                  <button className="btn btn-primary" onClick={generateSingle} disabled={!health.ok}>
                    生成海报
                  </button>
                ) : (
                  <button className="btn btn-primary" onClick={generateFourUp} disabled={!health.ok}>
                    生成一稿四出(2:3 / 16:9 / 1:1 / 9:16)
                  </button>
                )}
              </div>
            </>
          )}

          {tab === "motion" && meta && (
            <MotionTab
              key={`motion-${formKey}`}
              presets={meta.motion_presets}
              initialSourceUrl={motionSourceUrl}
              onGenerate={generateMotion}
              defaultStory={form.story_title || undefined}
              defaultGenre={form.genre}
              defaultDirector={form.director_anchor}
            />
          )}

          {/* Results */}
          {tasks.length > 0 && (
            <div className="flex flex-col gap-3">
              <div className="text-sm font-medium" style={{ color: "var(--ink-soft)" }}>
                生成结果
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
                {tasks.map((t) => (
                  <MediaCard
                    key={t.id}
                    status={t.status}
                    kind={taskKind(t)}
                    prompt={t.prompt}
                    url={t.url}
                    poster={t.poster}
                    model={t.model ?? (taskKind(t) === "video" ? "Seedance 2.0" : "GPT-image-2")}
                    params={t.params}
                    aspect_tag={t.aspect_tag}
                    story_title={t.story_title}
                    genre={t.genre}
                    elapsed_s={t.elapsed_s}
                    mean_elapsed_s={t.mean_elapsed_s}
                    error={t.error}
                    onOpen={(item) => setLightboxItem(item)}
                    onAbort={() => abortTask(t.id)}
                    onCopy={() => copyInline(t)}
                    copied={t.copied}
                    onPin={t.status === "done" ? () => pinToVault(t) : undefined}
                    pinned={t.pinned}
                    onUseAsMotionSource={
                      t.status === "done" && taskKind(t) === "image"
                        ? () => useGalleryAsMotion(t.url!)
                        : undefined
                    }
                    onRetry={
                      (t.status === "error" || t.status === "aborted") && t.retryArgs
                        ? () => retryTask(t)
                        : undefined
                    }
                  />
                ))}
              </div>
            </div>
          )}
        </main>
      </div>

      {/* Lightbox */}
      {lightboxItem && <MediaLightbox item={lightboxItem} onClose={() => setLightboxItem(null)} />}

      {/* Toast */}
      {toast && (
        <div
          className="fixed bottom-4 right-4 z-[60] card px-4 py-2.5 shadow-md text-sm"
          style={{ background: "var(--surface)", borderColor: "var(--border-strong)", maxWidth: "70vw" }}
        >
          {toast}
        </div>
      )}
    </div>
  );
}

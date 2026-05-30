"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { TopBar } from "./TopBar";
import { GenerateForm, type GenTool, type SubmitPayload } from "./GenerateForm";
import { CharacterPanel, type CharacterCard } from "./CharacterPanel";
import { MediaCard } from "./MediaCard";
import { MediaLightbox, type MediaItem } from "./MediaLightbox";
import { Composer } from "./Composer";
import { CanvasTab } from "./CanvasTab";

// "compose" 不是 vault-media MCP 的工具,但它在 UI 上和 4 个生成工具并列做 tab。
// 用一个 union 区分:活跃 tab 要么是 GenTool 要么是 "compose"。
type StudioTab = GenTool | "compose" | "canvas";

const TITLE = process.env.NEXT_PUBLIC_TITLE ?? "Video Studio";

interface TaskRecord {
  id: string;
  kind: "image" | "video";
  tool: string;
  status: "queued" | "running" | "done" | "error" | "aborted";
  prompt: string;
  params: Record<string, unknown>;
  poster?: string;
  characters?: string[];
  url?: string;
  error?: string;
  startedAt: number;
  completedAt?: number;
  elapsed_s: number;
  mean_elapsed_s?: number | null;
}

interface GalleryEntry {
  id: string;
  kind: "image" | "video";
  model: string;
  tool: string;
  url: string;
  poster?: string;
  prompt: string;
  params: Record<string, unknown>;
  characters?: string[];
  elapsed_s: number;
  ts: string;
}

const TOOL_LABELS: Record<GenTool, string> = {
  text_to_video: "文生视频",
  image_to_video: "图生视频",
  veo_text_to_video: "Veo 8s",
  generate_image: "文生图",
};

const TOOL_MODELS: Record<string, string> = {
  text_to_video: "Seedance 2.0",
  image_to_video: "Seedance 2.0",
  veo_text_to_video: "Veo 3.1",
  generate_image: "GPT-image-2",
  compose: "ffmpeg concat",
};

// Composer 不是生成,是剪辑/拼接 —— 单独切出来,提示文案不同
const COMPOSE_LABEL = "合成拼接";

export function Studio() {
  const [tab, setTab] = useState<StudioTab>("text_to_video");
  // 兼容内部仍叫 tool 的代码:只有当 tab 是 GenTool 时才传给 GenerateForm
  const tool: GenTool = tab === "compose" || tab === "canvas" ? "text_to_video" : tab;
  const setTool = (t: GenTool) => setTab(t);
  const [characters, setCharacters] = useState<CharacterCard[]>([]);
  const [activeTasks, setActiveTasks] = useState<Record<string, TaskRecord>>({});
  const [gallery, setGallery] = useState<GalleryEntry[]>([]);
  const [lightbox, setLightbox] = useState<MediaItem | null>(null);
  const [copiedId, setCopiedId] = useState<string | null>(null);
  const [galleryFilter, setGalleryFilter] = useState<"all" | "image" | "video">("all");
  const [prefillImageUrl, setPrefillImageUrl] = useState<string | null>(null);
  // 「清空当前」时 bump 一下,强制 GenerateForm / Composer 重新挂载、丢掉它们自己的内部 state
  const [formKey, setFormKey] = useState(0);

  const [health, setHealth] = useState<{
    loading: boolean;
    ok: boolean;
    tools?: string[];
    error?: string;
    studioUser?: string;
    vaultRoot?: string;
  }>({ loading: true, ok: false });

  // ── Notification permission (ask on first interaction)
  const notifAsked = useRef(false);
  const requestNotif = useCallback(() => {
    if (notifAsked.current) return;
    notifAsked.current = true;
    if (typeof Notification !== "undefined" && Notification.permission === "default") {
      try {
        Notification.requestPermission();
      } catch {}
    }
  }, []);

  // ── Load health on mount
  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const res = await fetch("/api/health");
        const j = await res.json();
        if (!cancelled) {
          setHealth({
            loading: false,
            ok: !!j.ok,
            tools: j.tools,
            error: j.error,
            studioUser: j.studioUser,
            vaultRoot: j.vaultRoot,
          });
        }
      } catch (e) {
        if (!cancelled) {
          setHealth({ loading: false, ok: false, error: (e as Error).message });
        }
      }
    })();
    return () => {
      cancelled = true;
    };
  }, []);

  // ── Load characters + gallery on mount
  const reloadCharacters = useCallback(async () => {
    try {
      const res = await fetch("/api/characters");
      const j = await res.json();
      setCharacters(j.characters ?? []);
    } catch {}
  }, []);

  const reloadGallery = useCallback(async () => {
    try {
      const res = await fetch("/api/gallery?limit=200");
      const j = await res.json();
      setGallery(j.entries ?? []);
    } catch {}
  }, []);

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- mount-time data load (idiomatic)
    reloadCharacters();
    reloadGallery();
  }, [reloadCharacters, reloadGallery]);

  // ── Poll active tasks
  useEffect(() => {
    const ids = Object.keys(activeTasks).filter(
      (id) =>
        activeTasks[id].status === "queued" || activeTasks[id].status === "running",
    );
    if (ids.length === 0) return;

    let cancelled = false;
    const tick = async () => {
      for (const id of ids) {
        try {
          const res = await fetch(`/api/tasks/${id}`);
          if (!res.ok) {
            // Task record gone (server restart / in-memory task-store trim): surface it
            // instead of polling a 404 forever. Flipping the task out of queued/running
            // makes the effect's id filter drop it, stopping the perpetual spinner.
            if (res.status === 404) {
              setActiveTasks((prev) => {
                const old = prev[id];
                if (!old || (old.status !== "queued" && old.status !== "running")) return prev;
                return {
                  ...prev,
                  [id]: { ...old, status: "error", error: "任务记录丢失(HTTP 404)——服务可能已重启;若已生成可在画廊查看" },
                };
              });
            }
            continue;
          }
          const j = await res.json();
          if (cancelled) return;
          setActiveTasks((prev) => {
            const old = prev[id];
            if (!old) return prev;
            const next: TaskRecord = { ...old, ...j };
            // On terminal transition, fire notification + reload gallery
            if (
              (old.status === "queued" || old.status === "running") &&
              (next.status === "done" || next.status === "error" || next.status === "aborted")
            ) {
              if (next.status === "done") {
                try {
                  if (typeof Notification !== "undefined" && Notification.permission === "granted") {
                    new Notification("视频生成完成", {
                      body: `${next.tool} · ${next.elapsed_s}s · ${next.prompt.slice(0, 60)}`,
                      icon: next.poster || next.url,
                    });
                  }
                } catch {}
                // refresh gallery
                reloadGallery();
              }
            }
            return { ...prev, [id]: next };
          });
        } catch {}
      }
    };
    const handle = setInterval(tick, 2000);
    tick();
    return () => {
      cancelled = true;
      clearInterval(handle);
    };
  }, [activeTasks, reloadGallery]);

  // ── Submit handler
  const handleSubmit = useCallback(
    async (payload: SubmitPayload) => {
      requestNotif();
      try {
        const res = await fetch("/api/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
        const j = await res.json();
        if (j.error) {
          alert("生成失败: " + j.error);
          return;
        }
        const now = Date.now();
        setActiveTasks((prev) => ({
          ...prev,
          [j.id]: {
            id: j.id,
            kind: j.kind,
            tool: j.tool,
            status: "queued",
            prompt: payload.prompt,
            params: payload.params,
            poster: payload.poster,
            characters: payload.characters,
            startedAt: j.startedAt ?? now,
            elapsed_s: 0,
            mean_elapsed_s: null,
          },
        }));
      } catch (e) {
        alert("提交失败: " + (e as Error).message);
      }
    },
    [requestNotif],
  );

  // ── Abort
  const abortTask = useCallback(async (id: string) => {
    try {
      await fetch(`/api/tasks/${id}`, { method: "DELETE" });
    } catch {}
  }, []);

  // ── Character CRUD
  const createCharacter = useCallback(
    async (c: Omit<CharacterCard, "id" | "created">) => {
      const res = await fetch("/api/characters", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(c),
      });
      const j = await res.json();
      if (j.error) {
        alert("创建角色卡失败: " + j.error);
        return;
      }
      await reloadCharacters();
    },
    [reloadCharacters],
  );

  const deleteCharacter = useCallback(
    async (id: string) => {
      if (!confirm("删除这个角色卡?")) return;
      await fetch(`/api/characters?id=${id}`, { method: "DELETE" });
      await reloadCharacters();
    },
    [reloadCharacters],
  );

  // ── Copy inline markdown to clipboard
  const copyInline = useCallback(async (entry: { kind: "image" | "video"; url: string; poster?: string }, id: string) => {
    const snippet =
      entry.kind === "image"
        ? `![](${entry.url})`
        : entry.poster
        ? `<video controls poster="${entry.poster}" src="${entry.url}" width="640"></video>`
        : `<video controls src="${entry.url}" width="640"></video>`;
    try {
      await navigator.clipboard.writeText(snippet);
      setCopiedId(id);
      setTimeout(() => setCopiedId((prev) => (prev === id ? null : prev)), 1600);
    } catch {
      alert("复制失败,内联代码:\n" + snippet);
    }
  }, []);

  const applyAsReference = useCallback((url: string) => {
    setPrefillImageUrl(url);
    setTool("image_to_video");
    // scroll to top so user sees the form
    window.scrollTo({ top: 0, behavior: "smooth" });
  }, []);

  // 会话控制(和 transmodal-workstation ChatView 一致)
  // + 新会话:开新 tab,React 组件重新挂载 = 自然全新表单
  const newConvTab = useCallback(() => {
    window.open(location.pathname + location.search, "_blank", "noopener");
  }, []);
  // 清空当前:reset 本 tab 局部 state(画廊/角色卡是服务端持久化,不动)
  const clearCurrent = useCallback(() => {
    if (!confirm("清空本 tab 的表单和「本次会话生成」临时任务?(画廊和角色卡不受影响)")) return;
    setActiveTasks({});
    setPrefillImageUrl(null);
    setLightbox(null);
    setCopiedId(null);
    setTab("text_to_video");
    setGalleryFilter("all");
    setFormKey((k) => k + 1); // 让 GenerateForm / Composer 重挂载,清掉它们的 prompt/选项
  }, []);

  // ── Tick elapsed_s for running tasks (purely visual, no server roundtrip)
  useEffect(() => {
    const running = Object.values(activeTasks).filter(
      (t) => t.status === "queued" || t.status === "running",
    );
    if (running.length === 0) return;
    const handle = setInterval(() => {
      setActiveTasks((prev) => {
        const next: Record<string, TaskRecord> = { ...prev };
        for (const id of Object.keys(prev)) {
          const t = prev[id];
          if (t.status === "queued" || t.status === "running") {
            next[id] = { ...t, elapsed_s: Math.round((Date.now() - t.startedAt) / 1000) };
          }
        }
        return next;
      });
    }, 1000);
    return () => clearInterval(handle);
  }, [activeTasks]);

  // Sort active tasks: in-flight first, then by start time
  const sortedActive = Object.values(activeTasks).sort((a, b) => b.startedAt - a.startedAt);

  // Filter gallery
  const filteredGallery = gallery.filter((g) => galleryFilter === "all" || g.kind === galleryFilter);

  return (
    <div className="min-h-screen">
      <TopBar title={TITLE} health={health} onNewConv={newConvTab} onClearCurrent={clearCurrent} />

      <main className="max-w-[1280px] mx-auto px-6 py-6 flex flex-col gap-6">
        {/* Tab switcher */}
        <nav className="flex items-center justify-between gap-3 flex-wrap">
          <div className="tab-nav">
            {(["text_to_video", "image_to_video", "veo_text_to_video", "generate_image"] as GenTool[]).map(
              (t) => (
                <button
                  key={t}
                  className="tab-btn"
                  data-active={tab === t}
                  onClick={() => setTab(t)}
                >
                  {TOOL_LABELS[t]}
                  <span
                    className="ml-1.5 text-[10px] font-mono"
                    style={{ color: "var(--ink-soft)" }}
                  >
                    {TOOL_MODELS[t]}
                  </span>
                </button>
              ),
            )}
            <button
              key="compose"
              className="tab-btn"
              data-active={tab === "compose"}
              onClick={() => setTab("compose")}
              title="把已生成的视频拼接成一段"
            >
              ✂️ {COMPOSE_LABEL}
              <span
                className="ml-1.5 text-[10px] font-mono"
                style={{ color: "var(--ink-soft)" }}
              >
                ffmpeg
              </span>
            </button>
            <button
              key="canvas"
              className="tab-btn"
              data-active={tab === "canvas"}
              onClick={() => setTab("canvas")}
              title="节点工作流画布:把生图/生视频/拼接连成一张可运行的图"
            >
              🎬 画布
              <span
                className="ml-1.5 text-[10px] font-mono"
                style={{ color: "var(--ink-soft)" }}
              >
                React Flow
              </span>
            </button>
          </div>
          <div className="text-xs" style={{ color: "var(--ink-soft)" }}>
            {sortedActive.filter((t) => t.status === "queued" || t.status === "running").length > 0 && (
              <span>
                <span className="pulse-dot mr-1.5" />
                {sortedActive.filter((t) => t.status === "queued" || t.status === "running").length} 个进行中
              </span>
            )}
          </div>
        </nav>

        {tab === "compose" ? (
          // 合成 tab —— 单独全宽布局,不带角色卡侧栏(用不上)
          <Composer
            key={`compose-${formKey}`}
            gallery={gallery.map((g) => ({
              id: g.id,
              kind: g.kind,
              url: g.url,
              poster: g.poster,
              prompt: g.prompt,
              model: g.model,
              params: g.params,
              elapsed_s: g.elapsed_s,
              ts: g.ts,
            }))}
            onOpen={(item) => setLightbox(item)}
          />
        ) : tab === "canvas" ? (
          <CanvasTab characters={characters} />
        ) : (
        <div className="grid grid-cols-1 lg:grid-cols-[1fr_300px] gap-6">
          {/* Left: form + active tasks */}
          <div className="flex flex-col gap-5">
            <GenerateForm
              key={`gen-${formKey}`}
              tool={tool}
              characters={characters}
              onSubmit={handleSubmit}
              prefillImageUrl={prefillImageUrl}
              onConsumePrefill={() => setPrefillImageUrl(null)}
            />

            {/* Active tasks (live, not yet in gallery) */}
            {sortedActive.length > 0 && (
              <section>
                <h2 className="text-sm font-medium mb-3" style={{ color: "var(--ink-soft)" }}>
                  本次会话生成 · {sortedActive.length}
                </h2>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  {sortedActive.map((t) => (
                    <MediaCard
                      key={t.id}
                      status={t.status}
                      kind={t.kind}
                      prompt={t.prompt}
                      url={t.url}
                      poster={t.poster}
                      model={TOOL_MODELS[t.tool]}
                      params={t.params}
                      elapsed_s={t.elapsed_s}
                      mean_elapsed_s={t.mean_elapsed_s}
                      error={t.error}
                      onAbort={() => abortTask(t.id)}
                      onOpen={(item) => setLightbox(item)}
                      onCopy={t.url ? () => copyInline({ kind: t.kind, url: t.url!, poster: t.poster }, t.id) : undefined}
                      copied={copiedId === t.id}
                      onUseAsRef={t.kind === "image" && t.url ? () => applyAsReference(t.url!) : undefined}
                    />
                  ))}
                </div>
              </section>
            )}

            {/* Persisted gallery */}
            <section>
              <div className="flex items-center justify-between mb-3">
                <h2 className="text-sm font-medium" style={{ color: "var(--ink-soft)" }}>
                  画廊 · {gallery.length}
                </h2>
                <div className="tab-nav" style={{ background: "transparent", border: "none", padding: 0 }}>
                  {(["all", "image", "video"] as const).map((k) => (
                    <button
                      key={k}
                      className="pill"
                      data-active={galleryFilter === k}
                      onClick={() => setGalleryFilter(k)}
                    >
                      {k === "all" ? "全部" : k === "image" ? "图片" : "视频"}
                    </button>
                  ))}
                </div>
              </div>
              {filteredGallery.length === 0 ? (
                <p className="text-xs" style={{ color: "var(--ink-soft)" }}>
                  {gallery.length === 0
                    ? "还没有任何生成。试一下文生视频:写个简单中文 prompt,选个镜头语言,点开始。"
                    : "本筛选下无结果。"}
                </p>
              ) : (
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                  {filteredGallery.map((g) => (
                    <MediaCard
                      key={g.id}
                      status="done"
                      kind={g.kind}
                      prompt={g.prompt}
                      url={g.url}
                      poster={g.poster}
                      model={g.model}
                      params={g.params}
                      elapsed_s={g.elapsed_s}
                      onOpen={(item) => setLightbox(item)}
                      onCopy={() => copyInline({ kind: g.kind, url: g.url, poster: g.poster }, g.id)}
                      copied={copiedId === g.id}
                      onUseAsRef={g.kind === "image" ? () => applyAsReference(g.url) : undefined}
                    />
                  ))}
                </div>
              )}
            </section>
          </div>

          {/* Right: character panel */}
          <CharacterPanel
            characters={characters}
            onCreate={createCharacter}
            onDelete={deleteCharacter}
          />
        </div>
        )}

        <footer
          className="text-[11px] text-center mt-8 pt-6 border-t"
          style={{ color: "var(--ink-soft)", borderColor: "var(--border)" }}
        >
          Video Studio v0.1 · 后端走 vault-media MCP · 生成结果落 COS · 历史落
          {" "}{health.studioUser ? `20_Members/${health.studioUser}/.video-studio/` : "本机临时目录"}
        </footer>
      </main>

      {lightbox && <MediaLightbox item={lightbox} onClose={() => setLightbox(null)} />}
    </div>
  );
}

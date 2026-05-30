"use client";
import { useCallback, useEffect, useRef, useState } from "react";
import { CONV_EVENT } from "@/lib/convNav";
import { SettingsBar, DEFAULT_SETTINGS, type ChatSettings } from "./SettingsBar";
import { ToolCallCard, type ToolBlock } from "./ToolCallCard";
import { MessageBody } from "./MessageBody";

type Role = "user" | "assistant" | "system";

interface TextBlock {
  type: "text";
  text: string;
}
type Block = TextBlock | ToolBlock;

interface Message {
  id: string;
  role: Role;
  ts: number;          // when message was created
  doneAt?: number;     // when assistant turn completed (for "用时 Xs")
  content?: string;
  blocks?: Block[];
  images?: Array<{ name: string; dataUrl: string }>;
}

interface AttachedImage {
  name: string;
  mediaType: string;
  base64: string;
  dataUrl: string;
}

// LocalStorage keys — bump the trailing version when you change the shape
// of stored messages, settings, or sessions to force a clean reset.
// Messages / claude-session are per-conversation: actual key is `${PREFIX}:${convId}`.
// Settings is global (model / effort / yolo are user-wide preferences).
const STORAGE_PREFIX = "transmodal.chat.v1";
const SESSION_PREFIX = "transmodal.chat.session.v1";
const SETTINGS_KEY = "transmodal.chat.settings.v1";
// Legacy keys (pre-multi-conv) — migrated into :default on first load.
const LEGACY_STORAGE_KEY = "transmodal.chat.v1";
const LEGACY_SESSION_KEY = "transmodal.chat.session.v1";

// 前端 idle watchdog 上限。后端 idle watchdog(见 app/api/chat/route.ts):普通
// 回合 180s,vault-media 出图/出视频在途时放宽到 480s。正常情况下后端先 kill
// claude 并经 SSE emit done/error;本前端 watchdog 是「SSE 本身静默断裂」的安全网
// —— 当 TCP 半开 / 浏览器被冻结 / 网络切换导致 reader.read() 永久 hang 时,N 秒无
// 数据就主动 abort,避免 UI 永远卡在 pending。
// 不变量:前端窗口必须 > 对应的后端窗口(留 60s 缓冲),确保健康连接下后端的
// done/error 先到、不误杀慢 turn。所以前端也「媒体感知」,与后端两档对齐:
//   普通 240s = 后端 180s + 60s;媒体 540s = 后端 480s + 60s。
const FRONTEND_IDLE_MS = 240_000;
const FRONTEND_MEDIA_IDLE_MS = 540_000;

function readConvIdFromHash(): string | null {
  if (typeof window === "undefined") return null;
  const m = window.location.hash.match(/conv=([\w-]+)/);
  return m ? m[1] : null;
}

function newConvId(): string {
  // UUID v4 — collision-free even in adversarial cases. URL is longer
  // (~40 chars) but copy-paste from address bar is the norm anyway.
  return crypto.randomUUID();
}

export function ChatView({ skill }: { skill?: string } = {}) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [pending, setPending] = useState(false);
  const [backend, setBackend] = useState<string>("unknown");
  const [settings, setSettings] = useState<ChatSettings>(DEFAULT_SETTINGS);
  const [attachments, setAttachments] = useState<AttachedImage[]>([]);
  const [contextPercent, setContextPercent] = useState<number | null>(null);
  // null = not yet resolved; "default" or a 6-char id once resolved.
  const [convId, setConvId] = useState<string | null>(null);

  const sessionIdRef = useRef<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);
  const autoInvokeRef = useRef<string | null>(null);
  const autoInvokeFiredRef = useRef(false);
  // 见 FRONTEND_IDLE_MS:静默超时自动 abort 的计时器 + 标记本次 abort 是否由它触发
  const watchdogRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const watchdogTrippedRef = useRef(false);
  const scrollRef = useRef<HTMLDivElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);
  // Mirror of convId for use inside window-event listeners (avoids stale
  // closures). Kept in sync both here and synchronously inside loadConvState.
  const convIdRef = useRef<string | null>(null);
  useEffect(() => {
    convIdRef.current = convId;
  }, [convId]);

  // In-place conversation switch (no full page reload). Reads the target conv's
  // persisted messages / session from localStorage and swaps them in. setState
  // calls batch (React 19), so the persistence effect writes the TARGET conv —
  // never the previous conv's messages under the new id.
  const loadConvState = useCallback((id: string) => {
    if (convIdRef.current === id) return; // already here; ignore duplicate events
    convIdRef.current = id; // sync immediately to dedupe popstate+hashchange double-fire
    abortRef.current?.abort(); // a turn streaming in the old conv is abandoned
    let msgs: Message[] = [];
    try {
      const raw = localStorage.getItem(`${STORAGE_PREFIX}:${id}`);
      if (raw) msgs = JSON.parse(raw);
    } catch {}
    try {
      sessionIdRef.current = localStorage.getItem(`${SESSION_PREFIX}:${id}`);
    } catch {
      sessionIdRef.current = null;
    }
    autoInvokeFiredRef.current = true; // manual switch must not trigger ?invoke= auto-send
    setMessages(msgs);
    setContextPercent(null);
    setConvId(id);
  }, []);

  // Conversation navigation: smooth switches (pushState + CONV_EVENT from the
  // sidebar), plus browser back/forward (popstate) and manual hash edits.
  useEffect(() => {
    const onNav = (e: Event) => {
      const id = (e as CustomEvent<string>).detail;
      if (id) loadConvState(id);
    };
    const onPopOrHash = () => {
      const id = readConvIdFromHash();
      if (id) loadConvState(id);
    };
    window.addEventListener(CONV_EVENT, onNav);
    window.addEventListener("popstate", onPopOrHash);
    window.addEventListener("hashchange", onPopOrHash);
    return () => {
      window.removeEventListener(CONV_EVENT, onNav);
      window.removeEventListener("popstate", onPopOrHash);
      window.removeEventListener("hashchange", onPopOrHash);
    };
  }, [loadConvState]);

  useEffect(() => {
    // Resolve conversation id from URL hash. If absent, fall back to "default"
    // (matches legacy single-conv behavior) and pin it in the URL so the user
    // can see / share / bookmark which conv this tab is on.
    // Skill-scoped page (/s/[skill]): pin conv to skill-<name> + auto-invoke.
    // 但「+ 新会话」开的新 tab 会带 #conv=<uuid> —— 这种情况下尊重 hash,
    // 让同一 skill 也能有多个独立会话(否则新 tab 永远被强制回到 skill-<name>
    // 这一个 conv,「+ 新会话」就废了)。skill 名仍记录,auto-invoke 仍触发。
    if (skill) {
      autoInvokeRef.current = `/${skill}`;
      const hashConv = readConvIdFromHash();
      // 默认走 skill-<name>(向后兼容,书签/分享稳定);带了 hash UUID 就用 UUID。
      const sid = hashConv || `skill-${skill}`;
      try {
        if (readConvIdFromHash() !== sid) {
          history.replaceState(null, "", `${location.pathname}${location.search}#conv=${sid}`);
        }
      } catch {}
      setConvId(sid);
      try {
        const raw = localStorage.getItem(`${STORAGE_PREFIX}:${sid}`);
        if (raw) setMessages(JSON.parse(raw));
        sessionIdRef.current = localStorage.getItem(`${SESSION_PREFIX}:${sid}`);
        const s = localStorage.getItem(SETTINGS_KEY);
        if (s) setSettings({ ...DEFAULT_SETTINGS, ...JSON.parse(s) });
      } catch {}
      fetch("/api/chat/backend")
        .then((r) => r.json())
        .then((d) => setBackend(d.backend ?? "unknown"))
        .catch(() => {});
      return;
    }

    // Read ?invoke=skill-name before touching the URL
    try {
      const u = new URL(location.href);
      const inv = u.searchParams.get("invoke");
      if (inv) {
        autoInvokeRef.current = `/${inv}`;
        u.searchParams.delete("invoke");
        history.replaceState(null, "", u.toString());
      }
    } catch {}

    let id = readConvIdFromHash();
    if (!id) {
      id = "default";
      try {
        history.replaceState(null, "", `${location.pathname}${location.search}#conv=${id}`);
      } catch {}
      // One-shot migration: move legacy (un-suffixed) keys into :default,
      // but only if :default is empty so we never overwrite a real conv.
      try {
        const legacyMsgs = localStorage.getItem(LEGACY_STORAGE_KEY);
        if (legacyMsgs && !localStorage.getItem(`${STORAGE_PREFIX}:${id}`)) {
          localStorage.setItem(`${STORAGE_PREFIX}:${id}`, legacyMsgs);
          localStorage.removeItem(LEGACY_STORAGE_KEY);
        }
        const legacySid = localStorage.getItem(LEGACY_SESSION_KEY);
        if (legacySid && !localStorage.getItem(`${SESSION_PREFIX}:${id}`)) {
          localStorage.setItem(`${SESSION_PREFIX}:${id}`, legacySid);
          localStorage.removeItem(LEGACY_SESSION_KEY);
        }
      } catch {}
    }
    setConvId(id);

    try {
      const raw = localStorage.getItem(`${STORAGE_PREFIX}:${id}`);
      if (raw) setMessages(JSON.parse(raw));
      sessionIdRef.current = localStorage.getItem(`${SESSION_PREFIX}:${id}`);
      const s = localStorage.getItem(SETTINGS_KEY);
      if (s) setSettings({ ...DEFAULT_SETTINGS, ...JSON.parse(s) });
    } catch {}
    fetch("/api/chat/backend")
      .then((r) => r.json())
      .then((d) => setBackend(d.backend ?? "unknown"))
      .catch(() => {});

    // Hash-driven conv switching is handled by the dedicated listener effect
    // above (loadConvState) — no full reload here anymore.
  }, []);

  useEffect(() => {
    if (!convId) return; // skip persistence until conv is resolved
    try {
      localStorage.setItem(`${STORAGE_PREFIX}:${convId}`, JSON.stringify(messages));
    } catch {}
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages, convId]);

  // Vault-side persistence for cross-conversation reference. Debounced 200ms
  // to coalesce streaming deltas — a long assistant turn can emit 50+ state
  // updates; we only need the final shape for Read-from-another-tab.
  const persistTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  useEffect(() => {
    if (!convId || messages.length === 0) return;
    if (persistTimerRef.current) clearTimeout(persistTimerRef.current);
    persistTimerRef.current = setTimeout(() => {
      const flat = messages.map((m) => {
        const textFromBlocks =
          m.blocks
            ?.filter((b): b is TextBlock => b.type === "text")
            .map((b) => b.text)
            .join("\n") ?? "";
        return {
          role: m.role,
          content: m.content ?? textFromBlocks,
          ts: m.ts,
        };
      });
      fetch("/api/chat/persist", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ convId, messages: flat }),
      }).catch(() => {
        /* fire-and-forget; persist failures must not break chat UX */
      });
    }, 200);
    return () => {
      if (persistTimerRef.current) clearTimeout(persistTimerRef.current);
    };
  }, [messages, convId]);

  useEffect(() => {
    try {
      localStorage.setItem(SETTINGS_KEY, JSON.stringify(settings));
    } catch {}
  }, [settings]);

  useEffect(() => {
    const el = textareaRef.current;
    if (!el) return;
    el.style.height = "auto";
    const max = Math.floor(window.innerHeight * 0.6);
    el.style.height = Math.min(Math.max(el.scrollHeight, 48), max) + "px";
  }, [input, attachments.length]);

  // ESC = 打断当前进行中的请求(等价于点 "停止" 按钮)。
  // 只在 pending 时挂载监听,避免无意义键盘事件;`isComposing` 保证 IME
  // 输入法的 ESC 取消候选词不会被误判成中止。
  useEffect(() => {
    if (!pending) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape" && !e.isComposing) {
        e.preventDefault();
        abortRef.current?.abort();
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [pending]);

  const addImageFile = async (file: File) => {
    if (!file.type.startsWith("image/")) return;
    const dataUrl = await new Promise<string>((resolve, reject) => {
      const r = new FileReader();
      r.onload = () => resolve(String(r.result));
      r.onerror = reject;
      r.readAsDataURL(file);
    });
    const base64 = dataUrl.split(",")[1] ?? "";
    setAttachments((p) => [...p, { name: file.name, mediaType: file.type, base64, dataUrl }]);
  };

  const onPickImages = () => fileInputRef.current?.click();
  const onFilesChosen = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files ?? []);
    for (const f of files) await addImageFile(f);
    if (fileInputRef.current) fileInputRef.current.value = "";
  };
  const onPaste = async (e: React.ClipboardEvent<HTMLTextAreaElement>) => {
    const items = e.clipboardData?.items;
    if (!items) return;
    for (let i = 0; i < items.length; i++) {
      const it = items[i];
      if (it.kind === "file" && it.type.startsWith("image/")) {
        const f = it.getAsFile();
        if (f) {
          e.preventDefault();
          await addImageFile(f);
        }
      }
    }
  };
  const onDrop = async (e: React.DragEvent) => {
    e.preventDefault();
    const files = Array.from(e.dataTransfer?.files ?? []);
    for (const f of files) await addImageFile(f);
  };

  // --- Block-mutation helpers (operate on one assistant message) ---
  const appendTextDelta = (msgId: string, delta: string) => {
    setMessages((m) =>
      m.map((msg) => {
        if (msg.id !== msgId) return msg;
        const blocks = [...(msg.blocks ?? [])];
        const last = blocks[blocks.length - 1];
        if (last && last.type === "text") {
          blocks[blocks.length - 1] = { type: "text", text: last.text + delta };
        } else {
          blocks.push({ type: "text", text: delta });
        }
        return { ...msg, blocks };
      }),
    );
  };
  const addToolUse = (
    msgId: string,
    tu: { id: string; name: string; input: Record<string, unknown> },
  ) => {
    setMessages((m) =>
      m.map((msg) => {
        if (msg.id !== msgId) return msg;
        const blocks = [...(msg.blocks ?? [])];
        blocks.push({
          type: "tool_use",
          id: tu.id,
          name: tu.name,
          input: tu.input,
          status: "running",
        });
        return { ...msg, blocks };
      }),
    );
  };
  const completeToolUse = (
    msgId: string,
    tr: { tool_use_id: string; content: string; is_error: boolean },
  ) => {
    setMessages((m) =>
      m.map((msg) => {
        if (msg.id !== msgId) return msg;
        const blocks = (msg.blocks ?? []).map((b) => {
          if (b.type === "tool_use" && b.id === tr.tool_use_id) {
            return {
              ...b,
              result: tr.content,
              isError: tr.is_error,
              status: tr.is_error ? "error" : "done",
            } as ToolBlock;
          }
          return b;
        });
        return { ...msg, blocks };
      }),
    );
  };

  // Auto-invoke: when ?invoke=skill-name was in the URL, send the command
  // once convId resolves and the conversation is brand-new (empty).
  useEffect(() => {
    if (!convId || autoInvokeFiredRef.current || !autoInvokeRef.current) return;
    if (messages.length > 0) return; // existing conv — don't auto-send
    autoInvokeFiredRef.current = true;
    const cmd = autoInvokeRef.current;
    autoInvokeRef.current = null;
    send(cmd);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [convId, messages.length]);

  const send = async (overrideText?: string) => {
    const text = (overrideText !== undefined ? overrideText : input).trim();
    if ((!text && attachments.length === 0) || pending) return;

    const userMsg: Message = {
      id: crypto.randomUUID(),
      role: "user",
      content: text || "(图片)",
      ts: Date.now(),
      images: attachments.length
        ? attachments.map((a) => ({ name: a.name, dataUrl: a.dataUrl }))
        : undefined,
    };
    const next = [...messages, userMsg];
    setMessages(next);
    const sentImages = attachments;
    if (overrideText === undefined) {
      setInput("");
      setAttachments([]);
    }
    setPending(true);

    const assistantId = crypto.randomUUID();
    setMessages((m) => [
      ...m,
      { id: assistantId, role: "assistant", blocks: [], ts: Date.now() },
    ]);

    const ac = new AbortController();
    abortRef.current = ac;
    watchdogTrippedRef.current = false;
    // 在途的 vault-media 工具调用(generate_image / *_to_video / edit_image)。
    // 非空时把静默窗口放宽到 FRONTEND_MEDIA_IDLE_MS,与后端的媒体窗口对齐。
    const mediaInflight = new Set<string>();
    let activeIdleMs = FRONTEND_IDLE_MS;
    const armWatchdog = () => {
      if (watchdogRef.current) clearTimeout(watchdogRef.current);
      activeIdleMs =
        mediaInflight.size > 0 ? FRONTEND_MEDIA_IDLE_MS : FRONTEND_IDLE_MS;
      watchdogRef.current = setTimeout(() => {
        watchdogTrippedRef.current = true;
        ac.abort(); // 让 reader.read() reject(AbortError),打破死循环
      }, activeIdleMs);
    };
    armWatchdog();
    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        signal: ac.signal,
        body: JSON.stringify({
          messages: next.map((m) => ({ role: m.role, content: m.content ?? "" })),
          sessionId: sessionIdRef.current,
          model: settings.model,
          effort: settings.effort,
          yolo: settings.yolo,
          images: sentImages.map((a) => ({ media_type: a.mediaType, data: a.base64 })),
        }),
      });

      if (!res.body) {
        const data = await res.json().catch(() => ({}));
        throw new Error(data.error ?? `HTTP ${res.status}`);
      }
      const reader = res.body.getReader();
      const decoder = new TextDecoder();
      let buf = "";
      while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        armWatchdog(); // 收到 chunk,重置静默计时
        buf += decoder.decode(value, { stream: true });
        const lines = buf.split("\n");
        buf = lines.pop() ?? "";
        for (const line of lines) {
          if (!line.trim()) continue;
          const ev = JSON.parse(line);
          if (ev.error) throw new Error(ev.error);
          if (typeof ev.session_id === "string") {
            sessionIdRef.current = ev.session_id;
            try {
              if (convId) localStorage.setItem(`${SESSION_PREFIX}:${convId}`, ev.session_id);
            } catch {}
          }
          if (typeof ev.delta === "string") {
            appendTextDelta(assistantId, ev.delta);
          }
          if (ev.tool_use && typeof ev.tool_use.id === "string") {
            // vault-media 生成会让后端长时间静默 —— 放宽前端静默窗口直到结果返回。
            if (
              typeof ev.tool_use.name === "string" &&
              ev.tool_use.name.startsWith("mcp__vault-media__")
            ) {
              mediaInflight.add(ev.tool_use.id);
              armWatchdog();
            }
            addToolUse(assistantId, ev.tool_use);
          }
          if (ev.tool_result && typeof ev.tool_result.tool_use_id === "string") {
            // 媒体调用返回 → 恢复普通静默窗口。
            if (mediaInflight.delete(ev.tool_result.tool_use_id)) {
              armWatchdog();
            }
            completeToolUse(assistantId, ev.tool_result);
          }
          if (ev.usage && typeof ev.usage.contextPercent === "number") {
            setContextPercent(ev.usage.contextPercent);
          }
        }
      }
    } catch (e) {
      const err = e as Error;
      // AbortError 有两种来源:用户点停止/ESC,或前端 idle watchdog 静默超时。
      let note: string;
      if (err.name === "AbortError") {
        note = watchdogTrippedRef.current
          ? `\n\n⚠️ 连接静默超过 ${activeIdleMs / 1000}s 无数据,已自动停止。后端可能已完成(刷新页面看 conv 历史),或直接发新消息继续。`
          : "\n\n⏹ 已停止";
      } else {
        note = `\n\n❌ ${err.message}`;
      }
      appendTextDelta(assistantId, note);
    } finally {
      abortRef.current = null;
      if (watchdogRef.current) {
        clearTimeout(watchdogRef.current);
        watchdogRef.current = null;
      }
      setMessages((m) =>
        m.map((msg) =>
          msg.id === assistantId ? { ...msg, doneAt: Date.now() } : msg,
        ),
      );
      setPending(false);
    }
  };

  const stop = () => {
    abortRef.current?.abort();
  };

  const onKey = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) {
      e.preventDefault();
      send();
    }
  };

  const clearAll = () => {
    if (!convId) return;
    const label = convId === "default" ? "默认会话" : `会话 ${convId.slice(0, 8)}`;
    if (confirm(`清空当前${label}的对话历史?`)) {
      setMessages([]);
      setContextPercent(null);
      sessionIdRef.current = null;
      try {
        localStorage.removeItem(`${STORAGE_PREFIX}:${convId}`);
        localStorage.removeItem(`${SESSION_PREFIX}:${convId}`);
      } catch {}
    }
  };

  const newConvTab = () => {
    const id = newConvId();
    const url = `${location.pathname}${location.search}#conv=${id}`;
    window.open(url, "_blank", "noopener");
  };

  // 🔄 重置会话:丢掉 claude --resume 的 sessionId(下一条消息从空上下文重开),
  // 但保留 UI 里已有的消息显示。context% 飙高时一键清场,不必开新 tab。
  // 与 clearAll 的区别:clearAll 连消息一起清空;这里只断 session、留历史。
  const resetSession = () => {
    if (!convId || pending) return;
    sessionIdRef.current = null;
    try {
      localStorage.removeItem(`${SESSION_PREFIX}:${convId}`);
    } catch {}
    setContextPercent(null);
    // 插一条系统分隔提示,让用户看见"从这里开始上下文清空了"。
    setMessages((m) => [
      ...m,
      {
        id: crypto.randomUUID(),
        role: "system",
        ts: Date.now(),
        content:
          "🔄 已重置会话 — 以上对话仅保留显示,下一条消息将从空上下文重新开始(claude session 已断开)。",
      },
    ]);
  };

  return (
    <div className="flex flex-col h-screen">
      <header
        className="px-6 py-3 flex items-center justify-between text-sm"
        style={{ borderBottom: "1px solid var(--border)" }}
      >
        <div className="flex items-baseline gap-3">
          <h1 className="text-base font-semibold">{skill ? `${skill} · 工作台` : (process.env.NEXT_PUBLIC_TITLE ?? "Transmodal Workstation")}</h1>
          {convId && (
            <span
              className="text-xs px-1.5 py-0.5 rounded font-mono"
              style={{ background: "var(--surface)", color: "var(--ink-soft)", border: "1px solid var(--border)" }}
              title={convId === "default" ? "默认会话" : `本 tab 的会话 ID: ${convId}（完整写在 URL #conv= 后面）`}
            >
              {convId === "default" ? "默认" : convId.slice(0, 8)}
            </span>
          )}
        </div>
        <div className="flex items-center gap-3">
          <button
            onClick={resetSession}
            disabled={pending}
            className="text-xs px-2 py-1 rounded hover:underline disabled:opacity-40"
            style={{ color: "var(--ink-soft)" }}
            title="重置会话:断开 claude session(下一条消息从空上下文重开),但保留当前对话显示。context% 太高时一键清场,不用开新 tab"
          >
            🔄 重置会话
          </button>
          <button
            onClick={newConvTab}
            className="text-xs px-2 py-1 rounded hover:underline"
            style={{ color: "var(--ink-soft)" }}
            title="开一个新 tab,独立的会话和 claude session"
          >
            + 新会话
          </button>
          <button
            onClick={clearAll}
            className="text-xs px-2 py-1 rounded hover:underline"
            style={{ color: "var(--ink-soft)" }}
            title="只清当前会话,不影响其他 tab"
          >
            清空当前
          </button>
        </div>
      </header>

      <div ref={scrollRef} className="flex-1 overflow-y-auto px-6 py-6">
        <div className="max-w-3xl mx-auto flex flex-col gap-5">
          {messages.length === 0 && (
            <div className="text-center mt-20" style={{ color: "var(--ink-soft)" }}>
              <p className="text-sm">和工作台聊点什么吧。</p>
              <p className="text-xs mt-2">
                Enter 发送 · Shift+Enter 换行 · 粘贴 / 拖拽图片可附加
              </p>
            </div>
          )}
          {messages.map((m) => (
            <MessageBubble key={m.id} message={m} pending={pending} />
          ))}
        </div>
      </div>

      <div className="px-6 pb-5 pt-2">
        <div className="max-w-3xl mx-auto">
          <div
            onDragOver={(e) => e.preventDefault()}
            onDrop={onDrop}
            className="rounded-2xl px-3 py-2 flex flex-col gap-1.5 shadow-sm"
            style={{ background: "var(--surface)", border: "1px solid var(--border)" }}
          >
            {attachments.length > 0 && (
              <div className="flex flex-wrap gap-2 px-1 pt-1">
                {attachments.map((a, i) => (
                  <div
                    key={i}
                    className="relative rounded overflow-hidden"
                    style={{ border: "1px solid var(--border)" }}
                  >
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img src={a.dataUrl} alt={a.name} className="w-16 h-16 object-cover" />
                    <button
                      onClick={() => setAttachments((p) => p.filter((_, j) => j !== i))}
                      className="absolute top-0 right-0 px-1 text-xs leading-none rounded-bl"
                      style={{ background: "var(--err)", color: "white" }}
                      type="button"
                    >
                      ×
                    </button>
                  </div>
                ))}
              </div>
            )}

            <div className="flex items-end gap-2">
              <textarea
                ref={textareaRef}
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={onKey}
                onPaste={onPaste}
                placeholder="输入消息…(可粘贴 / 拖拽图片)"
                rows={2}
                className="flex-1 resize-none bg-transparent outline-none px-2 py-2 text-sm font-sans leading-relaxed"
                style={{ minHeight: "48px" }}
                disabled={pending}
              />
              {pending ? (
                <button
                  onClick={stop}
                  className="px-3 py-1.5 rounded text-sm font-medium shrink-0"
                  style={{ background: "var(--err)", color: "white" }}
                  title="中断当前 turn,kill 掉后端 claude 子进程"
                >
                  停止
                </button>
              ) : (
                <button
                  onClick={() => send()}
                  disabled={!input.trim() && attachments.length === 0}
                  className="px-3 py-1.5 rounded text-sm font-medium disabled:opacity-40 shrink-0"
                  style={{ background: "var(--accent)", color: "white" }}
                >
                  发送
                </button>
              )}
            </div>

            <SettingsBar
              settings={settings}
              onChange={setSettings}
              contextPercent={contextPercent}
              onAttachImage={onPickImages}
            />
          </div>

          <input
            ref={fileInputRef}
            type="file"
            accept="image/*"
            multiple
            hidden
            onChange={onFilesChosen}
          />
        </div>
      </div>
    </div>
  );
}

/** "用时 1m 23s" / "用时 7s" — only shown after the turn completes */
function elapsed(message: Message): string | null {
  if (!message.doneAt || !message.ts) return null;
  const sec = Math.round((message.doneAt - message.ts) / 1000);
  if (sec < 60) return `用时 ${sec}s`;
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return s ? `用时 ${m}m ${s}s` : `用时 ${m}m`;
}

function MessageBubble({ message, pending }: { message: Message; pending: boolean }) {
  if (message.role === "system") return <SystemDivider message={message} />;
  if (message.role === "user") return <UserBubble message={message} />;
  return <AssistantBubble message={message} pending={pending} />;
}

/** 居中分隔线 + 说明文字,用于 🔄 重置会话 这类系统事件提示。 */
function SystemDivider({ message }: { message: Message }) {
  return (
    <div
      className="flex items-center gap-3 my-1 text-[11px]"
      style={{ color: "var(--ink-soft)" }}
    >
      <span className="flex-1 h-px" style={{ background: "var(--border)" }} />
      <span className="shrink-0">{message.content}</span>
      <span className="flex-1 h-px" style={{ background: "var(--border)" }} />
    </div>
  );
}

function UserBubble({ message }: { message: Message }) {
  return (
    <div className="flex justify-end">
      <div
        className="max-w-[85%] px-4 py-2.5 rounded-xl text-sm break-words flex flex-col gap-2"
        style={{ background: "var(--accent-soft)", color: "var(--ink)" }}
      >
        {message.images && message.images.length > 0 && (
          <div className="flex flex-wrap gap-2">
            {message.images.map((img, i) => (
              // eslint-disable-next-line @next/next/no-img-element
              <img
                key={i}
                src={img.dataUrl}
                alt={img.name}
                className="max-w-[160px] max-h-[160px] rounded object-cover"
              />
            ))}
          </div>
        )}
        {message.content && <div className="whitespace-pre-wrap">{message.content}</div>}
      </div>
    </div>
  );
}

function AssistantBubble({ message, pending }: { message: Message; pending: boolean }) {
  const allBlocks = message.blocks ?? [];
  // [hide-toolcalls] 默认隐藏工具调用气泡——只显示思考中 pulse + 最终文本。
  // 想看回工具调用过程：在 .env.local 加 NEXT_PUBLIC_HIDE_TOOLCALLS=false 然后重启 npm run dev。
  // NB: 显式 `: Block[]` 注解是为了把 TS 5.5+ 在 `.filter` 上的 inferred type
  // predicate 顶回去——下面 map 里仍保留 ToolCallCard 的 else 分支,这样开关翻
  // 转就能恢复显示;否则 blocks 被自动收窄成 TextBlock[],else 分支会 TS2339。
  const hideToolCalls = process.env.NEXT_PUBLIC_HIDE_TOOLCALLS !== "false";
  const blocks: Block[] = hideToolCalls ? allBlocks.filter((b) => b.type === "text") : allBlocks;
  const hasContent = hideToolCalls
    ? blocks.some((b) => b.type === "text" && b.text.trim().length > 0)
    : blocks.length > 0;
  const timing = elapsed(message);

  return (
    <div className="flex justify-start">
      <div className="w-full max-w-[100%] text-sm">
        {/* Header — sparkle icon + name (matches Claudian). Sparkle pulses
            only on the actively-thinking message: pending + no doneAt. */}
        <div className="flex items-center gap-1.5 mb-1.5 text-xs">
          <SparkleIcon active={pending && !message.doneAt} />
          <span className="font-semibold" style={{ color: "var(--ink)" }}>
            工作台
          </span>
        </div>

        {/* Body */}
        <div className="pl-5 flex flex-col gap-2">
          {!hasContent && pending && (
            <div style={{ color: "var(--ink-soft)" }}>
              <span className="inline-block animate-pulse">思考中…</span>
            </div>
          )}

          {hasContent &&
            blocks.map((b, i) =>
              b.type === "text" ? (
                b.text.trim() ? (
                  <MessageBody key={i} text={b.text} />
                ) : null
              ) : (
                <ToolCallCard key={b.id ?? i} block={b} />
              ),
            )}

          {/* Footer */}
          {timing && (
            <div
              className="text-[11px] italic mt-1"
              style={{ color: "var(--ink-soft)" }}
            >
              {timing}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

function SparkleIcon({ active = false }: { active?: boolean }) {
  // `active` 时:换金色 + 走自定义 `sparkle-twinkle` 动画(慢转 180° + 淡入
  // 淡出 + 轻微放大,3 秒一周期)。keyframe 定义在 app/globals.css。
  // 不用 animate-pulse + animate-spin 叠加是因为 Tailwind 的 animate 类共用
  // 一个 animation 属性,后者会盖掉前者。
  // `active=false` 维持原静态 ✦,旧消息和无 turn 时该样。
  return (
    <svg
      width="14"
      height="14"
      viewBox="0 0 24 24"
      fill="currentColor"
      style={{ color: active ? "#fbbf24" : "var(--accent)" }}
      className={active ? "sparkle-twinkle" : ""}
      aria-hidden
    >
      <path d="M12 2l1.8 6.2L20 10l-6.2 1.8L12 18l-1.8-6.2L4 10l6.2-1.8L12 2z" />
    </svg>
  );
}

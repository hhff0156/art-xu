"use client";
import { useCallback, useEffect, useState } from "react";
import { CONV_EVENT, navigateConv, readConvFromHash } from "@/lib/convNav";

/**
 * Left rail for the transmodal workstation hub.
 *
 * Two zones (mirrors the "projects + chats" layout the user referenced):
 *   ① 工作台  — launcher links to sibling local apps, each on its own port.
 *               Grouped main (skills看板/文案/视频/海报) + 其他工作台. Click =
 *               open that app in a NEW TAB (they're independent servers).
 *               Create / delete persist via /api/workstations.
 *   ② 会话    — this hub's conversations (from /api/sessions). Click = switch
 *               to that conv in the CURRENT tab. New / delete supported.
 *
 * "新建" can branch two ways (requirement #4): a new 工作台 entry, OR a new
 * session — either on this hub (same tab) or on another chat-type workstation
 * (new tab, deep-linked with a fresh #conv=).
 */

const COLLAPSE_KEY = "transmodal.sidebar.collapsed.v1";

interface Workstation {
  id: string;
  label: string;
  emoji: string;
  url: string;
  group: "main" | "other";
  kind: "chat" | "app";
}
interface SessionMeta {
  id: string;
  title: string;
  updated: string;
  messageCount: number;
}

/** "05-29 18:35" from an ISO timestamp; "" if unparseable. */
function shortTime(iso: string): string {
  if (!iso) return "";
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return "";
  const p = (n: number) => String(n).padStart(2, "0");
  return `${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`;
}

/** Route a workstation open through the hub's on-demand launcher (/go) so a
 *  not-yet-running app gets started before we land on it (no more
 *  ERR_CONNECTION_REFUSED on a stopped port). */
function goHref(label: string, url: string): string {
  return `/go?u=${encodeURIComponent(url)}&label=${encodeURIComponent(label)}`;
}

export function Sidebar() {
  const [workstations, setWorkstations] = useState<Workstation[]>([]);
  const [sessions, setSessions] = useState<SessionMeta[]>([]);
  const [collapsed, setCollapsed] = useState(false);
  const [currentConv, setCurrentConv] = useState<string | null>(null);
  // null = no menu open; "root" = pick branch; "new-ws" = the form; "new-session" = pick target.
  const [menu, setMenu] = useState<null | "root" | "new-ws" | "new-session">(null);
  const [busy, setBusy] = useState(false);

  // 新建工作台 form fields
  const [fEmoji, setFEmoji] = useState("🧩");
  const [fLabel, setFLabel] = useState("");
  const [fUrl, setFUrl] = useState("");
  const [fChat, setFChat] = useState(false);

  const loadWorkstations = useCallback(async () => {
    try {
      const r = await fetch("/api/workstations");
      const d = await r.json();
      if (Array.isArray(d.workstations)) setWorkstations(d.workstations);
    } catch {
      /* rail still renders empty; not fatal */
    }
  }, []);
  const loadSessions = useCallback(async () => {
    try {
      const r = await fetch("/api/sessions");
      const d = await r.json();
      if (Array.isArray(d.sessions)) setSessions(d.sessions);
    } catch {
      /* ignore */
    }
  }, []);

  useEffect(() => {
    try {
      setCollapsed(localStorage.getItem(COLLAPSE_KEY) === "1");
    } catch {}
    setCurrentConv(readConvFromHash());
    loadWorkstations();
    loadSessions();
    // Keep the active-session highlight in sync across all switch paths:
    // smooth in-app switches (CONV_EVENT), browser back/forward (popstate),
    // manual hash edits (hashchange). Refresh the conv list on focus so a conv
    // created/renamed in another tab shows up.
    const onConv = (e: Event) => setCurrentConv((e as CustomEvent<string>).detail ?? readConvFromHash());
    const onHash = () => setCurrentConv(readConvFromHash());
    const onFocus = () => loadSessions();
    window.addEventListener(CONV_EVENT, onConv);
    window.addEventListener("popstate", onHash);
    window.addEventListener("hashchange", onHash);
    window.addEventListener("focus", onFocus);
    return () => {
      window.removeEventListener(CONV_EVENT, onConv);
      window.removeEventListener("popstate", onHash);
      window.removeEventListener("hashchange", onHash);
      window.removeEventListener("focus", onFocus);
    };
  }, [loadWorkstations, loadSessions]);

  const toggleCollapsed = () =>
    setCollapsed((c) => {
      const n = !c;
      try {
        localStorage.setItem(COLLAPSE_KEY, n ? "1" : "0");
      } catch {}
      return n;
    });

  const main = workstations.filter((w) => w.group === "main");
  const other = workstations.filter((w) => w.group === "other");
  const chatTargets = workstations.filter((w) => w.kind === "chat");

  const createWs = async () => {
    if (!fLabel.trim() || !fUrl.trim() || busy) return;
    setBusy(true);
    try {
      const r = await fetch("/api/workstations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          label: fLabel,
          url: fUrl,
          emoji: fEmoji,
          kind: fChat ? "chat" : "app",
          group: "other",
        }),
      });
      const d = await r.json();
      if (!r.ok) {
        alert(d.error ?? "新建失败");
        return;
      }
      setFLabel("");
      setFUrl("");
      setFEmoji("🧩");
      setFChat(false);
      setMenu(null);
      await loadWorkstations();
    } finally {
      setBusy(false);
    }
  };

  const deleteWs = async (w: Workstation) => {
    if (!confirm(`从侧边栏移除「${w.label}」？\n(只删这个入口，不影响该工作台本身)`)) return;
    await fetch(`/api/workstations?id=${encodeURIComponent(w.id)}`, { method: "DELETE" });
    await loadWorkstations();
  };

  // 本工作台新会话 → 同标签页导航到一个全新的 conv（ChatView 的 hashchange
  // 监听会重载，空上下文开聊）。
  const newHubSession = () => {
    setMenu(null);
    navigateConv(crypto.randomUUID()); // smooth on "/", full nav from a skill page
  };
  // 在其他「聊天型」工作台开新会话 → 新标签打开它的 URL + 全新 #conv=。
  const newRemoteSession = (w: Workstation) => {
    setMenu(null);
    const base = w.url.replace(/\/+$/, "");
    // Through /go so the target chat workstation is launched on demand if down.
    window.open(goHref(w.label, `${base}/#conv=${crypto.randomUUID()}`), "_blank", "noopener");
  };

  const deleteSession = async (s: SessionMeta) => {
    // Soft delete: server moves the .md into .trash/, and we deliberately keep
    // the browser localStorage copy — so "删除" just removes it from the list
    // and is fully recoverable by reopening the conv URL.
    if (!confirm(`把会话「${s.title}」移到回收站？\n（.md 移入 .trash/，对话内容仍保留在本浏览器，重新打开此会话即可恢复）`)) return;
    await fetch(`/api/sessions?id=${encodeURIComponent(s.id)}`, { method: "DELETE" });
    await loadSessions();
    if (s.id === currentConv) navigateConv(crypto.randomUUID()); // leave the removed conv for a fresh one
  };

  // ----- collapsed: a slim icon rail (emojis still click through) -----
  if (collapsed) {
    return (
      <aside
        className="shrink-0 flex flex-col items-center gap-1 py-3 h-screen"
        style={{ width: 52, borderRight: "1px solid var(--border)", background: "var(--surface)" }}
      >
        <button
          onClick={toggleCollapsed}
          title="展开侧边栏"
          className="w-9 h-9 rounded-lg flex items-center justify-center text-base mb-1"
          style={{ color: "var(--ink-soft)" }}
        >
          »
        </button>
        {workstations.map((w) => (
          <a
            key={w.id}
            href={goHref(w.label, w.url)}
            target="_blank"
            rel="noopener noreferrer"
            title={`${w.label} · ${w.url}`}
            className="w-9 h-9 rounded-lg flex items-center justify-center text-lg hover:scale-110 transition-transform"
            style={{ textDecoration: "none" }}
          >
            {w.emoji}
          </a>
        ))}
        <button
          onClick={() => {
            toggleCollapsed();
            setMenu("root");
          }}
          title="新建"
          className="w-9 h-9 rounded-lg flex items-center justify-center text-lg mt-1"
          style={{ color: "var(--accent)" }}
        >
          ＋
        </button>
      </aside>
    );
  }

  // ----- expanded -----
  return (
    <aside
      className="shrink-0 flex flex-col h-screen"
      style={{ width: 248, borderRight: "1px solid var(--border)", background: "var(--surface)" }}
    >
      {/* Brand + collapse */}
      <div
        className="px-3 py-3 flex items-center justify-between shrink-0"
        style={{ borderBottom: "1px solid var(--border)" }}
      >
        <a href="/" className="text-sm font-semibold truncate" style={{ color: "var(--ink)", textDecoration: "none" }} title="回到超模态工作台">
          🜂 超模态工作台
        </a>
        <button
          onClick={toggleCollapsed}
          title="收起侧边栏"
          className="text-sm px-1.5 py-0.5 rounded shrink-0"
          style={{ color: "var(--ink-soft)" }}
        >
          «
        </button>
      </div>

      {/* + 新建 (branches to 工作台 / 会话) */}
      <div className="px-3 pt-3 pb-1 shrink-0">
        <button
          onClick={() => setMenu(menu ? null : "root")}
          className="w-full text-sm font-medium py-2 rounded-lg"
          style={{ background: "var(--accent)", color: "white" }}
        >
          ＋ 新建
        </button>

        {menu === "root" && (
          <div className="mt-2 flex flex-col gap-1">
            <MenuItem emoji="🧩" label="新建工作台" hint="加一个端口入口" onClick={() => setMenu("new-ws")} />
            <MenuItem emoji="💬" label="新建会话" hint="本工作台 / 其他聊天台" onClick={() => setMenu("new-session")} />
          </div>
        )}

        {menu === "new-ws" && (
          <div
            className="mt-2 p-2.5 rounded-lg flex flex-col gap-2"
            style={{ background: "var(--bg)", border: "1px solid var(--border)" }}
          >
            <div className="flex gap-2">
              <input
                value={fEmoji}
                onChange={(e) => setFEmoji(e.target.value)}
                className="w-10 text-center text-lg rounded px-1 py-1 outline-none"
                style={{ background: "var(--surface)", border: "1px solid var(--border)" }}
                maxLength={4}
                aria-label="图标"
              />
              <input
                value={fLabel}
                onChange={(e) => setFLabel(e.target.value)}
                placeholder="名称（如 翻译工作台）"
                className="flex-1 text-sm rounded px-2 py-1 outline-none"
                style={{ background: "var(--surface)", border: "1px solid var(--border)", color: "var(--ink)" }}
              />
            </div>
            <input
              value={fUrl}
              onChange={(e) => setFUrl(e.target.value)}
              placeholder="端口或 URL（如 3050 或 http://localhost:3050）"
              className="text-sm rounded px-2 py-1 outline-none"
              style={{ background: "var(--surface)", border: "1px solid var(--border)", color: "var(--ink)" }}
              onKeyDown={(e) => {
                if (e.key === "Enter") createWs();
              }}
            />
            <label className="flex items-center gap-2 text-xs" style={{ color: "var(--ink-soft)" }}>
              <input type="checkbox" checked={fChat} onChange={(e) => setFChat(e.target.checked)} />
              聊天型工作台（支持多会话深链）
            </label>
            <div className="flex gap-2 justify-end">
              <button onClick={() => setMenu(null)} className="text-xs px-2 py-1 rounded" style={{ color: "var(--ink-soft)" }}>
                取消
              </button>
              <button
                onClick={createWs}
                disabled={busy || !fLabel.trim() || !fUrl.trim()}
                className="text-xs px-3 py-1 rounded font-medium disabled:opacity-40"
                style={{ background: "var(--accent)", color: "white" }}
              >
                创建
              </button>
            </div>
          </div>
        )}

        {menu === "new-session" && (
          <div className="mt-2 flex flex-col gap-1">
            <MenuItem emoji="🜂" label="本工作台" hint="超模态 · 新会话" onClick={newHubSession} />
            {chatTargets.length > 0 && (
              <div className="text-[10px] mt-1 px-1" style={{ color: "var(--ink-soft)" }}>
                其他聊天型工作台
              </div>
            )}
            {chatTargets.map((w) => (
              <MenuItem key={w.id} emoji={w.emoji} label={w.label} hint="新标签 · 新会话" onClick={() => newRemoteSession(w)} />
            ))}
            <button onClick={() => setMenu(null)} className="text-xs px-2 py-1 rounded self-end mt-1" style={{ color: "var(--ink-soft)" }}>
              取消
            </button>
          </div>
        )}
      </div>

      {/* Scrollable: workstations + sessions */}
      <div className="flex-1 overflow-y-auto px-2 pb-4">
        {/* 工作台 (main) */}
        <SectionLabel>工作台</SectionLabel>
        {main.map((w) => (
          <WsRow key={w.id} ws={w} onDelete={() => deleteWs(w)} />
        ))}

        {/* 其他工作台 (other) */}
        <SectionLabel>其他工作台</SectionLabel>
        {other.length === 0 && <Empty>（暂无，点上方"新建"添加）</Empty>}
        {other.map((w) => (
          <WsRow key={w.id} ws={w} onDelete={() => deleteWs(w)} />
        ))}

        {/* 会话 */}
        <div className="flex items-center justify-between mt-4 mb-1 px-2">
          <span className="text-[11px] font-semibold uppercase tracking-wide" style={{ color: "var(--ink-soft)" }}>
            会话
          </span>
          <button onClick={newHubSession} title="本工作台开新会话" className="text-xs" style={{ color: "var(--accent)" }}>
            ＋ 新会话
          </button>
        </div>
        {sessions.length === 0 && <Empty>还没有会话</Empty>}
        {sessions.map((s) => (
          <SessionRow
            key={s.id}
            session={s}
            active={s.id === currentConv}
            onDelete={() => deleteSession(s)}
          />
        ))}
      </div>
    </aside>
  );
}

function MenuItem({ emoji, label, hint, onClick }: { emoji: string; label: string; hint: string; onClick: () => void }) {
  return (
    <button
      onClick={onClick}
      className="w-full flex items-center gap-2 px-2 py-1.5 rounded-lg text-left hover:opacity-80"
      style={{ background: "var(--bg)", border: "1px solid var(--border)" }}
    >
      <span className="text-base">{emoji}</span>
      <span className="flex flex-col leading-tight">
        <span className="text-sm" style={{ color: "var(--ink)" }}>
          {label}
        </span>
        <span className="text-[10px]" style={{ color: "var(--ink-soft)" }}>
          {hint}
        </span>
      </span>
    </button>
  );
}

function SectionLabel({ children }: { children: React.ReactNode }) {
  return (
    <div className="text-[11px] font-semibold uppercase tracking-wide mt-3 mb-1 px-2" style={{ color: "var(--ink-soft)" }}>
      {children}
    </div>
  );
}

function Empty({ children }: { children: React.ReactNode }) {
  return (
    <div className="text-[11px] px-2 py-1 italic" style={{ color: "var(--ink-soft)" }}>
      {children}
    </div>
  );
}

/** A workstation launcher row. Whole row opens the app in a new tab; the × on
 *  hover removes the entry (stops propagation so it doesn't also navigate). */
function WsRow({ ws, onDelete }: { ws: Workstation; onDelete: () => void }) {
  return (
    <a
      href={goHref(ws.label, ws.url)}
      target="_blank"
      rel="noopener noreferrer"
      title={`${ws.label} · ${ws.url}（新标签打开，自动按需启动）`}
      className="group flex items-center gap-2 px-2 py-1.5 rounded-lg hover:bg-[var(--accent-soft)]"
      style={{ textDecoration: "none", color: "var(--ink)" }}
    >
      <span className="text-base shrink-0">{ws.emoji}</span>
      <span className="text-sm flex-1 truncate">{ws.label}</span>
      <button
        onClick={(e) => {
          e.preventDefault();
          e.stopPropagation();
          onDelete();
        }}
        className="opacity-0 group-hover:opacity-100 text-xs px-1 shrink-0"
        style={{ color: "var(--err)" }}
        title="移除此入口"
        type="button"
      >
        ×
      </button>
    </a>
  );
}

/** A conversation row. Whole row switches to that conv in the current tab. */
function SessionRow({
  session,
  active,
  onDelete,
}: {
  session: SessionMeta;
  active: boolean;
  onDelete: () => void;
}) {
  return (
    <a
      href={`/#conv=${session.id}`}
      onClick={(e) => {
        // Let cmd/ctrl/shift/middle-click open a new tab as usual; plain click
        // switches in place (no reload) via navigateConv.
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
        e.preventDefault();
        navigateConv(session.id);
      }}
      title={`${session.title}\n${session.messageCount} 条 · ${shortTime(session.updated)}`}
      className="group flex items-center gap-2 px-2 py-1.5 rounded-lg hover:bg-[var(--accent-soft)]"
      style={{
        textDecoration: "none",
        color: "var(--ink)",
        background: active ? "var(--accent-soft)" : undefined,
      }}
    >
      <span className="text-xs shrink-0" style={{ color: active ? "var(--accent)" : "var(--ink-soft)" }}>
        💬
      </span>
      <span className="flex-1 min-w-0 flex flex-col leading-tight">
        <span className="text-sm truncate">{session.title || "(无标题)"}</span>
        <span className="text-[10px]" style={{ color: "var(--ink-soft)" }}>
          {session.messageCount} 条 · {shortTime(session.updated)}
        </span>
      </span>
      <button
        onClick={(e) => {
          e.preventDefault();
          e.stopPropagation();
          onDelete();
        }}
        className="opacity-0 group-hover:opacity-100 text-xs px-1 shrink-0"
        style={{ color: "var(--err)" }}
        title="删除此会话"
        type="button"
      >
        ×
      </button>
    </a>
  );
}

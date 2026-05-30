"use client";

interface HealthState {
  loading: boolean;
  ok: boolean;
  tools?: string[];
  error?: string;
  studioUser?: string | null;
  vaultRoot?: string | null;
}

export function TopBar({
  title,
  health,
  onNewConv,
  onClearCurrent,
}: {
  title: string;
  health: HealthState;
  onNewConv?: () => void;
  onClearCurrent?: () => void;
}) {
  return (
    <header
      className="sticky top-0 z-30 w-full border-b backdrop-blur"
      style={{ borderColor: "var(--border)", background: "rgba(250,248,244,0.85)" }}
    >
      <div className="max-w-[1500px] mx-auto px-6 py-3 flex items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <span
            className="sparkle-twinkle text-lg"
            style={{ color: "var(--accent)", display: "inline-block" }}
            aria-hidden
          >
            ✦
          </span>
          <h1 className="text-base font-medium tracking-tight">{title}</h1>
          <span
            className="text-[11px] font-mono px-1.5 py-0.5 rounded"
            style={{ background: "var(--accent-soft)", color: "var(--ink-soft)" }}
          >
            v0.1
          </span>
        </div>
        <div className="flex items-center gap-3 text-xs" style={{ color: "var(--ink-soft)" }}>
          {/* 会话控制(和超模台 ChatView 一致):新会话 = 新 tab 干净表单;清空当前 = 重置本 tab 表单 */}
          {onNewConv && (
            <button
              onClick={onNewConv}
              className="text-xs px-2 py-1 rounded hover:underline"
              style={{ color: "var(--ink-soft)" }}
              title="开新 tab,独立的表单上下文(本 tab 不动)"
              type="button"
            >
              + 新会话
            </button>
          )}
          {onClearCurrent && (
            <button
              onClick={onClearCurrent}
              className="text-xs px-2 py-1 rounded hover:underline"
              style={{ color: "var(--ink-soft)" }}
              title="重置本 tab 的表单和本次会话的临时任务(画廊不受影响)"
              type="button"
            >
              🗑 清空当前
            </button>
          )}
          {health.loading ? (
            <span className="flex items-center gap-1.5">
              <span className="pulse-dot" />
              检测 MCP…
            </span>
          ) : health.ok ? (
            <span className="flex items-center gap-1.5">
              <span
                className="inline-block w-2 h-2 rounded-full"
                style={{ background: "var(--ok)" }}
              />
              vault-media · {health.tools?.length ?? 0} 工具
              {health.studioUser ? ` · @${health.studioUser}` : " · 未配置用户"}
            </span>
          ) : (
            <span className="flex items-center gap-1.5" style={{ color: "var(--err)" }} title={health.error}>
              <span
                className="inline-block w-2 h-2 rounded-full"
                style={{ background: "var(--err)" }}
              />
              MCP 不通 — {health.error?.slice(0, 60) ?? "未知错误"}
            </span>
          )}
        </div>
      </div>
    </header>
  );
}

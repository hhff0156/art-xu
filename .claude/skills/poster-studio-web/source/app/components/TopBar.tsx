"use client";

interface HealthState {
  loading: boolean;
  ok: boolean;
  tools?: string[];
  error?: string;
  studioUser?: string | null;
  vaultRoot?: string | null;
}

export function TopBar({ title, health }: { title: string; health: HealthState }) {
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

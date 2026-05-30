"use client";

export type Model = "opus" | "sonnet" | "haiku";
export type Effort = "low" | "medium" | "high" | "xhigh" | "max";

export interface ChatSettings {
  model: Model;
  effort: Effort;
  yolo: boolean;
}

export const DEFAULT_SETTINGS: ChatSettings = {
  model: "opus",
  effort: "high",
  // default true: skill targets trusted local single-user; users can toggle off in SettingsBar
  yolo: true,
};

export function SettingsBar({
  settings,
  onChange,
  contextPercent,
  onAttachImage,
}: {
  settings: ChatSettings;
  onChange: (next: ChatSettings) => void;
  contextPercent: number | null;
  onAttachImage: () => void;
}) {
  const set = <K extends keyof ChatSettings>(key: K, value: ChatSettings[K]) => {
    onChange({ ...settings, [key]: value });
  };

  return (
    <div className="flex items-center gap-3 text-xs px-1 py-1.5 flex-wrap">
      {/* Model */}
      <label className="flex items-center gap-1">
        <select
          value={settings.model}
          onChange={(e) => set("model", e.target.value as Model)}
          className="bg-transparent font-semibold cursor-pointer hover:underline outline-none"
          style={{ color: "var(--accent)" }}
          title="模型"
        >
          <option value="opus">Opus</option>
          <option value="sonnet">Sonnet</option>
          <option value="haiku">Haiku</option>
        </select>
      </label>

      {/* Effort */}
      <label className="flex items-center gap-1" style={{ color: "var(--ink-soft)" }}>
        Effort:
        <select
          value={settings.effort}
          onChange={(e) => set("effort", e.target.value as Effort)}
          className="bg-transparent font-semibold cursor-pointer hover:underline outline-none"
          style={{ color: "var(--accent)" }}
          title="思考强度"
        >
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
          <option value="xhigh">XHigh</option>
          <option value="max">Max</option>
        </select>
      </label>

      {/* Context % */}
      {contextPercent !== null && (
        <span
          className="flex items-center gap-1"
          style={{ color: "var(--ink-soft)" }}
          title="上一轮上下文窗口占用"
        >
          <ContextRing percent={contextPercent} />
          {contextPercent.toFixed(0)}%
        </span>
      )}

      {/* Spacer */}
      <span className="flex-1" />

      {/* Attach image */}
      <button
        onClick={onAttachImage}
        className="p-1 rounded hover:bg-black/5 dark:hover:bg-white/5"
        title="附加图片"
        type="button"
      >
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"
          strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
          <path d="M21.44 11.05l-9.19 9.19a6 6 0 01-8.49-8.49l9.19-9.19a4 4 0 015.66 5.66l-9.2 9.19a2 2 0 01-2.83-2.83l8.49-8.48" />
        </svg>
      </button>

      {/* YOLO */}
      <label className="flex items-center gap-1.5 cursor-pointer" title="YOLO = 自动同意所有工具调用">
        <span style={{ color: settings.yolo ? "var(--accent)" : "var(--ink-soft)" }}>
          YOLO
        </span>
        <button
          type="button"
          onClick={() => set("yolo", !settings.yolo)}
          className="relative w-9 h-5 rounded-full transition-colors"
          style={{
            background: settings.yolo ? "var(--accent)" : "var(--border)",
          }}
        >
          <span
            className="absolute top-0.5 left-0.5 w-4 h-4 rounded-full bg-white transition-transform"
            style={{
              transform: settings.yolo ? "translateX(16px)" : "translateX(0)",
            }}
          />
        </button>
      </label>
    </div>
  );
}

function ContextRing({ percent }: { percent: number }) {
  // Simple SVG ring; matches the small circle indicator in Claudian
  const r = 6;
  const c = 2 * Math.PI * r;
  const dash = (percent / 100) * c;
  return (
    <svg width="14" height="14" viewBox="0 0 16 16">
      <circle cx="8" cy="8" r={r} fill="none" stroke="var(--border)" strokeWidth="2" />
      <circle
        cx="8"
        cy="8"
        r={r}
        fill="none"
        stroke="var(--accent)"
        strokeWidth="2"
        strokeDasharray={`${dash} ${c}`}
        strokeLinecap="round"
        transform="rotate(-90 8 8)"
      />
    </svg>
  );
}

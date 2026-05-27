"use client";
import { useState } from "react";

export type ToolStatus = "running" | "done" | "error";

export interface ToolBlock {
  type: "tool_use";
  id: string;
  name: string;
  input: Record<string, unknown>;
  result?: string;
  isError?: boolean;
  status: ToolStatus;
}

/**
 * Single-line summary derived from input — picks the most useful field per tool.
 * Matches the at-a-glance pill style of Claudian.
 */
function summarize(name: string, input: Record<string, unknown>): string {
  const i = input as Record<string, string | undefined>;
  // Common Claude Code tools
  if (name === "Bash") return String(i.command ?? "");
  if (name === "Read" || name === "Write" || name === "Edit" || name === "NotebookEdit") {
    return String(i.file_path ?? i.notebook_path ?? "");
  }
  if (name === "Glob") return String(i.pattern ?? "");
  if (name === "Grep") return `${i.pattern ?? ""}${i.path ? ` · ${i.path}` : ""}`;
  if (name === "WebFetch") return String(i.url ?? "");
  if (name === "WebSearch") return String(i.query ?? "");
  if (name === "Skill") return String(i.skill ?? "");
  if (name === "Agent") return String(i.description ?? i.subagent_type ?? "");
  // Generic fallback
  const first = Object.entries(input)[0];
  if (first) {
    const [k, v] = first;
    const vs = typeof v === "string" ? v : JSON.stringify(v);
    return `${k}: ${vs}`;
  }
  return "";
}

export function ToolCallCard({ block }: { block: ToolBlock }) {
  const [open, setOpen] = useState(false);
  const summary = summarize(block.name, block.input);
  const showSummary = summary.length > 90 ? summary.slice(0, 88) + "…" : summary;

  const dotColor =
    block.status === "running"
      ? "var(--accent)"
      : block.status === "error"
        ? "var(--err)"
        : "var(--ok)";

  return (
    <div
      className="rounded-lg text-xs my-1"
      style={{
        background: "var(--bg)",
        border: "1px solid var(--border)",
      }}
    >
      <button
        type="button"
        onClick={() => setOpen((x) => !x)}
        className="w-full flex items-center gap-2 px-2.5 py-1.5 hover:opacity-80 text-left"
      >
        {/* Status dot — pulses while running */}
        <span className="relative flex shrink-0">
          <span
            className="w-2 h-2 rounded-full"
            style={{ background: dotColor }}
          />
          {block.status === "running" && (
            <span
              className="absolute inset-0 w-2 h-2 rounded-full animate-ping"
              style={{ background: dotColor, opacity: 0.6 }}
            />
          )}
        </span>
        {/* Tool name */}
        <span className="font-mono font-semibold shrink-0" style={{ color: "var(--ink)" }}>
          {block.name}
        </span>
        {/* One-line summary */}
        <span
          className="font-mono truncate flex-1"
          style={{ color: "var(--ink-soft)" }}
          title={summary}
        >
          {showSummary}
        </span>
        {/* Expand chevron */}
        <span style={{ color: "var(--ink-soft)" }} className="shrink-0 text-[10px]">
          {open ? "▾" : "▸"}
        </span>
      </button>

      {open && (
        <div
          className="px-3 py-2 flex flex-col gap-2 text-[11px] font-mono"
          style={{ borderTop: "1px solid var(--border)" }}
        >
          <div>
            <div className="opacity-60 mb-0.5">input</div>
            <pre
              className="whitespace-pre-wrap break-all rounded p-2"
              style={{ background: "var(--surface)" }}
            >
              {JSON.stringify(block.input, null, 2)}
            </pre>
          </div>
          {block.result !== undefined && (
            <div>
              <div className="opacity-60 mb-0.5">
                {block.isError ? "error" : "output"}
              </div>
              <pre
                className="whitespace-pre-wrap break-all rounded p-2 max-h-64 overflow-y-auto"
                style={{
                  background: "var(--surface)",
                  color: block.isError ? "var(--err)" : "var(--ink)",
                }}
              >
                {block.result}
              </pre>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

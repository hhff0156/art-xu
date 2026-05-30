"use client";

import { useEffect, useState } from "react";

export interface PreviewResult {
  prompt: string;
  blocks: {
    summary: string;
    subject: string;
    action: string;
    secondary: string;
    setting: string;
    lighting: string;
    framing: string;
  };
  tuple: {
    palette: string;
    lighting: string;
    visualAnchor: string;
    typography: string;
  };
  aspect: {
    size: string;
    description: string;
    titlePlacement: string;
    useCase: string;
    tag: string;
  };
  estimatedTokens: number;
}

interface PreviewProps {
  brief: unknown;
  // Debounce in ms; live preview can be expensive when typing
  debounceMs?: number;
}

export function PromptPreview({ brief, debounceMs = 400 }: PreviewProps) {
  const [result, setResult] = useState<PreviewResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    if (!brief) return;
    // eslint-disable-next-line react-hooks/set-state-in-effect -- loading/error reset before debounced fetch
    setLoading(true);
    setError(null);
    const handle = setTimeout(async () => {
      try {
        const res = await fetch("/api/preview", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(brief),
        });
        const j = await res.json();
        if (!res.ok) {
          setError(j.error ?? `HTTP ${res.status}`);
        } else {
          setResult(j);
        }
      } catch (e) {
        setError((e as Error).message);
      } finally {
        setLoading(false);
      }
    }, debounceMs);
    return () => clearTimeout(handle);
  }, [brief, debounceMs]);

  async function copyPrompt() {
    if (!result) return;
    try {
      await navigator.clipboard.writeText(result.prompt);
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch {
      /* ignore */
    }
  }

  if (loading && !result) {
    return (
      <div className="card-sunken p-4 text-xs" style={{ color: "var(--ink-soft)" }}>
        <span className="pulse-dot inline-block mr-2 align-middle" />
        正在拼 prompt…
      </div>
    );
  }
  if (error) {
    return (
      <div className="card-sunken p-4 text-xs" style={{ color: "var(--err)" }}>
        预览失败:{error}
      </div>
    );
  }
  if (!result) {
    return (
      <div className="card-sunken p-4 text-xs" style={{ color: "var(--ink-mute)" }}>
        填好表单 → 预览自动出现
      </div>
    );
  }

  const blockEntries: Array<[string, string, keyof PreviewResult["blocks"]]> = [
    ["1 · summary", "图像总览", "summary"],
    ["2 · subject", "主体细节", "subject"],
    ["3 · action", "姿态 / 动作", "action"],
    ["4 · secondary", "次要 / 物体崇拜", "secondary"],
    ["5 · setting", "场景背景", "setting"],
    ["6 · lighting", "光照 / palette", "lighting"],
    ["7 · framing", "构图 / 字体", "framing"],
  ];

  return (
    <div className="flex flex-col gap-3">
      <div className="card-sunken p-4 flex flex-col gap-2">
        <div className="flex items-center justify-between">
          <div className="text-xs font-medium" style={{ color: "var(--ink-soft)" }}>
            完整 prompt(送给 GPT-image-2)
          </div>
          <div className="flex items-center gap-2">
            <span className="text-[11px] font-mono" style={{ color: "var(--ink-mute)" }}>
              ~{result.estimatedTokens} token · {result.aspect.size}
            </span>
            <button onClick={copyPrompt} className="btn btn-ghost text-[11px]">
              {copied ? "✓ 已复制" : "复制"}
            </button>
          </div>
        </div>
        <div className="prompt-block max-h-[140px] overflow-y-auto">{result.prompt}</div>
      </div>

      <details>
        <summary
          className="cursor-pointer text-xs font-medium py-1"
          style={{ color: "var(--ink-soft)" }}
        >
          7 段式分解 + 4 元组解析
        </summary>
        <div className="grid grid-cols-1 gap-2 mt-2">
          {blockEntries.map(([num, zh, key]) => (
            <div key={key} className="card-sunken p-3 rounded-lg">
              <div className="prompt-block-label">
                {num} <span style={{ color: "var(--ink-mute)" }}>· {zh}</span>
              </div>
              <div className="text-xs" style={{ color: "var(--ink)" }}>
                {result.blocks[key]}
              </div>
            </div>
          ))}
          <div className="card-sunken p-3 rounded-lg">
            <div className="prompt-block-label">类型 × 导演 4 元组</div>
            <div className="grid grid-cols-1 gap-1 text-xs">
              <div><b>palette:</b> {result.tuple.palette}</div>
              <div><b>lighting:</b> {result.tuple.lighting}</div>
              <div><b>visual anchor:</b> {result.tuple.visualAnchor}</div>
              <div><b>typography:</b> {result.tuple.typography}</div>
            </div>
          </div>
          <div className="card-sunken p-3 rounded-lg">
            <div className="prompt-block-label">比例规格</div>
            <div className="grid grid-cols-1 gap-1 text-xs">
              <div><b>size 参数:</b> {result.aspect.size}</div>
              <div><b>用途:</b> {result.aspect.useCase}</div>
              <div><b>标题位置:</b> {result.aspect.titlePlacement}</div>
            </div>
          </div>
        </div>
      </details>
    </div>
  );
}

"use client";
import { useEffect, useRef, useState } from "react";

/**
 * Launch-and-redirect interstitial. Opened (in a new tab) when the user clicks
 * a workstation in the sidebar: /go?u=<target-url>&label=<name>.
 *
 *   - external URL → redirect immediately.
 *   - localhost URL already up → redirect immediately.
 *   - localhost URL down but launchable → ask the hub to spawn it, poll until
 *     the port is up, then redirect.
 *   - down + not launchable → show a hint.
 */
export default function GoPage() {
  const [status, setStatus] = useState("正在打开…");
  const [label, setLabel] = useState("工作台");
  const [target, setTarget] = useState("");
  const [failed, setFailed] = useState<string | null>(null);
  const ranRef = useRef(false);

  useEffect(() => {
    if (ranRef.current) return; // StrictMode double-invoke guard
    ranRef.current = true;

    const params = new URLSearchParams(window.location.search);
    const url = params.get("u") || "";
    setLabel(params.get("label") || "工作台");
    setTarget(url);
    if (!url) {
      setFailed("缺少目标 URL。");
      return;
    }

    let host = "";
    let port = 0;
    try {
      const parsed = new URL(url);
      host = parsed.hostname;
      port = Number(parsed.port) || (parsed.protocol === "https:" ? 443 : 80);
    } catch {
      setFailed("目标 URL 无效。");
      return;
    }

    const go = () => window.location.replace(url);
    const isLocal = host === "localhost" || host === "127.0.0.1";
    if (!isLocal) {
      go(); // external site — nothing to launch
      return;
    }

    let tries = 0;
    const MAX_TRIES = 40; // ~40 × 1.2s ≈ 48s
    const poll = async () => {
      try {
        const r = await fetch(`/api/launch?port=${port}&check=1`);
        const d = await r.json();
        if (d.ready) {
          setStatus("已就绪，正在跳转…");
          go();
          return;
        }
        if (!d.launchable) {
          setFailed(`端口 ${port} 未运行，且无法自动启动。请手动启动该工作台后重试。`);
          return;
        }
      } catch {
        /* transient — keep polling */
      }
      if (++tries > MAX_TRIES) {
        setFailed(`启动超时：端口 ${port} 仍未就绪。可在终端手动启动查看日志。`);
        return;
      }
      setStatus(`启动中…（${tries}）`);
      setTimeout(poll, 1200);
    };

    (async () => {
      try {
        const r = await fetch(`/api/launch?port=${port}`); // triggers spawn if down
        const d = await r.json();
        if (d.ready) {
          go();
          return;
        }
        if (!d.launchable) {
          setFailed(`端口 ${port} 未运行，且无法自动启动。`);
          return;
        }
        setStatus("首次启动中，约 5–10 秒…");
        setTimeout(poll, 1500);
      } catch (e) {
        setFailed("启动请求失败：" + (e as Error).message);
      }
    })();
  }, []);

  return (
    <div className="h-screen flex flex-col items-center justify-center gap-4 px-6 text-center">
      {!failed ? (
        <>
          <div
            className="w-8 h-8 rounded-full animate-spin"
            style={{ border: "3px solid var(--border)", borderTopColor: "var(--accent)" }}
          />
          <div className="text-sm font-medium" style={{ color: "var(--ink)" }}>
            正在打开「{label}」
          </div>
          <div className="text-xs" style={{ color: "var(--ink-soft)" }}>
            {status}
          </div>
        </>
      ) : (
        <>
          <div className="text-2xl">😵</div>
          <div className="text-sm font-medium" style={{ color: "var(--ink)" }}>
            打开「{label}」失败
          </div>
          <div className="text-xs max-w-sm" style={{ color: "var(--ink-soft)" }}>
            {failed}
          </div>
          <div className="flex gap-3 mt-1">
            {target && (
              <a
                href={target}
                className="text-xs px-3 py-1.5 rounded"
                style={{ background: "var(--accent)", color: "white", textDecoration: "none" }}
              >
                仍要直接打开
              </a>
            )}
            <a
              href="/"
              className="text-xs px-3 py-1.5 rounded"
              style={{ border: "1px solid var(--border)", color: "var(--ink-soft)", textDecoration: "none" }}
            >
              返回 hub
            </a>
          </div>
        </>
      )}
    </div>
  );
}

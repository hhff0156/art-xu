"use client";

import { useState, useRef, useCallback, useEffect } from "react";
import type { CharacterCard } from "./CharacterPanel";

export type GenTool =
  | "text_to_video"
  | "image_to_video"
  | "veo_text_to_video"
  | "generate_image";

export interface SubmitPayload {
  tool: GenTool;
  prompt: string;
  params: Record<string, unknown>;
  image_base64?: string;
  poster?: string;
  characters?: string[];
  register?: boolean;
}

// ── shot language token library (skill-A baked into the UI) ──────────────────
const SHOT_PRESETS = [
  { label: "静止", token: "static shot" },
  { label: "横移", token: "pan left" },
  { label: "推进", token: "dolly in" },
  { label: "拉远", token: "dolly out" },
  { label: "升起", token: "crane up" },
  { label: "环绕", token: "orbit shot" },
  { label: "手持", token: "handheld" },
  { label: "跟拍", token: "tracking shot" },
  { label: "特写", token: "close-up" },
  { label: "中景", token: "medium shot" },
  { label: "全景", token: "wide shot" },
];

const STYLE_PRESETS = [
  { label: "电影感", token: "cinematic" },
  { label: "35mm 胶片", token: "35mm film grain" },
  { label: "黄昏", token: "golden hour" },
  { label: "晨光", token: "soft morning light" },
  { label: "夜景霓虹", token: "night scene, neon lighting" },
  { label: "浅景深", token: "shallow depth of field" },
  { label: "宽屏宽银幕", token: "anamorphic widescreen" },
  { label: "纪录片感", token: "documentary style" },
];

// ── helpers ──────────────────────────────────────────────────────────────────

async function refinePrompt(args: {
  prompt: string;
  shot: string[];
  style: string[];
  characters: CharacterCard[];
}): Promise<string> {
  const res = await fetch("/api/refine", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      prompt: args.prompt,
      shotLanguage: args.shot,
      style: args.style,
      characters: args.characters.map((c) => ({ name: c.name, description: c.description })),
    }),
  });
  const j = await res.json();
  if (j.error) throw new Error(j.error);
  return j.refined as string;
}

async function fileToBase64(file: File): Promise<{ data: string; dataUrl: string }> {
  return new Promise((resolve, reject) => {
    const fr = new FileReader();
    fr.onload = () => {
      const dataUrl = fr.result as string;
      const data = dataUrl.split(",", 2)[1] ?? "";
      resolve({ data, dataUrl });
    };
    fr.onerror = () => reject(new Error("file read failed"));
    fr.readAsDataURL(file);
  });
}

async function urlToCompressedBase64(url: string): Promise<{ data: string; dataUrl: string }> {
  // Browser-side fetch + canvas compress to keep payload < ~700KB (nginx 1MB cap)
  const resp = await fetch(url, { mode: "cors" });
  if (!resp.ok) throw new Error(`fetch image ${resp.status}`);
  const blob = await resp.blob();
  const objUrl = URL.createObjectURL(blob);
  try {
    const img = new Image();
    img.crossOrigin = "anonymous";
    await new Promise<void>((res, rej) => {
      img.onload = () => res();
      img.onerror = () => rej(new Error("image decode failed"));
      img.src = objUrl;
    });
    const maxSide = 640;
    let { width, height } = img;
    if (width > maxSide || height > maxSide) {
      if (width >= height) {
        height = Math.round((height * maxSide) / width);
        width = maxSide;
      } else {
        width = Math.round((width * maxSide) / height);
        height = maxSide;
      }
    }
    const canvas = document.createElement("canvas");
    canvas.width = width;
    canvas.height = height;
    const ctx = canvas.getContext("2d");
    if (!ctx) throw new Error("canvas ctx unavailable");
    ctx.drawImage(img, 0, 0, width, height);
    const dataUrl = canvas.toDataURL("image/jpeg", 0.62);
    const data = dataUrl.split(",", 2)[1] ?? "";
    return { data, dataUrl };
  } finally {
    URL.revokeObjectURL(objUrl);
  }
}

// ── component ────────────────────────────────────────────────────────────────

export function GenerateForm({
  tool,
  characters,
  onSubmit,
  prefillImageUrl,
  onConsumePrefill,
}: {
  tool: GenTool;
  characters: CharacterCard[];
  onSubmit: (p: SubmitPayload) => void;
  prefillImageUrl?: string | null;
  onConsumePrefill?: () => void;
}) {
  const [prompt, setPrompt] = useState("");
  const [shot, setShot] = useState<string[]>([]);
  const [style, setStyle] = useState<string[]>([]);
  const [selectedChars, setSelectedChars] = useState<string[]>([]);

  // Seedance video params
  const [duration, setDuration] = useState(5);
  const [resolution, setResolution] = useState<"480p" | "720p" | "1080p">("720p");
  const [ratio, setRatio] = useState("16:9");

  // generate_image params
  const [imgSize, setImgSize] = useState("1024x1024");

  // Veo params
  const [veoFast, setVeoFast] = useState(true);
  const [veoLandscape, setVeoLandscape] = useState(true);

  // image_to_video reference image
  const [refImage, setRefImage] = useState<{ data: string; dataUrl: string; sourceUrl?: string } | null>(
    null,
  );
  const [refLoading, setRefLoading] = useState(false);
  const [refError, setRefError] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [urlInput, setUrlInput] = useState("");

  // register toggle
  const [register, setRegister] = useState(true);

  // Prefill from gallery "use as ref" click
  useEffect(() => {
    if (tool === "image_to_video" && prefillImageUrl) {
      (async () => {
        setRefLoading(true);
        setRefError(null);
        try {
          const { data, dataUrl } = await urlToCompressedBase64(prefillImageUrl);
          setRefImage({ data, dataUrl, sourceUrl: prefillImageUrl });
        } catch (e) {
          setRefError((e as Error).message);
        } finally {
          setRefLoading(false);
          onConsumePrefill?.();
        }
      })();
    }
  }, [tool, prefillImageUrl, onConsumePrefill]);

  // Reset some state on tool switch (keeps prompt)
  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- intentional one-shot reset on tool switch
    setRefError(null);
  }, [tool]);

  const handleFile = useCallback(async (file: File) => {
    setRefLoading(true);
    setRefError(null);
    try {
      // Compress in canvas (same logic as urlToCompressedBase64)
      const tempUrl = URL.createObjectURL(file);
      const img = new Image();
      await new Promise<void>((res, rej) => {
        img.onload = () => res();
        img.onerror = () => rej(new Error("file decode failed"));
        img.src = tempUrl;
      });
      const maxSide = 640;
      let { width, height } = img;
      if (width > maxSide || height > maxSide) {
        if (width >= height) {
          height = Math.round((height * maxSide) / width);
          width = maxSide;
        } else {
          width = Math.round((width * maxSide) / height);
          height = maxSide;
        }
      }
      const canvas = document.createElement("canvas");
      canvas.width = width;
      canvas.height = height;
      const ctx = canvas.getContext("2d");
      if (!ctx) throw new Error("canvas ctx unavailable");
      ctx.drawImage(img, 0, 0, width, height);
      const dataUrl = canvas.toDataURL("image/jpeg", 0.62);
      const data = dataUrl.split(",", 2)[1] ?? "";
      URL.revokeObjectURL(tempUrl);
      setRefImage({ data, dataUrl });
    } catch {
      // fallback: raw read without compression (rare)
      try {
        const { data, dataUrl } = await fileToBase64(file);
        setRefImage({ data, dataUrl });
      } catch (e2) {
        setRefError((e2 as Error).message);
      }
    } finally {
      setRefLoading(false);
    }
  }, []);

  const loadUrl = useCallback(async () => {
    if (!urlInput.trim()) return;
    setRefLoading(true);
    setRefError(null);
    try {
      const { data, dataUrl } = await urlToCompressedBase64(urlInput.trim());
      setRefImage({ data, dataUrl, sourceUrl: urlInput.trim() });
    } catch (e) {
      setRefError((e as Error).message);
    } finally {
      setRefLoading(false);
    }
  }, [urlInput]);

  const togglePill = (list: string[], setList: (l: string[]) => void, token: string) => {
    setList(list.includes(token) ? list.filter((t) => t !== token) : [...list, token]);
  };

  const submit = async () => {
    if (!prompt.trim() && tool !== "image_to_video") return;
    if (tool === "image_to_video" && !refImage) return;

    // Compose final prompt: refine via tiny endpoint to inject shot + style + character tokens
    const charCards = characters.filter((c) => selectedChars.includes(c.id));
    let finalPrompt = prompt.trim();
    if (finalPrompt) {
      try {
        finalPrompt = await refinePrompt({ prompt: finalPrompt, shot, style, characters: charCards });
      } catch {
        // refine failure is non-fatal; fall back to original
      }
    }

    const payload: SubmitPayload = {
      tool,
      prompt: finalPrompt,
      params: {},
      characters: selectedChars.length ? selectedChars : undefined,
      register,
    };

    if (tool === "text_to_video" || tool === "image_to_video") {
      payload.params = { duration, resolution, ratio };
    } else if (tool === "veo_text_to_video") {
      payload.params = { fast: veoFast, landscape: veoLandscape };
    } else if (tool === "generate_image") {
      payload.params = { size: imgSize };
    }

    if (tool === "image_to_video" && refImage) {
      payload.image_base64 = refImage.data;
      payload.poster = refImage.sourceUrl;
    }

    onSubmit(payload);
  };

  // Auto-suggest prompt from a default if empty (just a hint, not auto-fill)
  const promptPlaceholder = (() => {
    switch (tool) {
      case "text_to_video":
        return "例:贝水在咖啡店木门前推开门,清晨阳光斜进来…(中文或英文都行,系统会自动润色)";
      case "image_to_video":
        return "(可选)描述运动:主角缓缓转头,微风拂动头发,镜头轻微推进";
      case "veo_text_to_video":
        return "例:一个少女在雨中奔跑,街灯下被淋湿的头发贴在脸上 — 8 秒,带原生同步音轨";
      case "generate_image":
        return "例:一只橘猫趴在木质书桌上,午后阳光透过窗帘,极简日系油画风";
    }
  })();

  const showVideoParams = tool === "text_to_video" || tool === "image_to_video";
  const showVeoParams = tool === "veo_text_to_video";
  const showImageParams = tool === "generate_image";
  const showRefImage = tool === "image_to_video";

  return (
    <div className="card p-5 flex flex-col gap-4">
      {/* Prompt */}
      <div>
        <label className="field-label">提示词 {tool === "image_to_video" ? "(可选)" : ""}</label>
        <textarea
          className="field-textarea"
          rows={4}
          placeholder={promptPlaceholder}
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
        />
      </div>

      {/* Reference image (image_to_video only) */}
      {showRefImage && (
        <div>
          <label className="field-label">参考图(必填)</label>
          <div className="flex flex-col gap-3">
            {refImage ? (
              <div className="flex items-start gap-3">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img
                  src={refImage.dataUrl}
                  alt="参考图"
                  className="w-32 h-32 object-cover rounded-lg border"
                  style={{ borderColor: "var(--border)" }}
                />
                <div className="flex-1 flex flex-col gap-1.5 text-xs" style={{ color: "var(--ink-soft)" }}>
                  <div>已就绪 · 压缩后约 {Math.round((refImage.data.length * 3) / 4 / 1024)} KB</div>
                  {refImage.sourceUrl && (
                    <div className="font-mono break-all">{refImage.sourceUrl.slice(0, 90)}</div>
                  )}
                  <button
                    onClick={() => setRefImage(null)}
                    className="btn btn-ghost text-xs self-start mt-1"
                  >
                    ✕ 换一张
                  </button>
                </div>
              </div>
            ) : (
              <>
                <div className="flex items-center gap-2">
                  <input
                    type="file"
                    accept="image/*"
                    ref={fileInputRef}
                    onChange={(e) => {
                      const f = e.target.files?.[0];
                      if (f) handleFile(f);
                    }}
                    className="hidden"
                  />
                  <button
                    type="button"
                    onClick={() => fileInputRef.current?.click()}
                    className="btn"
                    disabled={refLoading}
                  >
                    {refLoading ? "处理中…" : "📁 上传本地图"}
                  </button>
                  <span className="text-xs" style={{ color: "var(--ink-soft)" }}>
                    或粘贴 URL:
                  </span>
                </div>
                <div className="flex items-center gap-2">
                  <input
                    type="url"
                    placeholder="https://...cos.../foo.png"
                    value={urlInput}
                    onChange={(e) => setUrlInput(e.target.value)}
                    className="field-input flex-1"
                  />
                  <button
                    onClick={loadUrl}
                    className="btn"
                    disabled={refLoading || !urlInput.trim()}
                  >
                    加载
                  </button>
                </div>
              </>
            )}
            {refError && (
              <div className="text-xs" style={{ color: "var(--err)" }}>
                ⚠ {refError}
              </div>
            )}
          </div>
        </div>
      )}

      {/* Shot language pills */}
      <div>
        <label className="field-label">镜头语言(可多选)</label>
        <div className="flex flex-wrap gap-1.5">
          {SHOT_PRESETS.map((p) => (
            <button
              key={p.token}
              type="button"
              className="pill"
              data-active={shot.includes(p.token)}
              onClick={() => togglePill(shot, setShot, p.token)}
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      {/* Style pills */}
      <div>
        <label className="field-label">风格 / 光线(可多选)</label>
        <div className="flex flex-wrap gap-1.5">
          {STYLE_PRESETS.map((p) => (
            <button
              key={p.token}
              type="button"
              className="pill"
              data-active={style.includes(p.token)}
              onClick={() => togglePill(style, setStyle, p.token)}
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      {/* Characters */}
      {characters.length > 0 && (
        <div>
          <label className="field-label">角色卡(自动拼进 prompt)</label>
          <div className="flex flex-wrap gap-1.5">
            {characters.map((c) => (
              <button
                key={c.id}
                type="button"
                className="pill"
                data-active={selectedChars.includes(c.id)}
                onClick={() =>
                  setSelectedChars(
                    selectedChars.includes(c.id)
                      ? selectedChars.filter((i) => i !== c.id)
                      : [...selectedChars, c.id],
                  )
                }
              >
                👤 {c.name}
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Per-tool params */}
      {showVideoParams && (
        <div className="grid grid-cols-3 gap-3">
          <div>
            <label className="field-label">时长(s)</label>
            <input
              type="number"
              min={4}
              max={15}
              value={duration}
              onChange={(e) => setDuration(Math.min(15, Math.max(4, Number(e.target.value) || 5)))}
              className="field-input"
            />
          </div>
          <div>
            <label className="field-label">分辨率</label>
            <select
              value={resolution}
              onChange={(e) => setResolution(e.target.value as "480p" | "720p" | "1080p")}
              className="field-select"
            >
              <option value="480p">480p (草稿)</option>
              <option value="720p">720p (推荐)</option>
              <option value="1080p">1080p (慢)</option>
            </select>
          </div>
          <div>
            <label className="field-label">比例</label>
            <select
              value={ratio}
              onChange={(e) => setRatio(e.target.value)}
              className="field-select"
            >
              <option value="16:9">16:9 横</option>
              <option value="9:16">9:16 竖(抖音)</option>
              <option value="1:1">1:1 方</option>
              <option value="4:3">4:3</option>
              <option value="3:4">3:4</option>
              <option value="21:9">21:9 宽银幕</option>
            </select>
          </div>
        </div>
      )}

      {showVeoParams && (
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className="field-label">画质</label>
            <select
              value={veoFast ? "fast" : "high"}
              onChange={(e) => setVeoFast(e.target.value === "fast")}
              className="field-select"
            >
              <option value="fast">Fast(省钱快)</option>
              <option value="high">High(慢但稳)</option>
            </select>
          </div>
          <div>
            <label className="field-label">方向</label>
            <select
              value={veoLandscape ? "landscape" : "portrait"}
              onChange={(e) => setVeoLandscape(e.target.value === "landscape")}
              className="field-select"
            >
              <option value="landscape">横屏</option>
              <option value="portrait">竖屏</option>
            </select>
          </div>
        </div>
      )}

      {showImageParams && (
        <div>
          <label className="field-label">图尺寸</label>
          <select
            value={imgSize}
            onChange={(e) => setImgSize(e.target.value)}
            className="field-select max-w-xs"
          >
            <option value="1024x1024">1024×1024 (方)</option>
            <option value="1536x1024">1536×1024 (横)</option>
            <option value="1024x1536">1024×1536 (竖)</option>
          </select>
        </div>
      )}

      {/* Register toggle */}
      <label className="flex items-center gap-2 text-sm cursor-pointer select-none">
        <input
          type="checkbox"
          checked={register}
          onChange={(e) => setRegister(e.target.checked)}
        />
        <span style={{ color: "var(--ink-soft)" }}>
          同时追加到 {tool === "generate_image" ? "图片URL.md" : "视频URL.md"} 登记表(按 CLAUDE.md §媒体工作流)
        </span>
      </label>

      {/* Submit */}
      <div className="flex items-center justify-between gap-3 pt-1">
        <div className="text-xs" style={{ color: "var(--ink-soft)" }}>
          {tool === "text_to_video" && "Seedance 2.0 · 30-180s · 原生音频"}
          {tool === "image_to_video" && "Seedance 2.0 · 30-180s · 原生音频"}
          {tool === "veo_text_to_video" && "Google Veo 3.1 · 固定 8s · 同步音轨"}
          {tool === "generate_image" && "GPT-image-2 · ~15-40s · 自动降级链"}
        </div>
        <button
          className="btn btn-primary"
          disabled={
            (tool !== "image_to_video" && !prompt.trim()) ||
            (tool === "image_to_video" && !refImage) ||
            refLoading
          }
          onClick={submit}
        >
          ✨ 开始生成
        </button>
      </div>
    </div>
  );
}

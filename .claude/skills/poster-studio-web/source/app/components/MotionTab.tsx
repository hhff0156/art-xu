"use client";

import { useEffect, useState } from "react";

export interface MotionPresetInfo {
  id: string;
  label_zh: string;
  label_en: string;
  best_for: string;
}

interface MotionTabProps {
  presets: MotionPresetInfo[];
  initialSourceUrl?: string;
  onGenerate: (args: {
    source_url: string;
    preset_id: string;
    story_title?: string;
    genre?: string;
    director_anchor?: string;
    ratio?: string;
    resolution?: string;
    duration?: number;
  }) => void;
  defaultStory?: string;
  defaultGenre?: string;
  defaultDirector?: string;
}

export function MotionTab({
  presets,
  initialSourceUrl,
  onGenerate,
  defaultStory,
  defaultGenre,
  defaultDirector,
}: MotionTabProps) {
  const [sourceUrl, setSourceUrl] = useState(initialSourceUrl ?? "");
  const [presetId, setPresetId] = useState<string>(presets[0]?.id ?? "");
  const [ratio, setRatio] = useState<string>("1:1");
  const [resolution, setResolution] = useState<string>("480p");
  const [duration, setDuration] = useState<number>(5);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- sync controlled state from prop
    if (initialSourceUrl) setSourceUrl(initialSourceUrl);
  }, [initialSourceUrl]);

  function submit() {
    setError(null);
    if (!sourceUrl) {
      setError("请填写源海报 URL,或从画廊点 '→ 运动'");
      return;
    }
    if (!presetId) {
      setError("请选择运动预设");
      return;
    }
    onGenerate({
      source_url: sourceUrl,
      preset_id: presetId,
      ratio,
      resolution,
      duration,
      story_title: defaultStory,
      genre: defaultGenre,
      director_anchor: defaultDirector,
    });
  }

  return (
    <div className="card p-5 flex flex-col gap-4">
      <div className="field-section">
        <label className="field-label" htmlFor="source_url">源海报 URL(从画廊选 → 运动 会自动填)</label>
        <input
          id="source_url"
          type="text"
          className="field-input"
          placeholder="https://trbucket-…cos.ap-shanghai.myqcloud.com/obsidian-media/img/…png"
          value={sourceUrl}
          onChange={(e) => setSourceUrl(e.target.value)}
        />
        {sourceUrl && (
          <div className="mt-2 card-sunken p-2 flex items-center gap-3">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={sourceUrl} alt="" className="h-20 object-cover rounded-md" />
            <div className="text-xs flex-1" style={{ color: "var(--ink-soft)" }}>
              这张图会被压缩(longest 640 / JPEG q=60)后送给 Seedance image_to_video
            </div>
          </div>
        )}
      </div>

      <div>
        <div className="field-label">运动预设(选一个)</div>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-2">
          {presets.map((p) => (
            <button
              key={p.id}
              type="button"
              className="preset-card text-left"
              data-active={presetId === p.id}
              onClick={() => setPresetId(p.id)}
            >
              <div className="preset-card-title">{p.label_zh}</div>
              <div className="preset-card-sub">{p.label_en}</div>
              <div className="preset-card-sub" style={{ color: "var(--ink-mute)" }}>
                适合:{p.best_for}
              </div>
            </button>
          ))}
        </div>
      </div>

      <div className="field-row">
        <div className="field-section">
          <label className="field-label" htmlFor="ratio">比例</label>
          <select id="ratio" className="field-select" value={ratio} onChange={(e) => setRatio(e.target.value)}>
            <option value="1:1">1:1(方版)</option>
            <option value="16:9">16:9(横版)</option>
            <option value="9:16">9:16(竖版)</option>
            <option value="4:3">4:3</option>
            <option value="3:4">3:4</option>
            <option value="21:9">21:9 cinemascope</option>
          </select>
        </div>
        <div className="field-section">
          <label className="field-label" htmlFor="resolution">分辨率</label>
          <select id="resolution" className="field-select" value={resolution} onChange={(e) => setResolution(e.target.value)}>
            <option value="480p">480p(~30s,海报够用)</option>
            <option value="720p">720p(~60s)</option>
            <option value="1080p">1080p(~120s)</option>
          </select>
        </div>
        <div className="field-section">
          <label className="field-label" htmlFor="duration">时长(s)</label>
          <select
            id="duration"
            className="field-select"
            value={String(duration)}
            onChange={(e) => setDuration(Number(e.target.value))}
          >
            <option value="4">4s</option>
            <option value="5">5s(推荐)</option>
            <option value="6">6s</option>
            <option value="8">8s</option>
            <option value="10">10s</option>
          </select>
        </div>
      </div>

      {error && (
        <div className="text-xs" style={{ color: "var(--err)" }}>
          {error}
        </div>
      )}

      <div className="flex justify-end">
        <button onClick={submit} className="btn btn-primary">
          生成运动海报
        </button>
      </div>
    </div>
  );
}

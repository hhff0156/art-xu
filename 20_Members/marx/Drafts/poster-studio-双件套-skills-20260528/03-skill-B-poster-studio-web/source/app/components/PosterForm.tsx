"use client";

import { useMemo } from "react";

/**
 * The main poster brief form.
 *
 * Inputs:
 *   story_title, logline, tagline, genre, director_anchor, key_object,
 *   subject_hint, setting_hint, title_text, title_named_style, title_case,
 *   title_placement, aspect, quality
 *
 * Surfaces:
 *   - genre dropdown with recommended-director highlights
 *   - logline / key_object as required
 *   - typography sub-section (collapsible)
 */

export interface PosterFormState {
  story_title: string;
  logline: string;
  tagline: string;
  genre: string;
  director_anchor: string;
  key_object: string;
  subject_hint: string;
  setting_hint: string;
  title_text: string;
  title_named_style: string;
  title_case: "all-caps" | "title-case" | "mixed";
  title_placement: string;
  aspect: "1:1" | "2:3" | "16:9" | "9:16";
  quality: "high" | "medium" | "low";
}

export const DEFAULT_FORM: PosterFormState = {
  story_title: "",
  logline: "",
  tagline: "",
  genre: "现代心理-赌徒",
  director_anchor: "毕赣 + PTA",
  key_object: "",
  subject_hint: "",
  setting_hint: "",
  title_text: "",
  title_named_style: "",
  title_case: "title-case",
  title_placement: "",
  aspect: "2:3",
  quality: "high",
};

interface FormProps {
  state: PosterFormState;
  onChange: (next: PosterFormState) => void;
  meta?: {
    genres: string[];
    directors: string[];
    recommended: Record<string, string[]>;
  };
  showAspect?: boolean;       // Hide when in "four-up" tab
}

export function PosterForm({ state, onChange, meta, showAspect = true }: FormProps) {
  const recommendedSet = useMemo(() => {
    if (!meta) return new Set<string>();
    return new Set(meta.recommended[state.genre] ?? []);
  }, [meta, state.genre]);

  function patch<K extends keyof PosterFormState>(k: K, v: PosterFormState[K]) {
    onChange({ ...state, [k]: v });
  }

  return (
    <div className="card p-5 flex flex-col gap-4">
      <div className="field-row">
        <div className="field-section">
          <label className="field-label" htmlFor="story_title">故事 / 主标题</label>
          <input
            id="story_title"
            type="text"
            className="field-input"
            placeholder="例如:筹码 / Burning Daylight"
            value={state.story_title}
            onChange={(e) => patch("story_title", e.target.value)}
          />
        </div>
        <div className="field-section">
          <label className="field-label" htmlFor="key_object">关键道具 / 物体崇拜</label>
          <input
            id="key_object"
            type="text"
            className="field-input"
            placeholder="例如:三片德州扑克筹码 / a pair of running shoes"
            value={state.key_object}
            onChange={(e) => patch("key_object", e.target.value)}
          />
        </div>
      </div>

      <div className="field-section">
        <label className="field-label" htmlFor="logline">Logline(一句话)</label>
        <textarea
          id="logline"
          className="field-textarea"
          placeholder="例如:一片德州扑克筹码捡到他手上时,他以为自己在赢;等他在楼顶把三片全输出去,他才知道他这一辈子最高位也只攒到 3 片。(中文 / 英文都行,后端会翻成英文喂模型)"
          rows={3}
          value={state.logline}
          onChange={(e) => patch("logline", e.target.value)}
        />
      </div>

      <div className="field-section">
        <label className="field-label" htmlFor="tagline">Tagline / 副标(可选)</label>
        <input
          id="tagline"
          type="text"
          className="field-input"
          placeholder="例如:三片之后,你就是赢家"
          value={state.tagline}
          onChange={(e) => patch("tagline", e.target.value)}
        />
      </div>

      <div className="field-row">
        <div className="field-section">
          <label className="field-label" htmlFor="genre">类型</label>
          <select
            id="genre"
            className="field-select"
            value={state.genre}
            onChange={(e) => {
              const g = e.target.value;
              const recs = meta?.recommended[g] ?? [];
              const newDirector = recs[0] ?? state.director_anchor;
              onChange({ ...state, genre: g, director_anchor: newDirector });
            }}
          >
            {(meta?.genres ?? []).map((g) => (
              <option key={g} value={g}>{g}</option>
            ))}
          </select>
        </div>
        <div className="field-section">
          <label className="field-label" htmlFor="director_anchor">导演锚</label>
          <select
            id="director_anchor"
            className="field-select"
            value={state.director_anchor}
            onChange={(e) => patch("director_anchor", e.target.value)}
          >
            {(meta?.directors ?? []).map((d) => (
              <option key={d} value={d}>
                {recommendedSet.has(d) ? "★ " : ""}
                {d}
              </option>
            ))}
          </select>
          {recommendedSet.size > 0 && (
            <div className="text-[11px] mt-0.5" style={{ color: "var(--ink-mute)" }}>
              ★ = 该类型的推荐锚
            </div>
          )}
        </div>
      </div>

      <details className="card-sunken p-3 rounded-lg">
        <summary className="cursor-pointer text-sm font-medium" style={{ color: "var(--ink-soft)" }}>
          字体 / 标题排版(可选)
        </summary>
        <div className="mt-3 flex flex-col gap-3">
          <div className="field-row">
            <div className="field-section">
              <label className="field-label" htmlFor="title_text">标题文本(渲染进图)</label>
              <input
                id="title_text"
                type="text"
                className="field-input"
                placeholder="留空 = 不渲染标题(只出纯画面)"
                value={state.title_text}
                onChange={(e) => patch("title_text", e.target.value)}
              />
            </div>
            <div className="field-section">
              <label className="field-label" htmlFor="title_case">大小写</label>
              <select
                id="title_case"
                className="field-select"
                value={state.title_case}
                onChange={(e) => patch("title_case", e.target.value as PosterFormState["title_case"])}
              >
                <option value="title-case">Title Case</option>
                <option value="all-caps">ALL CAPS</option>
                <option value="mixed">Mixed</option>
              </select>
            </div>
          </div>
          <div className="field-row">
            <div className="field-section">
              <label className="field-label" htmlFor="title_named_style">具名字体风格</label>
              <input
                id="title_named_style"
                type="text"
                className="field-input"
                placeholder="例如:condensed Chinese display gothic / 1970s slab serif"
                value={state.title_named_style}
                onChange={(e) => patch("title_named_style", e.target.value)}
              />
            </div>
            <div className="field-section">
              <label className="field-label" htmlFor="title_placement">位置</label>
              <input
                id="title_placement"
                type="text"
                className="field-input"
                placeholder="例如:bottom-center safe zone / upper-left vertical"
                value={state.title_placement}
                onChange={(e) => patch("title_placement", e.target.value)}
              />
            </div>
          </div>
        </div>
      </details>

      <details className="card-sunken p-3 rounded-lg">
        <summary className="cursor-pointer text-sm font-medium" style={{ color: "var(--ink-soft)" }}>
          主体 / 场景 hint(可选,留空自动推断)
        </summary>
        <div className="mt-3 flex flex-col gap-3">
          <div className="field-section">
            <label className="field-label" htmlFor="subject_hint">主体描述</label>
            <input
              id="subject_hint"
              type="text"
              className="field-input"
              placeholder="例如:weathered Asian man in late 40s, navy trench coat"
              value={state.subject_hint}
              onChange={(e) => patch("subject_hint", e.target.value)}
            />
          </div>
          <div className="field-section">
            <label className="field-label" htmlFor="setting_hint">场景描述</label>
            <input
              id="setting_hint"
              type="text"
              className="field-input"
              placeholder="例如:rooftop of 1990s Kowloon walkup, low fog ceiling"
              value={state.setting_hint}
              onChange={(e) => patch("setting_hint", e.target.value)}
            />
          </div>
        </div>
      </details>

      {showAspect && (
        <div className="field-row">
          <div className="field-section">
            <label className="field-label" htmlFor="aspect">比例</label>
            <select
              id="aspect"
              className="field-select"
              value={state.aspect}
              onChange={(e) => patch("aspect", e.target.value as PosterFormState["aspect"])}
            >
              <option value="2:3">2:3 单页(电影海报经典)</option>
              <option value="16:9">16:9 横版 banner</option>
              <option value="1:1">1:1 方版 social</option>
              <option value="9:16">9:16 竖屏 story</option>
            </select>
          </div>
          <div className="field-section">
            <label className="field-label" htmlFor="quality">质量</label>
            <select
              id="quality"
              className="field-select"
              value={state.quality}
              onChange={(e) => patch("quality", e.target.value as PosterFormState["quality"])}
            >
              <option value="high">high(默认,~20s)</option>
              <option value="medium">medium(~12s)</option>
              <option value="low">low(~6s)</option>
            </select>
          </div>
        </div>
      )}
    </div>
  );
}

/** Adapt the form state to a BuildBriefInput-shaped object for /api/preview and /api/generate. */
export function formToBrief(state: PosterFormState) {
  const typography = state.title_text
    ? {
        title: state.title_text,
        case: state.title_case,
        named_style: state.title_named_style || undefined,
        placement: state.title_placement || undefined,
      }
    : undefined;
  return {
    story_title: state.story_title,
    logline: state.logline,
    tagline: state.tagline || undefined,
    genre: state.genre,
    director_anchor: state.director_anchor,
    key_object: state.key_object,
    subject_hint: state.subject_hint || undefined,
    setting_hint: state.setting_hint || undefined,
    aspect: state.aspect,
    typography,
  };
}

/** Quick validation — return error string or null. */
export function validateForm(state: PosterFormState): string | null {
  if (!state.story_title.trim()) return "请填写故事 / 主标题";
  if (!state.logline.trim()) return "请填写 logline(一句话)";
  if (!state.key_object.trim()) return "请填写关键道具(物体崇拜对象)";
  if (!state.genre) return "请选择类型";
  if (!state.director_anchor) return "请选择导演锚";
  return null;
}

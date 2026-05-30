---
placeholder_links: true
---

# concept-designer 网页版 — webapp/

> 本机 localhost 跑的 concept designer 工作台,UI 复刻 chat 里的 6 段管线但视觉化。
> 后端是 `../scripts/server.py`(Python stdlib),前端是这个目录(零依赖,原生 JS + Google Fonts CDN)。

## 启动

```bash
# 在 vault 根目录(从 stylesheet 路径推 vault 根)
python3 20_Members/marx/Drafts/concept-designer-skill/scripts/server.py
```

或:

```bash
bash 20_Members/marx/Drafts/concept-designer-skill/scripts/start.sh
```

默认 `127.0.0.1:7878`,浏览器自动开。可以 `PORT=8080 ./start.sh` 改端口。

## UI 结构

```
┌─────────────────────────────────────────────────────────────┐
│ HEADER · brand + status                                     │
├──────────────┬─────────────────────────────┬────────────────┤
│ LEFT SIDEBAR │      STAGE CANVAS           │ RIGHT GALLERY  │
│              │                             │                │
│ Pipeline 7   │ Stage title + lead          │ Iteration      │
│ stages       │                             │ History        │
│ (clickable)  │ Composer:                   │ thumbnails     │
│              │  • prompt textarea          │ + click open   │
│ Aesthetic    │  • options                  │ + lightbox     │
│ pack list    │  • trademark preview        │                │
│ (15 packs)   │                             │ Export / Clear │
│              │ Buttons:                    │                │
│ Remix axis   │  ⚒ Generate                │                │
│ select       │  ✓ Next stage              │                │
│              │  ↻ Re-roll                  │                │
│              │  ← Back                     │                │
│              │                             │                │
│              │ Result card:                │                │
│              │  • image with click→        │                │
│              │    lightbox                 │                │
│              │  • metadata                 │                │
└──────────────┴─────────────────────────────┴────────────────┘
│ FOOTER · user · pack · vault-media link                     │
└─────────────────────────────────────────────────────────────┘
```

## 7 个 stage(每个对应一个 `<template>` 在 index.html 里)

| Stage | 类型 | 是否出图 | 时间 |
|---|---|---|---|
| 0 · Philosophy | 写命名设计哲学 .md | ❌ | 即时 |
| 1 · Reference | 8 槽 prompt 组合 + 商标扫描 | ❌ | 即时 |
| 2 · Silhouette | `generate_image` 1024×1024 medium | ✅ × 1 | ~30s |
| 3 · Thumbnails | `generate_image` 1024×1024 medium × 4-6 | ✅ × 4-6 | ~1-3min |
| 4 · Blockout | `generate_image` 1536×1024 high | ✅ × 1 | ~30-60s |
| 5 · Detail Pass | `edit_image` on blockout | ✅ × 1 | ~30-90s |
| 6 · Final Polish | `edit_image` on detail | ✅ × 1 | ~30-90s |

完整 6 段 = ~5-10 分钟(7-9 张图)。Fast lane(1 → 4 → 6) = ~3 分钟(3 张图)。

## 视觉设计选择

- **配色**: Mnemosyne IP 三色 — 暗红 `#8B3A1A`(crimson)/ 深金 `#B8860B`(brass)/ 冷蓝 `#1B3A5C`(vault-blue),底色近黑 `#0A0807`(ink) + 骨白 `#DDD2B8`(bone)
- **字体**: Cinzel(serif, 标题, 配 marx 的 IP 品牌)+ Inter Tight(sans, body)+ JetBrains Mono(数字 / ID / prompt) + Instrument Serif(editorial italic)
- **风格**: warm brutalist editorial × grimdark cathedral —— 灵感取自 Mercury Bank "editorial banking" 的克制(1px hairline + cream surface)+ 战锤 40k 的哥特(cinzel + 暗红)+ 印章美学(纯色块 + 边缘干净)
- **动效**: 极少 —— 只在生成中的 shimmer + status dot pulse + 卡片 hover 透明度。不用 bouncy spring,不用色彩 ripple。

## 状态管理

全部在浏览器内,前端 vanilla JS 一个全局 `state` 对象 + `localStorage` 缓存最近 50 张 gallery 项。

```js
state = {
  currentStage: 'philosophy',
  selectedPack: <pack>,
  selectedRemix: <axis or null>,
  philosophy: <md text>,
  userIntent: <one-liner>,
  refPrompt, refNegative,
  silResult, thumbnails[], thumbnailSelected,
  blockoutResult, detailResult, polishResult,
  gallery: [<all generations>]
}
```

刷新页面后 gallery 历史还在(localStorage),但 pipeline state 不保(避免半 stale)——这是有意的:进网页 = 新一次 pipeline,gallery 是历史索引。

## 商标扫描器

`Stage 1 Reference` 里 prompt textarea `input` 事件 debounce 400ms 触发 `/api/translate`,显示替换预览(红色 from + 绿色 to,词长按递减排序)。

如果用户关掉了 trademark-safe checkbox(在 Philosophy 阶段),则跳过扫描,发原 prompt(用户自担风险,适合 Midjourney/SDXL 渠道,但 GPT-image-2 大概率被拒)。

## Mnemosyne 自动检测

`Stage 0` 用户点"哲学定稿"时,函数 `detectMnemosyne()` 用 `/api/state` 给的 28 个关键词扫 philosophy + user-intent 拼接文本。中一个 → 自动切 `mnemosyne-entropy-ember` pack + 显示 banner(冷蓝/暖金渐变左边框 + Cinzel `<b>Mnemosyne detected</b>`)。

## 失败处理

- 生成失败 → 红色 `error-banner`(`var(--err)` 左边框)显示具体错误文本(包括 GPT-image-2 的 reject reason)+ 当时耗时
- 网络错误 → 502 status + 简短文案
- log 写盘失败 → 不阻塞,在 entry 上加 `log_warning` 字段提示

## 多窗口 / 同主机多人

设计是**单人 single-tab**。两个 tab 都用同一 localStorage,会撞。需要并发请告诉我加 conv-id 隔离(类似 `transmodal-workstation`)。

## 修改 / 增加 style pack

直接改 `../assets/style-packs.json`,加一个 entry。刷新页面就有(前端从 `/api/state` 拉)。

最小 entry:

```json
{
  "id": "your-pack-id",
  "name": "Your Pack Name",
  "description": "一句话描述",
  "trademark_safe": true,
  "palette": ["#aabbcc", "#ddeeff"],
  "recommended_size": "1536x1024",
  "composition_hint": "...",
  "base_prefix": "oil painting on canvas, ... {subject} ... {environment} ...",
  "negative_default": "..."
}
```

`{subject}` 和 `{environment}` 占位符会被前端 `composeReferencePrompt()` 替换。

## 修改 trademark 翻译表

改 `../scripts/server.py` 里 `TRADEMARK_MAP` 字典。重启 server 后生效。

未来计划:把这表搬到 `../references/prompt-formulas.md` 的 JSON 块,前后端共用一份源。

## 调试

打开浏览器 DevTools console。`window.state` 暴露了所有状态(本来没暴露,但你可以加一行 `window.state = state` 到 `app.js` 末尾)。`/api/state` 直接 GET 看 server 端看到的配置。

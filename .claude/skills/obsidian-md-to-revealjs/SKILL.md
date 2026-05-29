---
name: obsidian-md-to-revealjs
description: Convert one OR multiple Obsidian-flavored Markdown notes into a single-file reveal.js HTML slide deck with a Chinese-friendly, beige + 4-accent serif theme inspired by Tiago Forte's PARA reveal slides. Triggers on requests like "做成幻灯片 / 演示文稿 / 展示用 HTML / slide deck / reveal.js / 给团队演示 / 投屏 / 演讲版". Each `## H2` becomes its own independent slide; multiple sources are linked by a deck cover + per-source section covers. Reuses obsidian-md-to-html's parser (no code duplication). Output is a single .reveal.js.html file (CDN-only deps). HOW TO INVOKE (agent): always flag-based — python3 convert.py --source <in.md> --output <out.reveal.js.html>; positional args or -o shorthand are rejected.
---

# obsidian-md-to-revealjs

把一份或多份 Obsidian Markdown 转成**单文件 reveal.js 演讲稿**(`*.reveal.js.html`)。可直接在浏览器全屏播放、键盘翻页、导出 PDF。

每个 `## H2` 自动成为一张独立 slide;多个 source 合并时自动加 deck 总封面 + 各 source 的 section cover。

## Quick Usage(给 agent · 第一屏必读)

**flag-based,不接受位置参数**。单 source 最小命令:

```bash
python3 .claude/skills/obsidian-md-to-revealjs/convert.py \
  --source "path/to/note.md" \
  --output "path/to/note.reveal.js.html"
```

多 source → 用 `--config deck.json`(见下方「用法 §B」)。
✗ 不支持:`convert.py note.md -o out.html`(位置参数 / `-o` 简写 → argparse 报 `unrecognized arguments`)。

## 何时触发

用户说出以下任一类需求时启用本 skill:

- "做成幻灯片 / 演示文稿 / 演讲版 / slide deck"
- "做个给团队演示用的 HTML / 投屏用"
- "用 reveal.js 做"、"reveal.js.html"
- "每个 section 独立"(强提示)
- 用户给出明显的 **演讲风格参考文档**(reveal.js / Keynote / Slidev 风)
- 在 vault 内任何"做 HTML"需求,且**目的是演讲/展示**(而不是网页/打印)

> 静态网页 / 可打印手册 → 走姊妹 skill `obsidian-md-to-html`(不要走本 skill)

## 与姊妹 skill 的关系

本 skill **依赖** `obsidian-md-to-html` 的 markdown parser:
- `Placeholder`
- `parse_frontmatter`
- `parse_blocks` (需要 `as_list=True` 拿 block list 用于 slide 切分)
- `render_inline`
- `render_frontmatter`
- `slugify`

如果姊妹 skill 不存在,本 skill 启动即报错退出。不复制代码是为了:**parser 升级 → 两个输出都受益**。

## 输出

**单个 `<name>.reveal.js.html` 文件**。包含:
- reveal.js **4.6**(jsdelivr CDN,稳定版)
- mermaid 10.x(jsdelivr CDN,在 `Reveal.on('ready')` 与 `slidechanged` 时渲染 `pre.mermaid`)
- 内联 theme.css(米色调 + 4 色 accent + 衬线标题 + 无衬线正文)
- 全部 slide 内容,长 slide 自动可滚动 (`data-state="scrollable"`)

## Slide 分页规则

固定按 **H1 / H2** 切分,即:每个 `# ` 或 `## ` 标题都开启一张新 slide。

理由:
- 简单 / 可预测 / 让 Markdown 作者只用一种约定
- 跟参考文档(PARA 结构解读-reveal.html)一张 slide 一个 H2 的节奏一致

如果一篇 md 有大量 H2 而希望更粗粒度,目前唯一办法是手动改 markdown(把若干 H2 改成 H3 — H3 不切 slide,会作为该 slide 内部子标题)。未来可加 strategy 字段。

## Slide 类型

| Class | 何时生成 | 内容 |
|---|---|---|
| `.deck-cover` | 仅多 source | Deck 总封面,显示 site_title + 章节数 + 操作提示 |
| `.source-cover` | 每个 source 一张 | 显示 source title + 来源路径 + frontmatter 折叠 + 该 source 第一个 H1/H2 之前的开篇内容 |
| `.content-slide` | 每个 H1/H2 一张 | 显示 H1/H2 标题 + 该节内容(列表/表格/callout/mermaid 等),长内容可滚动 |

## 主题

固定使用本 skill 自带的 `assets/theme.css`(米色调 + 4 色 accent),**不**使用 reveal.js 11 内置主题。

如需改色,直接编辑 `assets/theme.css` 顶部的 `:root` 变量(`--bg`, `--c-1` ~ `--c-4` 等)。

## 用法

### A. 单 source CLI(简单场景)

```bash
python3 ~/.claude/skills/obsidian-md-to-revealjs/convert.py \
  --source "20_Members/marx/Drafts/某 SOP-草稿.md" \
  --output "20_Members/marx/Drafts/某 SOP.reveal.js.html" \
  --vault-root "~/Documents/MyVault"
```

### B. 多 source JSON config(推荐 — 跟 obsidian-md-to-html 风格一致)

```bash
python3 ~/.claude/skills/obsidian-md-to-revealjs/convert.py --config deck.json
```

`deck.json`:

```json
{
  "site_title": "PARA 完整指南",
  "output":     "attachments/para-html/para.reveal.js.html",
  "vault_root": "~/Documents/MyVault",
  "documents": [
    {
      "title":  "PARA 结构解读 · 团队沟通版",
      "slug":   "para-structure",
      "source": "3-资源 Resources/方法论 Methodology/PARA结构解读.md"
    },
    {
      "title":  "概念 · PARA (LLMWiki)",
      "slug":   "concept-para-llmwiki",
      "source": "3-资源 Resources/LLMWiki/wiki/concepts/概念_PARA.md"
    }
  ],
  "wikilink_map": {
    "PARA结构解读": "#/sec-para-structure",
    "概念_PARA":  "#/sec-concept-para-llmwiki"
  },
  "reveal_init": {
    "transition": "slide",
    "slideNumber": "c/t",
    "controls": true
  }
}
```

**字段说明**:

| 字段 | 必填 | 说明 |
|---|:---:|---|
| `site_title` | ✓ (多 source) | Deck 总封面 + browser tab 标题 |
| `output` | ✓ | 输出 .reveal.js.html 路径,相对 vault_root 或绝对 |
| `vault_root` |  | 默认 cwd |
| `documents[]` | ✓ (多 source) | 每项 `title` / `slug` / `source` 必填,**顺序即 slide 顺序** |
| `source` | ✓ (单 source) | 单 source 模式的 .md 路径 |
| `wikilink_map` |  | 自定义 wikilink target → slide 锚点(`#/sec-{slug}`)。本批 stem 会自动填 |
| `reveal_init` |  | 合入 Reveal.initialize() 的额外字段(transition / slideNumber / controls 等) |
| `reveal_js_cdn` / `reveal_css_cdn` / `reveal_reset_cdn` |  | 自定义 reveal.js CDN 路径 |
| `mermaid_cdn` |  | 自定义 mermaid.js CDN |

## 文件命名约定

输出文件名**统一带 `.reveal.js.html` 后缀**,区别于普通静态 HTML:

- ✓ `团队 lessons 运营 checklist.reveal.js.html`
- ✗ `团队 lessons 运营 checklist.html` (会被误以为是 obsidian-md-to-html 的产物)

便于扫一眼文件名就知道这是演示文稿。

## Claude 用本 skill 的步骤

1. **先和用户确认**: 源 md 路径(单或多)、输出路径、deck 站点标题
2. **必要时整理 markdown**: 用 H2 切分内容是关键——预览 .md 里 H2 数量大致等于 slide 数 (再加 cover slide)。如果某节内容过多,提示用户改成两个 H2
3. **写 config 或直接 CLI**:
   - 多 source → JSON config 落到 `attachments/<topic>-html/_config-reveal.json`(便于复跑)
   - 单 source → 直接 CLI
4. **跑 skill**:`python3 ~/.claude/skills/obsidian-md-to-revealjs/convert.py --config xxx.json`
5. **校验**: `open` 在浏览器打开,确认 slide 数、mermaid 渲染、布局未爆框
6. **遵守 vault 写盘规则**: 输出落到 `00_Team/`、`3-资源 Resources/` 等"默认禁止"区,**必须先向用户确认**;推荐落到 `attachments/<topic>-html/` 个人附件区

## 已知限制

- **CDN 依赖**: reveal.js + mermaid 都走 jsdelivr。完全离线场景把 `reveal_js_cdn` / `mermaid_cdn` 等改成本地路径
- **mermaid 在初次进入某 slide 时才渲染**: 已通过 `Reveal.on('ready')` + `Reveal.on('slidechanged')` 兜底,但首次加载某些 slide 可能短暂延迟
- **长 slide 内容溢出**: 自动加 `.scrollable` 类让单 slide 可滚动,但更推荐拆 H2
- **不支持 reveal.js vertical slides**: 当前只做单层水平 slide,纵向嵌套需扩展 skill
- **wikilink 跨 slide**: 自动映射到 `#/sec-{slug}` (reveal.js fragment hash);跨 deck 的 wikilink 渲染为不可点 chip
- **不支持 frontmatter 内 slide-config**: `title:` 等会作为元信息表显示,但 `slide_strategy` 等已废弃(分页固定按 H1/H2)
- **图表是 svg/mermaid**: 不支持源 .md 里嵌入手画 HTML/SVG(被 html.escape 转义)

## 与 obsidian-md-to-html 的差异速查

| 维度 | obsidian-md-to-html | obsidian-md-to-revealjs |
|---|---|---|
| 输出 | 多个 .html (multi) 或 单 .html (merge) | 单个 .reveal.js.html |
| 文件后缀 | `.html` | `.reveal.js.html` |
| 适合场景 | 阅读 / 打印 / 邮件分享 | 投屏演讲 / 团队培训 / 全屏 |
| 内容密度 | 高(连续滚动) | 中(每 slide 一个 H2) |
| 翻页方式 | 滚动条 | 键盘 ← → / 鼠标点击 / 触屏 |
| 主题 | 单一自定义 CSS | 单一自定义 theme.css(米色调) |
| 多 source | merge 模式滚动堆叠 | deck-cover + 各 source-cover + content slides |

## 文件布局

```
~/.claude/skills/obsidian-md-to-revealjs/
├── SKILL.md             # 本文档
├── convert.py           # 主程序(import 姊妹 skill 的 parser)
└── assets/
    └── theme.css        # 内联到输出 HTML 的演示主题
```

## 历史 / 来源

- **2026-05-25 骨架建立**: 平台/marx 准备 SKILL.md 接口 design
- **2026-05-25 填充实现**: 实现 convert.py + theme.css(米色调 + 4 色 accent,参考 PARA结构解读-reveal.html);加多 source 支持(deck-cover + section-covers + content-slides)

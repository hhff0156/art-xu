---
name: obsidian-md-to-html
description: Convert Obsidian-flavored Markdown notes into standalone, printable HTML using a zero-dependency Python script. Triggers on requests like "导出为 HTML / 转 html / 把这几篇 md 导成可分享的网页 / make a static site from these notes / export to html / 打印版 / printable version". Supports Obsidian-specific syntax (frontmatter, wikilinks, callouts, embeds, mermaid) and produces a small linked HTML bundle with a navigation index and shared CSS — ideal when the user wants to read, share, or print vault notes outside Obsidian.
---

# obsidian-md-to-html

把一个或多个 Obsidian Markdown 笔记转成一组互相链接的静态 HTML。零外部依赖,只用 Python 3 标准库。输出可双击打开、可打印、可分享。

## 何时触发

当用户说出以下任意一类需求时启用本 skill:

- "把 X 转成 HTML / 导出 HTML / 生成 HTML 版"
- "给我做个可分享的 / 可打印的 / 可发邮件的版本"
- "把这几篇 md 拼一起做个小站点 / mini site"
- "export to html", "static site from these notes", "printable version"
- "做个不依赖 Obsidian 也能看的版本"

**不适用**:
- 单纯把 markdown 渲染成 PDF → 让用户先 HTML 再用浏览器打印,或换用其他工具
- 大型站点 / 多层目录 / 主题切换 → 本 skill 走的是"几篇笔记 + 一个导航"的轻量场景

## 两种输出模式

| 模式 | 触发 | 输出 | 适合场景 |
|---|---|---|---|
| **multi** (默认) | 不显式开启 merge | 每篇一份 `<slug>.html` + 顶栏导航 + `index.html` | 几篇笔记互相引用,做"轻量小站" |
| **merge** | config `"merge": true` 或 CLI `--merge` | **单个** `<merge_filename>.html` (默认从 site_title 生成),顶部 TOC,每个 source 一个 `<section>`,跨 source 的 wikilink 自动改成同页锚点 | 想要一份"完整文档"用于分享 / 打印 / 邮件附件 |

两种模式共享:`style.css`、所有渲染能力(callout、mermaid、wikilink chip 等)。

## 输出物

multi 模式:
- `<slug>.html` × N
- `index.html` (可关闭)
- `style.css` (可关闭)

merge 模式:
- `<merge_filename>` 单文件 (默认 `<site_title-slug>.html`)
- `style.css` (可关闭)

## 支持的 Obsidian 语法

| 语法 | 渲染成 |
|---|---|
| YAML frontmatter | 顶部可折叠 `<details>` 元信息表 |
| 标题 h1–h6 | `<hN id="...">`,id 来自标题 slug |
| 列表 / 任务列表 | `<ul>` / `<ol>`,任务列表带 checkbox |
| 表格 (`:---:` 对齐 / `\|`) | `<table class="md-table">`,带列对齐 |
| Blockquote | `<blockquote>` |
| **Obsidian Callout** `> [!type] title` | 带分色的 `<div class="callout callout-{type}">`,支持 note/tip/warning/important/quote/example/abstract/todo 等 |
| ```` ```mermaid ```` | `<pre class="mermaid">` + 引入 mermaid.js CDN,浏览器端渲染 |
| 其它围栏代码块 | `<pre><code class="lang-XXX">` |
| Wikilink `[[X]]` `[[X\|alias]]` `[[X#h]]` | 在本批内→可点 `<a class="wl">`;不在本批→不可点 `<span class="wl wl-broken">`,hover 显示原 target |
| Embed `![[X]]` | 兜底渲染为 chip,显示 target 名 |
| 粗体 / 斜体 / 行内 code / 链接 | 标准 `<strong>` / `<em>` / `<code>` / `<a>` |

## 用法

### 模式 A: JSON config (推荐 — 可重复执行、便于版本管理)

```bash
python3 ~/.claude/skills/obsidian-md-to-html/convert.py --config /path/to/config.json
```

`config.json` 例子 (multi 模式):

```json
{
  "site_title": "PARA 资料集",
  "output_dir": "attachments/para-html",
  "vault_root": "~/Documents/MyVault",
  "documents": [
    { "title": "PARA 结构解读", "slug": "para-structure",
      "source": "3-资源 Resources/方法论 Methodology/PARA结构解读.md" },
    { "title": "概念 · PARA",   "slug": "concept-para-llmwiki",
      "source": "3-资源 Resources/LLMWiki/wiki/concepts/概念_PARA.md" }
  ]
}
```

`config.json` 例子 (merge 模式 — 单文件输出):

```json
{
  "site_title": "PARA 完整指南",
  "output_dir": "attachments/para-html",
  "vault_root": "~/Documents/MyVault",
  "merge": true,
  "merge_filename": "para.html",
  "documents": [
    { "title": "PARA 结构解读 · 团队沟通版", "slug": "para-structure",
      "source": "3-资源 Resources/方法论 Methodology/PARA结构解读.md" },
    { "title": "概念 · PARA (LLMWiki)",      "slug": "concept-para-llmwiki",
      "source": "3-资源 Resources/LLMWiki/wiki/concepts/概念_PARA.md" }
  ]
}
```

**字段说明**:

| 字段 | 必填 | 说明 |
|---|:---:|---|
| `site_title` | ✓ | 顶部品牌 + 标题 |
| `output_dir` | ✓ | 输出目录,相对 `vault_root` 或绝对路径 |
| `vault_root` |  | 默认 `cwd`;`documents[].source` 相对路径以此为根 |
| `documents[]` | ✓ | 每项 `title`/`slug`/`source` 必填,**merge 模式下顺序即文档顺序** |
| `wikilink_map` |  | 自定义 wikilink target → 跳转目标。本批 stem 会自动填:multi → `slug.html`,merge → `#sec-slug` |
| `merge` |  | `true` 时启用合并单页模式,默认 `false` |
| `merge_filename` |  | merge 模式下的输出文件名,默认 `<site_title-slug>.html` |
| `write_css` |  | 默认 `true`。`false` 时不写 `style.css` (嵌入到外部 CMS) |
| `write_index` |  | 默认 `true`,**仅 multi 模式生效** |
| `mermaid_cdn` |  | 默认 jsdelivr,可换成本地或镜像 URL |

### 模式 B: 快速 CLI (临时一次性导出)

```bash
# multi 模式
python3 ~/.claude/skills/obsidian-md-to-html/convert.py \
  --output-dir ./out --site-title "我的导出" \
  --vault-root "/path/to/vault" \
  "rel/path/A.md" "rel/path/B.md"

# merge 模式 (单 HTML)
python3 ~/.claude/skills/obsidian-md-to-html/convert.py \
  --output-dir ./out --site-title "我的导出" --merge \
  --vault-root "/path/to/vault" \
  "rel/path/A.md" "rel/path/B.md"
```

- `slug` 自动从文件名生成 (非 ASCII 会 fallback 到 `doc-XXXX`)
- `wikilink_map` 自动填充 (multi → `slug.html`;merge → `#sec-slug`)

**附加 flag**:
- `--no-css`              不写 `style.css`
- `--no-index`            (multi 模式) 不生成 `index.html`
- `--merge`               启用合并单页模式
- `--merge-filename NAME` 指定 merge 模式输出文件名
- `--mermaid-cdn URL`     自定义 mermaid.js CDN

## Claude 该怎么用本 skill

1. **先和用户确认**:
   - 输入文件:具体哪些 .md (给路径列表,可以引导用户用 wikilink)
   - 输出位置:推荐 vault 内 `attachments/<topic>-html/`,中文用户也可放 `~/Desktop/`
   - 中文站点标题
   - 是否要 index.html / CSS / mermaid CDN
2. **写 JSON config** 到 `/tmp/<topic>-export.json` (config 也可以保留在 vault 里供下次用)
3. **跑** `python3 ~/.claude/skills/obsidian-md-to-html/convert.py --config /tmp/<topic>-export.json`
4. **报告** 输出文件清单 + 检查关键文件渲染 (callout / mermaid / wikilink 都正常)
5. **遵守 vault 写盘规则**:输出目录如果落到 `2-领域 Areas/{IP}-IP/`、`00_Team/`、其它成员目录等"默认禁止"区,**必须先向用户确认**

## 已知限制 / Trade-offs

- **mermaid 依赖 CDN**:浏览器端 JS 渲染。完全离线场景需手动改 `mermaid_cdn` 为本地文件,或预渲染 SVG
- **wikilink 跨批不可点**:不在 `documents` 列表的 wikilink target 渲染为 chip 而不是链接 (因为没有对应 .html)
- **简化版 YAML 解析**:只处理 `key: value` 和 `- value` 列表。复杂的嵌套字典 / 多行字符串可能解析不全 (不影响主文渲染)
- **不支持** 脚注、数学公式 (`$...$`)、HTML 嵌入、Dataview 代码块的查询 — Dataview 块会以普通代码块输出,不会执行
- **嵌套列表**:粗糙支持,只识别顶层 `- ` / `1. `。复杂嵌套可能会被拍平

需要这些功能时,可以扩展 `convert.py` 或换 pandoc/python-markdown。

## 文件布局

```
~/.claude/skills/obsidian-md-to-html/
├── SKILL.md              # 本文档
├── convert.py            # 转换主程序 (chmod +x)
└── assets/
    └── style.css         # 默认共享样式
```

## 历史 / 来源

本 skill 来自 2026-05-25 marx 把 vault 内 4 篇 PARA 资料导出为可分享 HTML 的需求。原产物保留在
`attachments/para-html/`,对应的 config 可作为模板。

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Obsidian Markdown → standalone HTML 转换器(无外部依赖,只用 Python 标准库)。

支持的 Obsidian / Markdown 语法
================================
- YAML frontmatter          → 顶部可折叠的元信息表 (<details class="frontmatter">)
- 标题 h1–h6
- 段落 / 水平线 / 引用
- 无序 / 有序 / 任务列表 ([ ] / [x])
- 表格 (含对齐 :---: / 转义 \\|)
- Obsidian Callout: `> [!type] title` + 续行 `>` → 带分色 box
  支持: note/tip/hint/warning/caution/important/quote/cite/example/abstract/summary/todo
- 围栏代码块 ```lang   (含 ```mermaid → 浏览器端 mermaid.js 渲染)
- 行内: **bold** *italic* `code` [text](url)
- Obsidian Wikilink: [[X]] / [[X|alias]] / [[X#heading|alias]] / ![[X]]
  可通过 wikilink_map 指定哪些 target 应该跳到具体 .html

两种输出模式
============
- multi (默认): 每个 source 一份独立 .html + 顶栏导航 + index.html
- merge       : 所有 source 合并到 **单个** .html,顶部生成 TOC,每个 source 作为一个
                section;不写 index/nav;跨 source 的 wikilink 自动改成锚点跳转

两种调用方式
============
1) JSON config 模式 (推荐,可重复执行):

   convert.py --config config.json

   config.json schema:
   {
     "site_title": "PARA 资料集",         # 顶部 brand + 标题
     "output_dir": "attachments/para-html",# 相对 vault_root 或绝对
     "vault_root": "/abs/path/to/vault",   # 可选,默认 cwd
     "documents": [
       { "title": "...", "slug": "...", "source": "rel/path/to.md" },
       ...
     ],
     "wikilink_map": { "笔记basename": "slug.html | #anchor", ... },  # 可选
     "merge": false,                       # 可选,true → 合并单页模式
     "merge_filename": "para.html",        # 可选,merge 模式下的输出文件名
     "write_css": true,                    # 可选,默认 true
     "write_index": true,                  # 可选,multi 模式才生效,默认 true
     "mermaid_cdn": "https://..."           # 可选,默认 jsdelivr
   }

2) 快速 CLI 模式 (不需要 config):

   convert.py --output-dir DIR --site-title "标题" file1.md file2.md ...
   convert.py --output-dir DIR --site-title "标题" --merge file1.md file2.md ...

   - slug 自动从文件 stem 生成
   - wikilink_map 自动用本批文件填充(笔记 basename → slug.html / #anchor)

输出
====
multi 模式:
  - <slug>.html × N
  - index.html       (可关闭)
  - style.css        (可关闭)

merge 模式:
  - <merge_filename> (默认从 site_title 生成,如 para-资料集.html)
  - style.css        (可关闭)
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path
from typing import Any


# ============================================================
# Placeholder: 在 inline 处理前临时藏起来,避免被后续正则破坏
# ============================================================

class Placeholder:
    _PAT = re.compile(r"\x00P(\d+)\x00")

    def __init__(self) -> None:
        self.store: list[str] = []

    def hold(self, text: str) -> str:
        idx = len(self.store)
        self.store.append(text)
        return f"\x00P{idx}\x00"

    def restore(self, text: str) -> str:
        # 循环替换直到收敛 — 处理嵌套 placeholder
        # (例如表格里的 [[X\|Y]]: \| 先变 placeholder, 再被 wikilink 整体 hold,
        # 外层还原后内层 placeholder 才暴露出来,需要再来一遍)
        for _ in range(16):  # 安全上限,实际嵌套深度通常 ≤3
            new_text = self._PAT.sub(
                lambda m: self.store[int(m.group(1))], text
            )
            if new_text == text:
                return text
            text = new_text
        return text


# ============================================================
# Inline renderer
# ============================================================

def render_inline(text: str, ph: Placeholder, wikilink_map: dict[str, str]) -> str:
    # 1) 行内代码 `xxx`
    text = re.sub(
        r"`([^`\n]+)`",
        lambda m: ph.hold(f"<code>{html.escape(m.group(1))}</code>"),
        text,
    )

    # 2) 转义 \| 在表格里 → 保留竖线
    text = text.replace("\\|", ph.hold("|"))

    # 3) escape 其余 HTML 特殊字符
    text = html.escape(text, quote=False)

    # 4) Embed ![[xxx]]
    def embed_repl(m: re.Match) -> str:
        target = m.group(1).strip()
        return ph.hold(
            f'<span class="embed" title="![[{html.escape(target)}]]">📎 {html.escape(target)}</span>'
        )
    text = re.sub(r"!\[\[([^\]]+)\]\]", embed_repl, text)

    # 5) Wikilink [[X]] / [[X|alias]] / [[X#h|alias]]
    def wl_repl(m: re.Match) -> str:
        body = m.group(1)
        target, alias = (body.split("|", 1) + [body])[:2] if "|" in body else (body, body)
        target, alias = target.strip(), alias.strip()
        target_base = target.split("/")[-1].split("#")[0]
        if target_base.endswith(".md"):
            target_base = target_base[:-3]
        href = wikilink_map.get(target_base)
        if href:
            return ph.hold(f'<a class="wl" href="{href}">{html.escape(alias)}</a>')
        return ph.hold(
            f'<span class="wl wl-broken" title="{html.escape(target)}">{html.escape(alias)}</span>'
        )
    text = re.sub(r"\[\[([^\]]+)\]\]", wl_repl, text)

    # 6) Markdown 链接 [text](url)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: ph.hold(
            f'<a class="ext" href="{html.escape(m.group(2))}" target="_blank" rel="noopener">{html.escape(m.group(1))}</a>'
        ),
        text,
    )

    # 7) Bold / italic
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\w)", r"<em>\1</em>", text)

    return ph.restore(text)


# ============================================================
# Frontmatter (minimal YAML)
# ============================================================

FRONTMATTER_RE = re.compile(r"^---\s*$")

def parse_frontmatter(lines: list[str]) -> tuple[dict[str, Any], list[str]]:
    if not lines or not FRONTMATTER_RE.match(lines[0]):
        return {}, lines
    end = None
    for i in range(1, len(lines)):
        if FRONTMATTER_RE.match(lines[i]):
            end = i
            break
    if end is None:
        return {}, lines
    fm_lines = lines[1:end]
    rest = lines[end + 1:]
    data: dict[str, Any] = {}
    current_key: str | None = None
    for raw in fm_lines:
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("  - ") or line.startswith("- "):
            val = line.split("- ", 1)[1].strip().strip('"').strip("'")
            if current_key is not None:
                if not isinstance(data.get(current_key), list):
                    data[current_key] = []
                data[current_key].append(val)
            continue
        m = re.match(r"^([A-Za-z_一-鿿][^:]*):\s*(.*)$", line)
        if m:
            key, val = m.group(1).strip(), m.group(2).strip()
            current_key = key
            if val == "":
                data[key] = []
            elif val.startswith("[") and val.endswith("]"):
                inner = val[1:-1].strip()
                data[key] = (
                    [x.strip().strip('"').strip("'") for x in inner.split(",")]
                    if inner else []
                )
            else:
                data[key] = val.strip('"').strip("'")
    return data, rest


def render_frontmatter(fm: dict[str, Any]) -> str:
    if not fm:
        return ""
    rows = []
    for k, v in fm.items():
        if isinstance(v, list):
            if not v:
                vs = "<em>(空)</em>"
            else:
                vs = " ".join(
                    f'<span class="tag">{html.escape(str(x))}</span>' for x in v
                )
        else:
            vs = html.escape(str(v))
        rows.append(f"<tr><th>{html.escape(str(k))}</th><td>{vs}</td></tr>")
    return (
        '<details class="frontmatter"><summary>📋 元信息 (frontmatter)</summary>'
        f'<table class="fm-table">{"".join(rows)}</table></details>'
    )


# ============================================================
# Block parsing
# ============================================================

TABLE_SEP_RE = re.compile(r"^\s*\|?(\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
HR_RE = re.compile(r"^\s*-{3,}\s*$|^\s*\*{3,}\s*$")
ULIST_RE = re.compile(r"^(\s*)([-*+])\s+(.*)$")
OLIST_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
TASK_RE = re.compile(r"^\[([ xX])\]\s+(.*)$")
FENCE_RE = re.compile(r"^```(.*)$")
QUOTE_RE = re.compile(r"^>\s?(.*)$")
CALLOUT_HEAD_RE = re.compile(r"^\[!(?P<type>[a-zA-Z]+)\]\s*(?P<title>.*)$")


def parse_table(table_lines: list[str], ph: Placeholder, wlmap: dict[str, str]) -> str:
    def split_row(s: str) -> list[str]:
        s = s.strip()
        if s.startswith("|"):
            s = s[1:]
        if s.endswith("|"):
            s = s[:-1]
        s = s.replace("\\|", "\x00BAR\x00")
        return [c.strip().replace("\x00BAR\x00", "\\|") for c in s.split("|")]

    header = split_row(table_lines[0])
    sep_cells = split_row(table_lines[1])
    aligns: list[str | None] = []
    for c in sep_cells:
        c = c.strip()
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        elif c.startswith(":"):
            aligns.append("left")
        else:
            aligns.append(None)
    while len(aligns) < len(header):
        aligns.append(None)

    out = ['<table class="md-table">', "<thead><tr>"]
    for i, h in enumerate(header):
        st = f' style="text-align:{aligns[i]}"' if i < len(aligns) and aligns[i] else ""
        out.append(f"<th{st}>{render_inline(h, ph, wlmap)}</th>")
    out.append("</tr></thead><tbody>")
    for row in table_lines[2:]:
        if not row.strip():
            continue
        cells = split_row(row)
        out.append("<tr>")
        for i, c in enumerate(cells):
            st = f' style="text-align:{aligns[i]}"' if i < len(aligns) and aligns[i] else ""
            out.append(f"<td{st}>{render_inline(c, ph, wlmap)}</td>")
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out)


def render_list_item(text: str, ph: Placeholder, wlmap: dict[str, str]) -> str:
    tm = TASK_RE.match(text)
    if tm:
        checked = tm.group(1).lower() == "x"
        inner = render_inline(tm.group(2), ph, wlmap)
        box = (
            '<input type="checkbox" disabled checked> '
            if checked else '<input type="checkbox" disabled> '
        )
        return f'<li class="task">{box}{inner}</li>'
    return f"<li>{render_inline(text, ph, wlmap)}</li>"


def parse_blocks(
    lines: list[str],
    ph: Placeholder,
    wlmap: dict[str, str],
    *,
    as_list: bool = False,
) -> "str | list[str]":
    """渲染 markdown 行到 HTML。

    返回:
      - as_list=False (默认): 完整 HTML 字符串 (各 block 用 \\n 连接)
      - as_list=True:         block 列表 (用于 reveal skill 按 H1/H2 切 slide)
    """
    out: list[str] = []
    i, n = 0, len(lines)
    para_buf: list[str] = []

    def flush_paragraph() -> None:
        nonlocal para_buf
        if not para_buf:
            return
        joined = " ".join(s.strip() for s in para_buf if s.strip())
        if joined:
            out.append(f"<p>{render_inline(joined, ph, wlmap)}</p>")
        para_buf = []

    while i < n:
        line = lines[i].rstrip("\n")

        # 围栏代码块
        fm = FENCE_RE.match(line)
        if fm:
            flush_paragraph()
            lang = fm.group(1).strip()
            j = i + 1
            code_lines: list[str] = []
            while j < n and not FENCE_RE.match(lines[j].rstrip("\n")):
                code_lines.append(lines[j].rstrip("\n"))
                j += 1
            code_text = "\n".join(code_lines)
            if lang.lower() == "mermaid":
                out.append(f'<pre class="mermaid">{html.escape(code_text)}</pre>')
            else:
                cls = f' class="lang-{html.escape(lang)}"' if lang else ""
                out.append(f"<pre><code{cls}>{html.escape(code_text)}</code></pre>")
            i = j + 1
            continue

        # 水平线
        if HR_RE.match(line):
            flush_paragraph()
            out.append("<hr>")
            i += 1
            continue

        # 标题
        hm = HEADING_RE.match(line)
        if hm:
            flush_paragraph()
            level = len(hm.group(1))
            heading_text = hm.group(2).strip()
            anchor = re.sub(r"[^\w一-鿿-]+", "-", heading_text).strip("-")
            out.append(f'<h{level} id="{anchor}">{render_inline(heading_text, ph, wlmap)}</h{level}>')
            i += 1
            continue

        # 表格
        if "|" in line and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].rstrip("\n")):
            flush_paragraph()
            tbl = [line, lines[i + 1].rstrip("\n")]
            j = i + 2
            while j < n and "|" in lines[j] and lines[j].strip():
                tbl.append(lines[j].rstrip("\n"))
                j += 1
            out.append(parse_table(tbl, ph, wlmap))
            i = j
            continue

        # Blockquote / Callout
        if line.startswith(">"):
            flush_paragraph()
            quote_lines: list[str] = []
            j = i
            while j < n and (lines[j].rstrip("\n").startswith(">") or lines[j].strip() == ""):
                if lines[j].strip() == "":
                    if quote_lines and quote_lines[-1] != "":
                        quote_lines.append("")
                    j += 1
                    if j < n and not lines[j].rstrip("\n").startswith(">"):
                        break
                    continue
                qline = lines[j].rstrip("\n")
                m = QUOTE_RE.match(qline)
                quote_lines.append(m.group(1) if m else qline)
                j += 1
            while quote_lines and quote_lines[-1] == "":
                quote_lines.pop()

            co_match = (
                CALLOUT_HEAD_RE.match(quote_lines[0]) if quote_lines else None
            )
            if co_match:
                ctype = co_match.group("type").lower()
                ctitle = co_match.group("title").strip()
                body_html = parse_blocks(quote_lines[1:], ph, wlmap)
                title_html = (
                    render_inline(ctitle, ph, wlmap)
                    if ctitle
                    else f'<span class="callout-default-title">{html.escape(ctype.upper())}</span>'
                )
                out.append(
                    f'<div class="callout callout-{ctype}">'
                    f'<div class="callout-title"><span class="callout-icon"></span>'
                    f"{title_html}</div>"
                    f'<div class="callout-body">{body_html}</div></div>'
                )
            else:
                inner_html = parse_blocks(quote_lines, ph, wlmap)
                out.append(f"<blockquote>{inner_html}</blockquote>")
            i = j
            continue

        # 列表
        um, om = ULIST_RE.match(line), OLIST_RE.match(line)
        if um or om:
            flush_paragraph()
            ordered = om is not None
            items: list[str] = []
            j = i
            while j < n:
                cur = lines[j].rstrip("\n")
                m2 = OLIST_RE.match(cur) if ordered else ULIST_RE.match(cur)
                if not m2:
                    if not cur.strip():
                        j += 1
                        continue
                    break
                items.append(render_list_item(m2.group(3), ph, wlmap))
                j += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            i = j
            continue

        # 空行
        if line.strip() == "":
            flush_paragraph()
            i += 1
            continue

        # 段落累积
        para_buf.append(line)
        i += 1

    flush_paragraph()
    if as_list:
        return out
    return "\n".join(out)


# ============================================================
# Page wrapping
# ============================================================

DEFAULT_MERMAID_CDN = "https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"


def wrap_html(
    title: str,
    body_html: str,
    fm_html: str,
    current_slug: str,
    site_title: str,
    documents: list[dict[str, str]],
    mermaid_cdn: str,
) -> str:
    title_esc = html.escape(title)
    site_esc = html.escape(site_title)
    nav_items = []
    for d in documents:
        s, t = d["slug"], d["title"]
        cls = ' class="active"' if s == current_slug else ""
        nav_items.append(f'<li{cls}><a href="{s}.html">{html.escape(t)}</a></li>')
    nav = "<ul>" + "".join(nav_items) + "</ul>"
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_esc}</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="topbar">
  <div class="brand"><a href="index.html">📚 {site_esc}</a></div>
  <nav class="topnav">{nav}</nav>
</header>
<main class="content">
<h1 class="doc-title">{title_esc}</h1>
{fm_html}
{body_html}
</main>
<footer>
  <p>源:Obsidian Vault · 自动生成 · 仅供阅读 / 打印 / 分享</p>
</footer>
<script src="{html.escape(mermaid_cdn)}"></script>
<script>
  if (window.mermaid) {{
    mermaid.initialize({{ startOnLoad: true, theme: 'default', securityLevel: 'loose' }});
  }}
</script>
</body>
</html>
"""


def render_index(
    site_title: str,
    documents: list[dict[str, str]],
    mermaid_cdn: str,
) -> str:
    items = []
    for d in documents:
        items.append(
            f'<li><a href="{d["slug"]}.html"><strong>{html.escape(d["title"])}</strong>'
            f'<br><small>{html.escape(d.get("source", ""))}</small></a></li>'
        )
    body = (
        f'<h2>{html.escape(site_title)}</h2>'
        '<p>从 Obsidian vault 抽取的资料,转成可打印 / 可分享的 HTML。</p>'
        f'<ul class="index-list">{"".join(items)}</ul>'
        '<hr>'
        '<p><small>所有 wikilink 在 HTML 里以淡色 chip 显示。'
        '本批内的 wikilink 已配置成可点跳转;其他 wikilink 由于目标不在导出范围,'
        '渲染为不可点的 chip 并保留原 target 提示。Mermaid 图由浏览器端 mermaid.js 渲染。</small></p>'
    )
    return wrap_html(
        title=f"{site_title} · 导航",
        body_html=body,
        fm_html="",
        current_slug="__index__",
        site_title=site_title,
        documents=documents,
        mermaid_cdn=mermaid_cdn,
    )


def render_merged_html(
    site_title: str,
    sections: list[dict[str, str]],
    mermaid_cdn: str,
) -> str:
    """所有 source 合并到单页 HTML; 顶部 TOC + 每个 source 一个 <section>。"""
    site_esc = html.escape(site_title)

    toc_items = "".join(
        f'<li><a href="#sec-{s["slug"]}">{html.escape(s["title"])}</a></li>'
        for s in sections
    )
    toc = (
        '<nav class="toc" aria-label="目录">'
        '<div class="toc-head">📑 目录</div>'
        f'<ol class="toc-list">{toc_items}</ol>'
        '</nav>'
    )

    section_blocks = []
    for i, s in enumerate(sections):
        section_blocks.append(
            f'<section class="doc-section" id="sec-{s["slug"]}">'
            '<header class="section-head">'
            f'<div class="section-index">{i + 1:02d} / {len(sections):02d}</div>'
            f'<h2 class="section-title">{html.escape(s["title"])}</h2>'
            f'<p class="section-source">📄 <code>{html.escape(s.get("source", ""))}</code></p>'
            '</header>'
            f'{s["fm_html"]}'
            f'{s["body"]}'
            '<p class="back-to-top"><a href="#top">↑ 回顶</a></p>'
            '</section>'
        )
    sections_html = "".join(section_blocks)

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{site_esc}</title>
<link rel="stylesheet" href="style.css">
</head>
<body id="top">
<header class="topbar topbar-merged">
  <div class="brand">📚 {site_esc}</div>
</header>
<main class="content content-merged">
<h1 class="doc-title">{site_esc}</h1>
{toc}
{sections_html}
</main>
<footer>
  <p>源:Obsidian Vault · 自动生成 · 仅供阅读 / 打印 / 分享</p>
</footer>
<script src="{html.escape(mermaid_cdn)}"></script>
<script>
  if (window.mermaid) {{
    mermaid.initialize({{ startOnLoad: true, theme: 'default', securityLevel: 'loose' }});
  }}
</script>
</body>
</html>
"""


# ============================================================
# Slug helper (for quick CLI mode)
# ============================================================

def slugify(name: str) -> str:
    """ASCII slug; 若全是非 ASCII,fallback 到 base64-ish 摘要避免冲突。"""
    s = unicodedata.normalize("NFKD", name)
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    s = re.sub(r"[\s_-]+", "-", s).strip("-").lower()
    if not s or all(ord(c) > 127 for c in s):
        # 全非 ASCII 时,用一个简化方案: 取前几个字符的 ord
        s = "doc-" + "".join(f"{ord(c):x}" for c in name[:6])
    return s or "doc"


# ============================================================
# Main
# ============================================================

def load_config_from_cli(argv: list[str]) -> dict[str, Any]:
    p = argparse.ArgumentParser(
        description="Obsidian Markdown → 静态 HTML (无外部依赖)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "示例:\n"
            "  # JSON 模式 (multi 或 merge 由 config 决定)\n"
            "  convert.py --config para.json\n\n"
            "  # 快速 multi 模式\n"
            "  convert.py --output-dir out --site-title 'PARA' a.md b.md\n\n"
            "  # 快速 merge 模式 (合并单页)\n"
            "  convert.py --output-dir out --site-title 'PARA' --merge a.md b.md\n"
        ),
    )
    p.add_argument("--config", help="JSON 配置文件路径")
    p.add_argument("--output-dir", help="HTML 输出目录")
    p.add_argument("--site-title", default="Obsidian Notes", help="导航/品牌标题")
    p.add_argument("--vault-root", help="vault 根目录 (默认 cwd)")
    p.add_argument("--no-css", action="store_true", help="不写 style.css")
    p.add_argument("--no-index", action="store_true", help="(multi 模式) 不生成 index.html")
    p.add_argument("--merge", action="store_true", help="合并所有 source 到单个 HTML")
    p.add_argument("--merge-filename", help="merge 模式下的输出文件名 (默认从 site_title 生成)")
    p.add_argument("--mermaid-cdn", default=DEFAULT_MERMAID_CDN, help="mermaid.js CDN")
    p.add_argument("inputs", nargs="*", help="源 .md 路径列表 (快速模式用)")
    args = p.parse_args(argv)

    if args.config:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
        cfg.setdefault("write_css", not args.no_css)
        cfg.setdefault("write_index", not args.no_index)
        cfg.setdefault("mermaid_cdn", args.mermaid_cdn)
        # CLI flag 优先覆盖 (仅当 user 显式传了 --merge / --merge-filename 时)
        if args.merge:
            cfg["merge"] = True
        if args.merge_filename:
            cfg["merge_filename"] = args.merge_filename
        return cfg

    if not args.inputs or not args.output_dir:
        p.error("必须提供 --config,或者同时提供 --output-dir + 至少一个 .md 文件")

    documents = []
    wikilink_map = {}
    for path in args.inputs:
        pth = Path(path)
        stem = pth.stem
        slug = slugify(stem)
        documents.append({"title": stem, "slug": slug, "source": str(pth)})
        wikilink_map[stem] = f"#sec-{slug}" if args.merge else f"{slug}.html"

    return {
        "site_title": args.site_title,
        "output_dir": args.output_dir,
        "vault_root": args.vault_root or "",
        "documents": documents,
        "wikilink_map": wikilink_map,
        "merge": args.merge,
        "merge_filename": args.merge_filename,
        "write_css": not args.no_css,
        "write_index": not args.no_index,
        "mermaid_cdn": args.mermaid_cdn,
    }


def convert(cfg: dict[str, Any]) -> int:
    documents = cfg["documents"]
    site_title = cfg.get("site_title", "Obsidian Notes")
    wikilink_map = dict(cfg.get("wikilink_map") or {})
    mermaid_cdn = cfg.get("mermaid_cdn", DEFAULT_MERMAID_CDN)
    vault_root = Path(cfg.get("vault_root") or Path.cwd())
    out_dir = Path(cfg["output_dir"])
    if not out_dir.is_absolute():
        out_dir = vault_root / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    merge = bool(cfg.get("merge", False))

    # 自动补全 wikilink_map: 本批文件 stem → 内部跳转
    # - multi 模式: stem → slug.html
    # - merge 模式: stem → #sec-{slug}
    for d in documents:
        src = Path(d["source"])
        stem = src.stem
        default_href = f"#sec-{d['slug']}" if merge else f"{d['slug']}.html"
        wikilink_map.setdefault(stem, default_href)

    # 写 CSS (从 skill 自带 assets/style.css 拷过去,如果用户没禁用)
    if cfg.get("write_css", True):
        skill_dir = Path(__file__).resolve().parent
        css_src = skill_dir / "assets" / "style.css"
        css_dst = out_dir / "style.css"
        if css_src.exists():
            shutil.copyfile(css_src, css_dst)
        else:
            print(f"[warn] {css_src} 不存在,跳过 CSS 拷贝", file=sys.stderr)

    # 先把每篇解析成 (body, fm_html),merge / multi 都要用
    rendered: list[dict[str, str]] = []
    for d in documents:
        src_path = Path(d["source"])
        if not src_path.is_absolute():
            src_path = vault_root / src_path
        if not src_path.exists():
            print(f"[error] 源文件不存在: {src_path}", file=sys.stderr)
            return 2
        raw = src_path.read_text(encoding="utf-8")
        lines = raw.split("\n")
        fm, rest = parse_frontmatter(lines)
        ph = Placeholder()
        body = parse_blocks(rest, ph, wikilink_map)
        rendered.append(
            {
                "title": d["title"],
                "slug": d["slug"],
                "source": d["source"],
                "fm_html": render_frontmatter(fm),
                "body": body,
            }
        )

    if merge:
        merge_filename = cfg.get("merge_filename") or f"{slugify(site_title)}.html"
        if not merge_filename.endswith(".html"):
            merge_filename += ".html"
        html_out = render_merged_html(site_title, rendered, mermaid_cdn)
        (out_dir / merge_filename).write_text(html_out, encoding="utf-8")
        for s in rendered:
            print(f"✓ section #sec-{s['slug']}  ← {s['source']}")
        print(f"✓ {merge_filename}")
        print(f"\n输出位置: {out_dir / merge_filename}")
        return 0

    # multi 模式
    for s in rendered:
        html_out = wrap_html(
            title=s["title"],
            body_html=s["body"],
            fm_html=s["fm_html"],
            current_slug=s["slug"],
            site_title=site_title,
            documents=documents,
            mermaid_cdn=mermaid_cdn,
        )
        (out_dir / f"{s['slug']}.html").write_text(html_out, encoding="utf-8")
        print(f"✓ {s['slug']}.html  ← {s['source']}")

    if cfg.get("write_index", True):
        idx_html = render_index(site_title, documents, mermaid_cdn)
        (out_dir / "index.html").write_text(idx_html, encoding="utf-8")
        print("✓ index.html")

    print(f"\n输出位置: {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(convert(load_config_from_cli(sys.argv[1:])))

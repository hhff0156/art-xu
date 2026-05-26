#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""obsidian-md-to-revealjs · 把 Obsidian Markdown 转成单文件 reveal.js 演讲稿。

设计要点
========
- **依赖姊妹 skill obsidian-md-to-html**: 复用 parse_frontmatter / parse_blocks /
  render_inline / Placeholder / slugify。两 skill 共享 parser,parser 升级时
  两个输出都受益,不复制代码。
- **单文件输出**: 一个 `.reveal.js.html`,内联 theme.css,reveal.js 和 mermaid
  走 CDN。可直接双击在浏览器打开。
- **slide 切分**: 每个 H1/H2 标题开新 slide。多 source 模式下,deck 先有一张
  总封面,每个 source 内部先有一张 section-cover 再切内容 slides。

两种调用形式
============

1) 单 source (向后兼容 SKILL.md 原 design):

   convert.py --source path/to.md --output path/to.reveal.js.html [--title "..."] \\
              [--vault-root ...]

2) 多 source (JSON config):

   convert.py --config deck.json

   {
     "site_title": "PARA 完整指南",
     "output":     "attachments/para-html/para.reveal.js.html",
     "vault_root": "/abs/path/to/vault",
     "documents": [
       { "title": "...", "slug": "...", "source": "rel/path/A.md" },
       ...
     ],
     "wikilink_map":  { "A的basename": "#/sec-a", ... },     // 可选,自动填充
     "reveal_init":   { "transition": "slide", ... },         // 可选
     "mermaid_cdn":   "https://...",                           // 可选
     "reveal_js_cdn": "https://...",                           // 可选
     "reveal_css_cdn":"https://...",                           // 可选
     "reveal_reset_cdn":"https://..."                          // 可选
   }
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any


# ============================================================
# Load sister skill: obsidian-md-to-html (for parser reuse)
# ============================================================

SISTER_SKILL_PATH = Path.home() / ".claude" / "skills" / "obsidian-md-to-html" / "convert.py"


def _load_sister_parser():
    if not SISTER_SKILL_PATH.exists():
        sys.exit(
            f"[error] 缺失姊妹 skill: {SISTER_SKILL_PATH}\n"
            "本 skill 依赖 obsidian-md-to-html 的 parser,请先安装/恢复它。"
        )
    spec = importlib.util.spec_from_file_location("md_to_html_parser", str(SISTER_SKILL_PATH))
    if spec is None or spec.loader is None:
        sys.exit(f"[error] 无法 import 姊妹 skill: {SISTER_SKILL_PATH}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for fn in ("Placeholder", "parse_frontmatter", "parse_blocks", "render_inline",
               "slugify", "render_frontmatter"):
        if not hasattr(mod, fn):
            sys.exit(f"[error] 姊妹 skill 缺失 {fn}() — 版本不兼容?")
    return mod


md = _load_sister_parser()


# ============================================================
# Defaults
# ============================================================

DEFAULT_REVEAL_VERSION = "4.6.0"
DEFAULT_REVEAL_JS_CDN = f"https://cdn.jsdelivr.net/npm/reveal.js@{DEFAULT_REVEAL_VERSION}/dist/reveal.js"
DEFAULT_REVEAL_CSS_CDN = f"https://cdn.jsdelivr.net/npm/reveal.js@{DEFAULT_REVEAL_VERSION}/dist/reveal.css"
DEFAULT_REVEAL_RESET_CDN = f"https://cdn.jsdelivr.net/npm/reveal.js@{DEFAULT_REVEAL_VERSION}/dist/reset.css"
DEFAULT_MERMAID_CDN = "https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"

DEFAULT_REVEAL_INIT = {
    "hash": True,
    "slideNumber": "c/t",
    "controls": True,
    "progress": True,
    "center": False,
    "transition": "slide",
    "transitionSpeed": "default",
    "width": 1280,
    "height": 800,
    "margin": 0.04,
    "minScale": 0.2,
    "maxScale": 2.0,
    "keyboard": True,
    "overview": True,
    "touch": True,
}


# ============================================================
# Slide splitting
# ============================================================

H1_BLOCK_RE = re.compile(r"^<h1\b")
H2_BLOCK_RE = re.compile(r"^<h2\b")


def split_blocks_into_slides(blocks: list[str]) -> list[list[str]]:
    """按 H1 / H2 切 slide;每个 H1/H2 与其后内容归为一张 slide。

    返回的第一组可能只包含 H1/H2 之前的内容 (frontmatter 折叠 / 开篇 callout 等),
    作为 section cover slide 的内容。"""
    slides: list[list[str]] = []
    current: list[str] = []
    for b in blocks:
        if H1_BLOCK_RE.match(b) or H2_BLOCK_RE.match(b):
            if current:
                slides.append(current)
            current = [b]
        else:
            current.append(b)
    if current:
        slides.append(current)
    return slides


# ============================================================
# Slide rendering
# ============================================================

def _esc(s: str) -> str:
    return html.escape(s, quote=True)


def render_deck_cover(site_title: str, documents: list[dict[str, str]]) -> str:
    """Deck 总封面 slide。多 source 才使用。"""
    n = len(documents)
    meta = [f"SECTIONS · {n}", "DECK · REVEAL.JS"]
    meta_html = '<div class="meta-row">' + "".join(
        f"<span>{_esc(m)}</span>" for m in meta
    ) + "</div>"
    return (
        '<section class="deck-cover">'
        '<div class="eyebrow">— PRESENTATION DECK —</div>'
        f'<h1>{_esc(site_title)}</h1>'
        '<div class="divider"></div>'
        '<p class="subtitle">演讲稿 · 翻页阅读 · 按 ESC 看缩略图 · 按 F 进入全屏 · 按 ? 看快捷键</p>'
        f'{meta_html}'
        '</section>'
    )


def render_source_cover(
    document: dict[str, str],
    fm_html: str,
    leading_blocks: list[str],
    idx: int,
    total: int,
    show_section_chip: bool,
) -> str:
    """每个 source 的入口 slide。

    含 source title + frontmatter 折叠 + (可选)leading blocks (frontmatter 后、
    第一个 H1/H2 前的内容,例如开篇 callout)。"""
    page = f"{idx:02d} / {total:02d} · SECTION" if total > 1 else "COVER"
    chip_html = (
        f'<div class="section-chip">— {_esc(document["title"])} —</div>'
        if show_section_chip else ""
    )
    src = document.get("source", "")
    src_html = f'<div class="src-path">📄 {_esc(src)}</div>' if src else ""
    leading_html = "".join(leading_blocks)
    return (
        f'<section class="source-cover" id="sec-{_esc(document["slug"])}">'
        f'<div class="page-badge">{_esc(page)}</div>'
        f'{chip_html}'
        f'<h2>{_esc(document["title"])}</h2>'
        f'{src_html}'
        f'{fm_html}'
        f'{leading_html}'
        '</section>'
    )


def render_content_slide(
    document: dict[str, str],
    slide_blocks: list[str],
    section_idx: int,
    section_total: int,
) -> str:
    """每个 H1/H2 后的内容渲染成一张 content slide。"""
    chip_html = f'<div class="section-chip">— {_esc(document["title"])} —</div>'
    if section_total > 0:
        badge = f"{section_idx:02d} / {section_total:02d} · {_esc(document['slug'])}"
    else:
        badge = ""
    badge_html = f'<div class="page-badge">{badge}</div>' if badge else ""
    body = "".join(slide_blocks)
    return (
        f'<section class="content-slide scrollable" data-source-slug="{_esc(document["slug"])}">'
        f'{badge_html}'
        f'{chip_html}'
        f'{body}'
        '</section>'
    )


# ============================================================
# Page wrap
# ============================================================

def _load_theme_css() -> str:
    css_path = Path(__file__).resolve().parent / "assets" / "theme.css"
    if not css_path.exists():
        print(f"[warn] theme.css 不存在: {css_path}", file=sys.stderr)
        return ""
    return css_path.read_text(encoding="utf-8")


def wrap_reveal_html(
    site_title: str,
    slides_html: list[str],
    inline_css: str,
    reveal_init: dict[str, Any],
    reveal_js_cdn: str,
    reveal_css_cdn: str,
    reveal_reset_cdn: str,
    mermaid_cdn: str,
) -> str:
    slides_joined = "\n".join(slides_html)
    init_json = json.dumps(reveal_init, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{_esc(site_title)}</title>
<link rel="stylesheet" href="{_esc(reveal_reset_cdn)}">
<link rel="stylesheet" href="{_esc(reveal_css_cdn)}">
<style>
{inline_css}
</style>
</head>
<body>
<div class="reveal">
  <div class="slides">
{slides_joined}
  </div>
</div>
<script src="{_esc(reveal_js_cdn)}"></script>
<script src="{_esc(mermaid_cdn)}"></script>
<script>
  Reveal.initialize({init_json});

  if (window.mermaid) {{
    mermaid.initialize({{
      startOnLoad: false,
      theme: 'default',
      securityLevel: 'loose',
      fontFamily: '-apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif',
      flowchart: {{ useMaxWidth: true, htmlLabels: true, curve: 'basis' }}
    }});
    const renderMermaid = (root) => {{
      const scope = root || document;
      const nodes = scope.querySelectorAll('pre.mermaid:not([data-processed])');
      if (!nodes.length) return;
      try {{ mermaid.run({{ nodes: Array.from(nodes) }}); }}
      catch (e) {{ console.warn('mermaid render skipped:', e); }}
    }};
    Reveal.on('ready', () => renderMermaid());
    Reveal.on('slidechanged', e => renderMermaid(e.currentSlide));
  }}
</script>
</body>
</html>
"""


# ============================================================
# Config loading (CLI + JSON)
# ============================================================

def load_config_from_cli(argv: list[str]) -> dict[str, Any]:
    p = argparse.ArgumentParser(
        description="Obsidian Markdown → reveal.js 演讲稿 (单文件)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "示例:\n"
            "  # 单 source\n"
            "  convert.py --source A.md --output A.reveal.js.html\n\n"
            "  # 多 source JSON config\n"
            "  convert.py --config deck.json\n"
        ),
    )
    p.add_argument("--config", help="JSON 配置文件路径 (多 source 用)")
    p.add_argument("--source", help="单 source 模式: 输入 .md 路径")
    p.add_argument("--output", help="输出 .reveal.js.html 文件路径")
    p.add_argument("--title", help="单 source 模式的标题 (默认从文件名/frontmatter 推断)")
    p.add_argument("--vault-root", help="vault 根目录 (默认 cwd)")
    p.add_argument("--reveal-js-cdn", default=DEFAULT_REVEAL_JS_CDN, help="reveal.js JS CDN")
    p.add_argument("--reveal-css-cdn", default=DEFAULT_REVEAL_CSS_CDN, help="reveal.js CSS CDN")
    p.add_argument("--reveal-reset-cdn", default=DEFAULT_REVEAL_RESET_CDN, help="reveal.js reset.css CDN")
    p.add_argument("--mermaid-cdn", default=DEFAULT_MERMAID_CDN, help="mermaid.js CDN")
    args = p.parse_args(argv)

    if args.config:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    else:
        if not args.source or not args.output:
            p.error("必须给 --config,或者同时给 --source + --output")
        cfg = {
            "source": args.source,
            "output": args.output,
            "title": args.title,
            "vault_root": args.vault_root or "",
        }

    # CLI overrides
    if args.vault_root and not cfg.get("vault_root"):
        cfg["vault_root"] = args.vault_root
    cfg.setdefault("reveal_js_cdn", args.reveal_js_cdn)
    cfg.setdefault("reveal_css_cdn", args.reveal_css_cdn)
    cfg.setdefault("reveal_reset_cdn", args.reveal_reset_cdn)
    cfg.setdefault("mermaid_cdn", args.mermaid_cdn)
    return cfg


# ============================================================
# Normalize sources
# ============================================================

def _normalize_documents(cfg: dict[str, Any]) -> list[dict[str, str]]:
    """统一两种输入: 单 source / 多 source documents."""
    if cfg.get("documents"):
        out = []
        for d in cfg["documents"]:
            if "source" not in d:
                sys.exit("[error] documents[] 每项必须含 'source'")
            stem = Path(d["source"]).stem
            out.append({
                "title": d.get("title") or stem,
                "slug": d.get("slug") or md.slugify(stem),
                "source": d["source"],
            })
        return out

    src = cfg.get("source")
    if not src:
        sys.exit("[error] config 必须含 'documents' 或 'source'")
    stem = Path(src).stem
    return [{
        "title": cfg.get("title") or stem,
        "slug": md.slugify(stem),
        "source": src,
    }]


# ============================================================
# Main convert
# ============================================================

def convert(cfg: dict[str, Any]) -> int:
    documents = _normalize_documents(cfg)
    site_title = (
        cfg.get("site_title")
        or cfg.get("title")
        or (documents[0]["title"] if len(documents) == 1 else "Untitled Deck")
    )

    vault_root = Path(cfg.get("vault_root") or Path.cwd())
    output = Path(cfg["output"])
    if not output.is_absolute():
        output = vault_root / output
    output.parent.mkdir(parents=True, exist_ok=True)

    # wikilink_map: 自动填本批 stem → #/sec-{slug}
    wikilink_map = dict(cfg.get("wikilink_map") or {})
    for d in documents:
        wikilink_map.setdefault(Path(d["source"]).stem, f"#/sec-{d['slug']}")

    # Reveal init: 默认 + cfg.reveal_init 合并
    reveal_init = dict(DEFAULT_REVEAL_INIT)
    reveal_init.update(cfg.get("reveal_init") or {})

    all_slides: list[str] = []
    multi_source = len(documents) > 1
    if multi_source:
        all_slides.append(render_deck_cover(site_title, documents))

    for i, d in enumerate(documents):
        src_path = Path(d["source"])
        if not src_path.is_absolute():
            src_path = vault_root / src_path
        if not src_path.exists():
            print(f"[error] source 不存在: {src_path}", file=sys.stderr)
            return 2

        raw = src_path.read_text(encoding="utf-8")
        lines = raw.split("\n")
        fm, rest = md.parse_frontmatter(lines)
        ph = md.Placeholder()
        blocks = md.parse_blocks(rest, ph, wikilink_map, as_list=True)
        fm_html = md.render_frontmatter(fm)

        slides = split_blocks_into_slides(blocks)
        leading_blocks = slides[0] if slides else []
        content_slides = slides[1:] if slides else []

        all_slides.append(render_source_cover(
            document=d,
            fm_html=fm_html,
            leading_blocks=leading_blocks,
            idx=i + 1,
            total=len(documents),
            show_section_chip=multi_source,
        ))

        section_total = len(content_slides)
        for j, sb in enumerate(content_slides):
            all_slides.append(render_content_slide(
                document=d,
                slide_blocks=sb,
                section_idx=j + 1,
                section_total=section_total,
            ))

        print(
            f"✓ {d['source']}  → 1 cover + {section_total} content "
            f"= {1 + section_total} slides"
        )

    inline_css = _load_theme_css()
    html_out = wrap_reveal_html(
        site_title=site_title,
        slides_html=all_slides,
        inline_css=inline_css,
        reveal_init=reveal_init,
        reveal_js_cdn=cfg["reveal_js_cdn"],
        reveal_css_cdn=cfg["reveal_css_cdn"],
        reveal_reset_cdn=cfg["reveal_reset_cdn"],
        mermaid_cdn=cfg["mermaid_cdn"],
    )
    output.write_text(html_out, encoding="utf-8")
    print(f"\n✓ {output.name}  ({len(all_slides)} slides total)")
    print(f"输出位置: {output}")
    return 0


if __name__ == "__main__":
    sys.exit(convert(load_config_from_cli(sys.argv[1:])))

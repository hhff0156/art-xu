---
created: 2026-05-25
tags: [para, html-export, 入口]
aliases: [PARA 完整指南入口, para-html]
---

# 📚 PARA 完整指南 · 入口

合并 4 篇 PARA 资料为**单页 HTML**,可在浏览器中阅读、打印、分享。

> [!tip] 一键打开 · 两个版本任选
> 📖 **阅读版(滚动单页)**: [在浏览器中打开 para.html](file:///Users/marx13738460375/Documents/Obsidian%20Vault/attachments/para-html/para.html)
>
> 🎬 **演讲版(reveal.js 幻灯片)**: [在浏览器中打开 para.reveal.js.html](file:///Users/marx13738460375/Documents/Obsidian%20Vault/attachments/para-html/para.reveal.js.html)
>
> 点击链接 → Obsidian 会调用系统默认浏览器。
> 演讲版操作:**← →** 翻页 · **ESC** 看缩略图 · **F** 全屏 · **?** 看所有快捷键 · 浏览器打印 → PDF。

---

## 收录内容(按顺序)

1. **[[3-资源 Resources/方法论 Methodology/PARA结构解读|PARA 结构解读 · 团队沟通版]]** — 主体
2. [[3-资源 Resources/LLMWiki/wiki/concepts/概念_PARA|概念 · PARA (LLMWiki schema 正版)]]
3. [[3-资源 Resources/AI Digest wiki/概念/概念_PARA|概念 · PARA (AI Digest 反链聚合页)]]
4. [[3-资源 Resources/平台层-lessons-全局/平台-档-2026-LES-DAN PARA 重构 dangling references|LES-DAN · PARA 重构 dangling references]]

---

## 重新生成

源 .md 更新后,在 vault 根目录跑相应命令:

```bash
cd "/Users/marx13738460375/Documents/Obsidian Vault"

# 阅读版 (merge 模式,产物 para.html)
python3 ~/.claude/skills/obsidian-md-to-html/convert.py \
  --config attachments/para-html/_config.json

# 演讲版 (reveal.js 模式,产物 para.reveal.js.html)
python3 ~/.claude/skills/obsidian-md-to-revealjs/convert.py \
  --config attachments/para-html/_config-reveal.json
```

或者直接对 Claudian 说 **"重新生成 PARA HTML"** 或 **"重新生成 PARA 演讲版"**。

如果要加入 / 删除文档,改 [[_config.json]] / [[_config-reveal.json]] 的 `documents[]` 即可(两个 config 应保持文档列表同步)。

---

## 文件清单

| 文件 | 大小 | 作用 |
|---|---|---|
| `para.html` | ~42 KB | **阅读版** 渲染产物(merge 模式,滚动单页) |
| `para.reveal.js.html` | ~62 KB | **演讲版** 渲染产物(reveal.js,每个 H2 独立 slide) |
| `style.css` | ~12 KB | 阅读版的共享样式(reveal 版的样式已内联,不需要外部 CSS) |
| `_config.json` | ~1.6 KB | 阅读版重生成配置 |
| `_config-reveal.json` | ~1.7 KB | 演讲版重生成配置 |
| `README.md` | — | 本文,入口页 |

---

## 关联 Skills (系统级,不在 vault 内)

- `~/.claude/skills/obsidian-md-to-html/SKILL.md` — 阅读版生成器(multi / merge)
- `~/.claude/skills/obsidian-md-to-revealjs/SKILL.md` — 演讲版生成器(reveal.js,依赖前者的 parser)

## 触发方式

- "把 X / Y / Z 合并成单页 HTML" → 自动 obsidian-md-to-html merge 模式
- "做成演讲版 / slide deck / 演示文稿 / 每个 section 独立的幻灯片" → 自动 obsidian-md-to-revealjs

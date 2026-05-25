---
created: 2026-05-25
tags: [para, html-export, 入口]
aliases: [PARA 完整指南入口, para-html]
---

# 📚 PARA 完整指南 · 入口

合并 4 篇 PARA 资料为**单页 HTML**,可在浏览器中阅读、打印、分享。

> [!tip] 一键打开
> 👉 **[在浏览器中打开 para.html](file:///Users/marx13738460375/Documents/Obsidian%20Vault/attachments/para-html/para.html)**
>
> 点击上方链接 → Obsidian 会调用系统默认浏览器,mermaid 图 / callout / 表格 / 锚点跳转全部正常渲染。
>
> 如果链接没反应,可以在 Obsidian 文件浏览器里找到 `para.html` → 右键 → "在系统资源管理器中显示" → 双击。

---

## 收录内容(按顺序)

1. **[[3-资源 Resources/方法论 Methodology/PARA结构解读|PARA 结构解读 · 团队沟通版]]** — 主体
2. [[3-资源 Resources/LLMWiki/wiki/concepts/概念_PARA|概念 · PARA (LLMWiki schema 正版)]]
3. [[3-资源 Resources/AI Digest wiki/概念/概念_PARA|概念 · PARA (AI Digest 反链聚合页)]]
4. [[3-资源 Resources/平台层-lessons-全局/平台-档-2026-LES-DAN PARA 重构 dangling references|LES-DAN · PARA 重构 dangling references]]

---

## 重新生成

源 .md 更新后,在 vault 根目录跑:

```bash
cd "/Users/marx13738460375/Documents/Obsidian Vault"
python3 ~/.claude/skills/obsidian-md-to-html/convert.py --config attachments/para-html/_config.json
```

或者直接对 Claudian 说 **"重新生成 PARA HTML"** / **"用 PARA 的 config 重新跑一遍 obsidian-md-to-html"**。

如果要加入 / 删除文档,改 [[_config.json]] 的 `documents[]` 即可。

---

## 文件清单

| 文件 | 大小 | 作用 |
|---|---|---|
| `para.html` | ~42 KB | 渲染产物(单页) |
| `style.css` | ~12 KB | 共享样式 |
| `_config.json` | ~1.6 KB | 重生成配置 |
| `README.md` | — | 本文,入口页 |

---

## 关联

- Skill 定义:`~/.claude/skills/obsidian-md-to-html/SKILL.md`(系统级,不在 vault 内)
- 触发方式:对 Claudian 说"把 X / Y / Z 几篇 md 合并成单页 HTML",自动调用本 skill 的 merge 模式

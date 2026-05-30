---
type: platform-moc
aliases: [Hermes审稿系统, Hermes-审稿]
created: 2026-05-30
status: stub
tags: [hermes, 审稿, moc, 平台层]
---

# 审稿系统-Hermes（MOC 入口）

> 本笔记是「平台层 · Hermes 审稿系统」的统一入口（thin MOC pointer）。
> 11 个跨 vault 笔记直接以 `[[审稿系统-Hermes]]` 引用此名,本笔记把它们导到 canonical 文档。

## 实体结构

`3-资源 Resources/平台层-审稿系统-Hermes/`

| 子模块 | 入口 | 用途 |
|---|---|---|
| 整体设计 | [[平台层-审稿系统]] | 系统层 README + 三模型评委会架构 |
| 结构稿审稿层 | `结构稿审稿层/` | gate1·树状图+鱼骨图 4 层 25 项 rubric |
| 成稿打分层 | `Hermes成稿打分层/` | gate2·三模型(Opus 4.8 / GPT-5.5 / Gemini 3.1 Pro)并行打分 |

## 跨 vault 引用入口

被以下笔记直接引用为 `[[审稿系统-Hermes]]`:

- [[CLAUDE]] §成稿打分工作流
- [[平台-档-2026-16STAGE 16 阶段流水线]] §阶段 5 / 9 / 14 hard-gate
- [[责编大师]]
- [[skill进化-Hermes]] 兄弟系统
- [[模板地图]] §5 平台 Hermes 模板
- 等

## 相关 SOP

- [[打分loop-SOP]]
- [[成稿打分-rubric-v1]]
- [[平台-档-2026-LINKS 链接完整性治理]] §4 中评委会用于 stub 补建优先级

---

> 设计理由(决议 5 §3 stub 补建 · 2026-05-30):
> 11 处 wikilink 引用本笔记,新建一个 MOC pointer 比挨个改源头 wikilink 更经济;
> 也避免把所有引用都改为 `[[平台层-审稿系统]]` 破坏现有跨 IP 笔记的语义习惯。

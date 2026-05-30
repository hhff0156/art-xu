---
type: platform-moc
aliases: [Hermes-skill进化, skill进化系统]
created: 2026-05-30
status: stub
tags: [hermes, skill, evolution, moc, 平台层]
---

# skill进化-Hermes（MOC 入口）

> 本笔记是「平台层 · Hermes skill 进化系统」的统一入口（thin MOC pointer）。
> 跨 vault 笔记以 `[[skill进化-Hermes]]` 引用此名,本笔记把它们导到 canonical 文档。

## 实体结构

`3-资源 Resources/平台层-skill进化-Hermes/`

| 入口 | 用途 |
|---|---|
| [[README]] | 系统设计 + scripts/队列/记忆 + 维护流程 |
| `field-report模板.md.template` | 真实使用反馈采集模板(I/O + 问题 + 期望) |
| `进化提案-记录.md.template` | 三模型评委会进化提案落地模板 |
| `scripts/collect_report.py` | report → queue |
| `scripts/evolve.py {skill}` | 三模型评委会跑进化提案(提案,不自动改 skill) |
| `scripts/run_eval.py {skill}` | 确定性回归断言 |

## 跨 vault 引用入口

- [[CLAUDE]] §Skill 自我进化工作流
- [[模板地图]] §5 平台 Hermes 模板
- [[审稿系统-Hermes]] 兄弟系统(共用 `score-mcp` / 三模型评委会架构)

## 工作流速记

| 用户说 | Claudian 动作 |
|---|---|
| 「记一下我用 {skill} 遇到的问题」 | 按 field-report 模板写带真实 I/O 的报告 → collect_report 入队 |
| 「进化 {skill}」 | `evolve.py {skill}` → 三模型提案 → 提示维护者 review,**不自动改 skill** |
| 「跑 {skill} 的回归」 | `run_eval.py {skill}` |

---

> 设计理由(决议 5 §3 stub 补建 · 2026-05-30):
> `[[skill进化-Hermes]]` 是跨 vault 自然引用名;新建 MOC 比改源头 wikilink 更经济。

---
type: entity
tags:
  - 产品
  - skills.sh
  - vercel
  - skill-市场
  - 跨平台
summary: Vercel 2026 年 1 月推出的跨 Agent 技能市场，"Agent 技能的 npm"，体量最大跨平台 Skill 仓库
sources:
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# 产品 · Skills.sh

> [!info] 基本信息
> - **类别**：跨 Agent 技能市场
> - **出品方**：**Vercel**
> - **上线时间**：**2026-01-20**
> - **定位**："Agent 技能的 npm"
> - **核心理念**：一个 Skill 应该能在任何 Agent 中运行，不绑定特定平台

## 关键数据

| 指标 | 数据 |
|---|---|
| 收录 Skills | **87,918 个** |
| 支持的 Agent | **20+**（[[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] / Cursor / Copilot / Codex / [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] 等） |
| 标准 | [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] |

## 安装命令

```bash
# 一行安装
npx skills add owner/repo-name
```

## 在 Skill 生态中的位置

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] / [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] / [[Claude-Code_vs_OpenClaw_vs_Hermes]]。

| 平台 | 数量 | 出品方 | 定位 |
|---|---|---|---|
| ClawHub（[[产品_OpenClaw|OpenClaw]] 自家） | 13,729 | OpenClaw 官方 | **策展市场**（App Store 式） |
| **Skills.sh** | **87,918** | **Vercel** | **开放市场**（npm 式） |
| SkillsMP | 400,000+ | 社区 | 爬取 GitHub `SKILL.md` |
| SkillHub | 7,000+ | 社区 | AI 自动评分，质量控制更好 |
| 扣子 Skills | 早期 | 字节跳动 | 国内平台，付费变现 |

## 与 MCP 的关系（互补，不竞争）

> **MCP 解决"Agent 怎么连工具"**
> **Skills 解决"Agent 怎么用好工具"**
>
> Skills 本质上是结构化指令文件（SKILL.md），**注入 Agent 的上下文窗口**，提供特定领域的程序化知识。**它坐在 MCP 之上。**

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] / [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]]。

## 跨平台复用的实践意义

> 如果你已经在用 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code|Claude Code]] 或 Cursor，可以从 Skills.sh 安装技能来增强能力。**这些技能和 OpenClaw 的 ClawHub Skills 使用相同的 SKILL.md 格式。**
>
> **跨平台复用是未来的大趋势。**

## 与 [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] 的关系

Skills.sh 是 [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io|agentskills.io]] 标准的**主要实践之一**：
- 跨 30+ 工具的 Skill 通用
- 与 ClawHub / SkillsMP 等市场共享同一格式
- 用户可在不同 Agent 框架间无缝迁移 Skill

## 关键引文

> 一个 Skill 应该能在任何 Agent 中运行，**不绑定特定平台**。
> —— Skills.sh 核心理念

## 来自的来源

- [[OpenClaw完全指南]] · §20「ClawHub 与技能生态」

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] · 支持的 Agent
- Vercel · 出品方

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] · 互补关系

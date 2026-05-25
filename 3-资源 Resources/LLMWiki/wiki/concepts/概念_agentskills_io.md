---
type: concept
tags:
  - 概念
  - agentskills
  - 标准
  - skill
  - 互操作
summary: 让 Skill 可在 Claude Code / Cursor / Hermes / OpenClaw 等 30+ 工具间通用的开放标准
sources:
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# 概念 · agentskills.io

## 定义

**agentskills.io** 是一个**让 Agent Skill 可在不同工具间互通的开放标准**。

> 你为 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 写的 Skill，**可以直接在 [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent|Hermes]] 里用**。反过来也一样。

## 支持的工具（截至 2026 年 4 月）

**30+ 个工具支持**，包括：

- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]
- [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]]
- [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]]
- Cursor
- GitHub Copilot
- Gemini CLI

## 类比

> 这和 **App Store 的逻辑不同**。App Store 是每个平台一套生态，开发者要适配多端。
>
> agentskills.io 更像 **USB 接口**，一个 Skill 插到哪都能跑。

## 为什么重要

### 1. Skill 资产不被锁死

> 对于已经在用 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code|Claude Code]] 的人来说，你积累的 Skill 资产**不会被锁死在某一个工具里**。切换到 Hermes，或者同时用两个，Skill 都可以无缝迁移。

### 2. 生态规模累加

[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 的 **ClawHub 有 44000+ 个 Skill**。如果这些 Skill 能通过 agentskills.io 标准被 [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent|Hermes]] 直接调用：

> Hermes 的能力边界瞬间就**展开了**。

反过来，Hermes 自动创建和改进的 Skill 也可以**反哺回整个生态**。

### 3. 投资保护

> 你花在写 Skill 上的时间不会因为换工具而浪费。**你积累的 Skill 库是你自己的资产，不是某个平台的附属品。**

## 在三方生态中的角色

详见 [[Claude-Code_vs_OpenClaw_vs_Hermes]]。

| 工具 | 对 Skill 的态度 |
|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | 用户手写 + 安装 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | 44000+ ClawHub（社区编写） |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] | **自创 + 自改进** + 社区 Hub |

**三家共享同一个 Skill 格式 → 三家的能力都能为对方所用。**

## 趋同还是分化？

> 一个有意思的现象：这三个工具在互相学习对方的长处。
>
> - [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 加了 auto-memory，向 Hermes 的持久记忆靠拢
> - [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw|OpenClaw]] 的 ClawHub 有 44000+ 社区 Skill，Hermes 也开始建自己的 Skill Hub
> - Hermes 支持 agentskills.io 标准

看起来是趋同，**但底层分化其实在加大**：
- Claude Code 的本质是"人 + AI 实时对话"
- Hermes 的本质是"AI 在后台自主运行"
- OpenClaw 在中间："透明可控"

**agentskills.io 的存在不消除这些分化，而是让分化的产品可以共享能力层。**

## 长远影响

> 这件事的长远影响可能比任何单个工具本身都大。
> **因为它在说：不管你选哪匹马，马鞍是通用的。**

## 关键洞察

- **标准化优先于规模化** —— 让 30+ 工具共享一个格式，比任何单一平台做 100 万 Skill 更有价值
- **能力可携性是 AI Agent 时代的核心问题** —— 比模型本身更值得长期投资
- **2026 年是 Skill 资产开始可携的元年**

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Skills]] · Skill 本身
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MCP]] · 工具层面的类似标准（外部连接器）

## 关联实体

- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]
- [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]]
- [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]]

## 关联比较

- [[Claude-Code_vs_OpenClaw_vs_Hermes]]

## 当前市场格局（截至 2026-03）

| 市场 | Skills 数量 | 出品方 | 定位 | 跨平台 |
|---|---|---|---|---|
| **ClawHub** | **13,729** | [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | 策展（App Store 式） | 仅 OpenClaw |
| **[[3-资源 Resources/AI Digest wiki/产品/产品_Skills_sh\|Skills.sh]]** | **87,918** | Vercel | 开放（npm 式） | **20+ Agent** |
| **SkillsMP** | **400,000+** | 社区 | 爬取 GitHub | 通用 |
| SkillHub | 7,000+ | 社区 | AI 自动评分 | 通用 |
| 扣子 Skills | 早期 | 字节跳动 | 国内付费 | 扣子 |

**总计已超过 50 万个公共 Skill 节点**——AI Agent 时代的"开源软件库"正在快速形成。

### 三种生态策略

| 策略 | 代表 | 类比 |
|---|---|---|
| **策展型** | ClawHub | App Store（精选 + 审核） |
| **开放型** | Skills.sh / SkillsMP | npm（任何人发布） |
| **自创型** | [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] | 没有市场，**Agent 自己写自己用** |

## 关联来源

- [[Hermes-Agent从入门到精通]] · §05 / §16
- [[OpenClaw完全指南]] · §20（市场格局 + 数据）

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io|AI Digest · 概念_agentskills_io]](从 AI Digest items 自动提取的反链)

---
type: source
tags:
  - openclaw
  - agent框架
  - 自托管
  - 教程
summary: 花叔（Claude Code 辅助）撰写的 OpenClaw 中文一站式参考手册，114 页 35 章，涵盖架构、部署、Skills、安全、国内生态
sources:
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# OpenClaw 完全指南（OpenClaw 橙皮书）

> [!info] 来源信息
> - **书名**：OpenClaw 橙皮书 — 从入门到精通
> - **作者**：[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]（**Claude Code 辅助下整理编写**，与其它"自著"橙皮书不同）
> - **文档版本**：v1.4.0
> - **适用产品版本**：[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] v2026.3.13
> - **发布时间**：2026-03-24
> - **总页数**：114 页 · 35 章 · 8 个 Part
> - **覆盖**：架构原理 · 部署指南 · 渠道接入 · Skills 系统 · 模型配置 · 安全与成本 · 生态全景

## 在橙皮书系列中的位置

| 书 | 主题 |
|---|---|
| [[Claude-Code从入门到精通]] | 交互式编码 |
| [[Claude-Code源码解析]] | Claude Code 设计决策 |
| [[Hermes-Agent从入门到精通]] | 自主后台 + 自改进 |
| **本书** | **配置即行为 + 自托管多渠道** |

## 核心要点

1. **OpenClaw = "个人 AI 操作系统"** —— 自托管、接入 20+ 消息渠道（ChatGPT 是顾问，OpenClaw 是员工）
2. **GitHub 历史增速第一** —— 不到 5 个月超越 React 和 Linux
3. **极简哲学**：4 个核心工具（Read/Write/Edit/Bash），**不内置 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP|MCP]]**
4. **四层记忆**：[[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md|SOUL]]（不可变内核）/ TOOLS / USER / Session
5. **创始人 [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] 已加入 OpenAI**，项目转开源基金会运营
6. **9+ 起重大安全事件**：5 个月内 CNNVD 收录 82 个漏洞（12 严重 + 21 高危）
7. **[[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化]]**：催生 [[3-资源 Resources/AI Digest wiki/产品/产品_Moltbook]]（被 Meta 收购）、InStreet 等 AI Agent 社交网络
8. **国内产品矩阵**：10+ 国产"Claw"产品

## 章节速览

| 章节 | 核心产出 |
|---|---|
| **Part 1：认识 OpenClaw** | |
| 01-04 | 是什么 / 发展简史 / 创始人 / 为什么火 |
| **Part 2：技术架构** | |
| 05 整体架构 | Gateway-Node-Channel 三层 |
| 06 记忆系统 | 四层记忆 + Pre-Compaction |
| 07 Agent 工作区 | AGENTS.md / [[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md\|SOUL.md]] / USER.md / MEMORY.md |
| 08 Session 与用户识别 | DM Pairing + 白名单 + 群组规则 |
| 09 设计哲学 | Unix 哲学 + 反 [[3-资源 Resources/AI Digest wiki/概念/概念_MCP\|MCP]] + 极简（4 工具） |
| **Part 3-4：部署 + 渠道接入** | 多平台部署 / 20+ 消息渠道（本次未深读） |
| **Part 5：Skills 系统** | |
| 19 Skills 工作原理 | 三层优先级（workspace / 用户 / bundled） |
| 20 [[3-资源 Resources/AI Digest wiki/概念/概念_Skills\|ClawHub 与技能生态]] | 13,729 个 + Skills.sh 87,918 + SkillsMP 400,000 |
| **Part 6：模型配置** | 多模型支持 + Fallback 链 |
| **Part 7：安全与成本** | |
| 28 安全模型 | Loopback-First 设计 |
| 29 已知安全事件 | **9+ 起 + [[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc]] + CVE-2026-25253** |
| 30 成本控制 | Fallback 链 + 预算上限（防 $1,100 账单事故） |
| **Part 8：生态与社区** | |
| 31 [[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化\|养虾文化]] | [[3-资源 Resources/AI Digest wiki/产品/产品_Moltbook]] + InStreet + ClawWork |
| 33 vs Claude Code | 校准 [[Claude-Code_vs_OpenClaw_vs_Hermes]] |
| 34-35 国内生态/选购 | "云养虾"社区 + 10+ 国产产品 |

## 关键数据

| 指标 | 数据 |
|---|---|
| GitHub Stars | **330,000+**（5 个月内全球第一） |
| Forks | 64,300+ |
| 贡献者 | 1,075+ |
| **ClawHub Skills** | **13,729 个**注册 / 5,494 精选 / 800+ 标恶意 |
| 内置 Skills | 55 个 |
| 支持消息渠道 | 20+ |
| 代码规模 | 约 43 万行 TypeScript |
| 内存占用 | 约 1GB |
| 启动时间 | 3-5 秒 |
| Peter 个人 commits | 11,684 次 |
| 安全漏洞（CNNVD）| **82 个**（5 个月内）/ 12 严重 / 21 高危 |

## 关键引文

> **「CLI 才是智能体连接世界的终极接口。」**
> **「我的前提是 MCP 是垃圾，不能 scale。你知道什么能 scale？CLI。Unix。」**
> —— [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]]

> **「I'm a builder at heart... What I want is to change the world, not build a large company.」**
> —— Peter 加入 OpenAI 时

> **「OpenClaw 绝对是下一个 ChatGPT。」**
> —— 黄仁勋（NVIDIA GTC 2026，发布 NemoClaw 软件栈）

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] · 作者
- [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] · OpenClaw 创始人
- [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] · 主角
- [[3-资源 Resources/AI Digest wiki/产品/产品_Moltbook]] · 衍生 AI 社交网络
- [[3-资源 Resources/AI Digest wiki/产品/产品_Skills_sh]] · 跨 Agent 技能市场

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_SOUL_md]] · OpenClaw 的人格内核
- [[3-资源 Resources/AI Digest wiki/概念/概念_养虾文化]] · 中国 AI 圈亚文化
- [[3-资源 Resources/AI Digest wiki/概念/概念_ClawHavoc]] · 历史最大安全事件
- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] · OpenClaw 的反 MCP 立场
- [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]]

## 关联比较

- [[Claude-Code_vs_OpenClaw_vs_Hermes]]

## 关联其它来源

- [[Hermes-Agent从入门到精通]] · 同作者 · 自主后台对比
- [[Claude-Code从入门到精通]] · 同作者 · 交互编码对比

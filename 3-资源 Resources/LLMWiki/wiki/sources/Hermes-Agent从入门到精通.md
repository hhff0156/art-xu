---
type: source
tags:
  - hermes-agent
  - nous-research
  - 自改进
  - agent框架
  - 教程
summary: 花叔撰写的 Hermes Agent 中文实战指南，63 页 17 章，覆盖学习循环、三层记忆、Skill 自改进、多平台接入
sources:
  - raw/Hermes-Agent从入门到精通.pdf
updated: 2026-05-20
---

# Hermes Agent 从入门到精通

> [!info] 来源信息
> - **书名**：Hermes Agent 从入门到精通 — 第一个出厂就带缰绳的 AI Agent
> - **副标题**：Nous Research 开源框架实战指南 · The Agent That Grows With You
> - **作者**：[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]
> - **版本**：v260407（2026 年 4 月）
> - **基于产品**：[[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] v0.7.0
> - **总页数**：63 页 · 17 章 · 5 个 Part
> - **关键词**：自改进 Agent · 跨会话记忆 · Skill 系统 · MCP · 多平台
> - **适合读者**：想搭建个人 AI Agent 的开发者和 AI 爱好者

## 在橙皮书系列中的位置

| 书 | 主题 | 角度 |
|---|---|---|
| [[Claude-Code从入门到精通]] | 交互式编码 | 用户视角 |
| [[Claude-Code源码解析]] | Claude Code 设计决策 | 工程视角 |
| *Harness Engineering* | 方法论 | （未 ingest，但本书多处引用） |
| **本书** | **自主后台 + 自改进** | 产品化 Harness |
| *OpenClaw 完全指南* | 配置即行为 | （下一本 PDF） |

## 核心论点

1. **Hermes 是 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]] 概念的第一次产品化** —— 把 Harness 五个组件全部内建并自动化
2. **学习循环是心脏**（[[3-资源 Resources/AI Digest wiki/概念/概念_学习循环]]）—— 5 环节闭环，"Agent 自己给自己造缰绳"
3. **三层记忆是大脑**（[[3-资源 Resources/AI Digest wiki/概念/概念_三层记忆]]）—— 会话 / 持久 / Skill 三类
4. **Skill 自改进** —— 与 OpenClaw 人工维护不同，**用得越多越好**
5. **三个 Agent 工具不是选择题**：[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] / [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] 是分工不同的三匹马（详见 [[Claude-Code_vs_OpenClaw_vs_Hermes]]）
6. **[[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]]** —— Skill 可跨工具迁移，是真正的"USB 接口"

## Harness 五组件映射

| Harness 五组件 | 手动实现 | Hermes 内建系统 |
|---|---|---|
| 指令层 | 手写 CLAUDE.md / AGENTS.md | Skill 系统（自动创建+自改进） |
| 约束层 | hooks / linter / CI | Tool permissions + sandbox + toolset 按需启用 |
| 反馈层 | 人工审查 / 评估 Agent | 自改进学习循环 |
| 记忆层 | 手动 knowledge base | 三层记忆 + Honcho 用户建模 |
| 编排层 | 自搭多 Agent pipeline | 子 Agent 委派 + cron 调度 |

> 这就是 Hermes 和 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw|OpenClaw]] 的本质区别：OpenClaw 是配置即行为，仍需人写 SOUL.md；Hermes 把五个维度**全部内建并让它们自动运转**。从"你给 AI 造缰绳"变成"AI 自己给自己造缰绳"。

## 章节速览

| 章节 | 核心产出 |
|---|---|
| **Part 1：概念** | |
| §01 不是又一个 Agent | Hermes vs OpenClaw 的本质区别 |
| §02 60 秒看懂 | 架构图 + 关键数据 + 对比 OpenClaw |
| **Part 2：核心机制** | |
| §03 学习循环 | [[3-资源 Resources/AI Digest wiki/概念/概念_学习循环]] 5 环节闭环 |
| §04 三层记忆 | [[3-资源 Resources/AI Digest wiki/概念/概念_三层记忆]] |
| §05 Skill 系统 | [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]] + [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]] |
| §06 40+ 工具与 MCP | toolset + [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] + 子 Agent 委派 |
| **Part 3：动手搭建** | §07-§11（本次未深读） |
| **Part 4：实战场景** | |
| §15 多 Agent 编排 | delegate_task + 3 并发上限 |
| **Part 5：深度思考** | |
| §16 Hermes vs OpenClaw vs Claude Code | [[Claude-Code_vs_OpenClaw_vs_Hermes]] |
| §17 自改进 Agent 的边界 | [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]] |

## 关键数据

| 指标 | 数据 |
|---|---|
| GitHub stars | **27,000+**（发布两个月） |
| 首月增长 | 6,000+ stars |
| 内置工具 | 40+ |
| 支持平台 | 12+（Telegram / Discord / Slack / WhatsApp / Signal / CLI...） |
| MCP 可接入 | 6,000+ 应用 |
| 子 Agent 并发上限 | **3 个**（注意力分散问题，非技术限制） |
| 最低部署成本 | **$5/月 VPS** |
| 内存占用 | <500MB（不跑本地 LLM） |
| 许可证 | **MIT**（完全开源） |

## 关键引文

> Hermes 不是又一个龙虾，它在做一件我们一直在讨论但没人做成产品的事。
> —— [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]

> 龙虾热教会了普通人一件事：AI 可以是"你养出来的"，不是"你打开就用的"。Hermes 的思路不同：把缰绳直接焊进出厂设置，而且让缰绳自己长大。

> 真正胜出的不是某个工具，而是会组合工具的人。

> 自改进让 Agent 在已知方向上越跑越快。但方向本身，还是得人来定。

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] · 作者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] · 主角
- [[3-资源 Resources/AI Digest wiki/公司/公司_Nous_Research]] · 开发方
- [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto]] · Harness Engineering 提出者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] / [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] · 对比对象

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_学习循环]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_三层记忆]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_agentskills_io]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Skills]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]]

## 关联比较

- [[Claude-Code_vs_OpenClaw_vs_Hermes]]

## 关联其它来源

- [[Claude-Code从入门到精通]] · 同作者 · 交互编码视角
- [[Claude-Code源码解析]] · 同作者 · 工程视角

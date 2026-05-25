---
type: concept
tags:
  - 概念
  - agentic-coding
  - ai-编程
  - 范式
summary: 由 Anthropic 推动的 AI 编程范式 —— 你描述需求，AI Agent 自主规划、读代码、写代码、跑测试，完成完整循环
sources:
  - raw/Claude-Code从入门到精通.pdf
  - raw/OpenClaw完全指南.pdf
updated: 2026-05-20
---

# 概念 · Agentic Coding

## 定义

**Agentic Coding** 是 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 推动的 AI 编程范式。区别于传统 AI 补全或对话式辅助，Agentic Coding 的核心是：

> 用户描述需求 → AI Agent 自主规划步骤 → 读代码 / 写代码 / 跑测试 / 操作 git → 整个循环自动完成

用户的角色从「写代码的人」变成「给指令的人」。

## 演进脉络

```
2022   GitHub Copilot 补全        ── 你写上半句,它猜下半句
2023~  Cursor 对话                ── 自然语言改函数,IDE 内嵌
2025   Claude Code 终端 Agent     ── 终端原生,跨工具自主执行
```

详见 [[3-资源 Resources/AI Digest wiki/产品/产品_GitHub_Copilot]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]。

## 关键标志(Anthropic 2026 趋势报告)

| 指标 | 现状 | 一年前 |
|---|---|---|
| 多文件编辑会话占比 | **78%** | 34% |
| 平均会话时长 | **23 分钟** | 4 分钟 |
| 每会话工具调用次数 | **47 次** | — |

这些数据表明:AI 不再是"补全代码",而是在"执行项目"。

## 使用场景

1. **从想法到产品**:重点不是"代码生产效率",而是"产品构建效率"
2. **企业大规模采用**:Netflix / Spotify / DoorDash / Notion / Vercel,平均提效 2–5 倍
3. **一人公司**:个人开发者通过 Agentic Coding 完成原本需要团队规模的工作

## 在本知识库中的应用

- 本书([[Claude-Code从入门到精通]])整体即在阐述 Agentic Coding 范式
- 实现工具:[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] + 其 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]] 工具链

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_终端_Agent]] · Agentic Coding 的当前最优载体
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_CLAUDE_md]] · 让 Agent 拥有持久记忆
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] · 多 Agent 协作的 Agentic Coding 进阶形态

## 黄仁勋的判断（NVIDIA GTC 2026）

2026 年 3 月，[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 推动的 Agentic Coding 范式得到 **NVIDIA 官方背书**：

| 时间 | 事件 |
|---|---|
| 2026-03-16 | 黄仁勋在 GTC 2026 发布 **NemoClaw** 软件栈 |
| | 断言："**OpenClaw 绝对是下一个 ChatGPT**" |

**这是 GPU 巨头首次为 AI Agent 生态推出官方支持产品**。Agentic Coding 从"Anthropic 内部范式"扩展为"行业共识"。

## 在 Agent 框架战国时代的位置

到 2026 年 3 月，Agentic Coding 范式已经孕育了 **三种主流 Agent 框架**（详见 [[Claude-Code_vs_OpenClaw_vs_Hermes]]）：

| 框架 | 母体 | 模式 |
|---|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] | [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] | 交互式编码 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | 社区开源（[[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]]）| 配置即行为 + 自托管 |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] | [[3-资源 Resources/AI Digest wiki/公司/公司_Nous_Research]] | 自主后台 + 自改进 |

**底层范式是同一个 Agentic Coding，应用形态完全不同。**

## 关联来源

- [[Claude-Code从入门到精通]] · §01、附录 F「Agentic Coding 趋势报告」
- [[OpenClaw完全指南]] · §34 国内生态（黄仁勋 GTC 判断）

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_Agentic_Coding|AI Digest · 概念_Agentic_Coding]](从 AI Digest items 自动提取的反链)

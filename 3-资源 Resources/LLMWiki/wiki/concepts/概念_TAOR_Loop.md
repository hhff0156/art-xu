---
type: concept
tags:
  - 概念
  - taor
  - agent-loop
  - claude-code
summary: Think-Act-Observe-Repeat，Claude Code 的核心 Agent 循环
sources:
  - raw/Claude-Code源码解析.pdf
updated: 2026-05-20
---

# 概念 · TAOR Loop

## 定义

**TAOR** = **T**hink → **A**ct → **O**bserve → **R**epeat。这是 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 的**核心 Agent 循环**。

```
Think        Act              Observe          Repeat
分析状态  →  选择工具      →  检查结果       →  继续 or 停止
制定计划     执行操作         判断完成          调整策略
```

你在终端输入一句话后发生的所有事情，都是这个循环在驱动。一个复杂任务可能要转**几十圈**才结束。

TAOR 不是 Claude Code 独创的概念，但 Claude Code 的实现有几个关键设计细节。

## 三个核心设计

### 1. 工具调用是唯一的「行动」方式

模型不能直接操作文件系统或运行命令，**必须通过工具间接执行**。

这意味着所有操作都经过一层中间件，可以在这层做：
- 权限检查（[[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]]）
- 日志记录
- 安全审查

这是 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]] 的设计基础。

### 2. 每次循环都是一次完整的 API 调用

每个 Think-Act 周期都需要：
1. 把当前上下文发给 API
2. 等待模型返回工具调用指令
3. 执行后再把结果加入上下文
4. 再发一次 API 调用

**这解释了为什么复杂任务耗费大量 token**：不是模型在"想太多"，而是循环的结构决定了每一步都要把完整上下文发过去。这也是 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理]] 如此重要的原因。

### 3. 停止条件由模型自己决定

循环什么时候停？**当模型判断任务完成时**，它不再调用工具，直接输出文本回答。

> 这就是为什么给 Claude **明确的验证标准**特别重要。如果需求描述模糊，模型不知道什么时候算"做完了"，循环会一直转下去。

## 与权限/记忆/上下文系统的关系

TAOR 是骨架。围绕它构建的五大子系统让 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 真正好用：

| 子系统 | 作用于 TAOR 的哪一步 |
|---|---|
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]] | Act：定义"行动"是什么 |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_权限系统]] | Act：判断行动是否允许 |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_记忆系统]] | Think：注入持久偏好 |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_上下文管理]] | Think：长循环中的上下文生存 |
| [[3-资源 Resources/LLMWiki/wiki/concepts/概念_SubAgents]] | 整体：单个 TAOR 不够时分裂出新的 TAOR |

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_工具系统]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Agentic_Coding]]
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness]]

## 关联来源

- [[Claude-Code源码解析]] · Ch02 架构全景

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_TAOR_Loop|AI Digest · 概念_TAOR_Loop]](从 AI Digest items 自动提取的反链)

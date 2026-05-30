---
type: ai-entity
category: 概念
name: Multiagent Orchestration
slug: 概念_Multiagent_Orchestration
status: minimal-content
created: 2026-05-24
last_updated: 2026-05-24
reference_count: 3
tags: [ai-digest, 概念, minimal-content, anthropic]
aliases: [多 agent 协作, 多智能体编排]
placeholder_links: true
---

# Multiagent Orchestration

类别:**概念**

## TL;DR
[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 在 2026-05-06 给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 推出的**多 agent 协作机制**:lead agent 把任务拆给若干 [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents|subagent]],大家共享同一个文件系统并行执行;因为所有 event 与 agent 记忆都持久化,lead 可以在工作流中途回头查看进度,Claude Console 里能看到完整 trace。

## 关键事实
- **发布日期**:2026-05-06
- **隶属产品**:[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]]
- **核心机制**:共享 filesystem + 持久化 event/memory + Claude Console 完整 trace
- **早期用户**:
  - [[公司_Netflix]] 平台团队:跨数千应用并行分析构建日志
  - Spiral by Every:lead([[模型_Claude_Haiku]])分发给 subagent([[模型_Claude_Opus]])

## 关联
- [[概念_Dreaming]] · 同期推出
- [[概念_Outcomes]] · 同期推出
- [[3-资源 Resources/AI Digest wiki/概念/概念_SubAgents]] · subagent 概念
- [[概念_Agent]]

## 来源
- [[2026-05-24 AI Builders Digest]] · 首次在 vault 中被引用

## 待补充
- [ ] lead / subagent 通信协议
- [ ] 与 Claude Code 内 subagent 机制的异同
- [ ] 外部权威链接(Anthropic 官方博客)

---

> 创建于 **2026-05-24** · 由 [[AI Digest 链接命名规范]] §4 决策树驱动(出现 ≥ 2 次,补 stub)

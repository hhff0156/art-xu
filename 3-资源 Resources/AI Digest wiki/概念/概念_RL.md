---
type: ai-entity
category: 概念
name: RL
slug: 概念_RL
status: has-content
created: 2026-05-24
last_updated: 2026-05-27
reference_count: 7
tags: [ai-digest, 概念]
placeholder_links: true
---

# RL（强化学习 · Reinforcement Learning）

类别:**概念**

## TL;DR

**强化学习**（Reinforcement Learning）。在 AI 语境中，特指用来提升大语言模型推理和对齐能力的训练范式，如 **RLHF**（基于人类反馈的强化学习）和 **RLVR**（基于可验证奖励的强化学习）。模型通过与环境或评分器的反复交互获得奖励信号，学习在给定任务上输出更优的结果。

## 与算力的关系（2026 预测）

[[人物_Ivan_Burazin]] 引用 [[公司_SemiAnalysis]] 的 [[人物_Dylan_Patel]] 报告指出：RL 训练和 [[概念_Agent]] 推理同时在抢占 CPU 资源，加之 GPU 性能提升反而带动更多 CPU 需求，预测 **2026 年 10 月前后可能出现 CPU 瓶颈**。

## 主要变体

| 变体 | 全称 | 核心奖励来源 |
|---|---|---|
| RLHF | Human Feedback | 人工标注偏好 |
| RLVR | Verifiable Reward | 可自动验证的结果（如数学题对错） |
| RLAIF | AI Feedback | 另一个模型作为评委（即 [[概念_Evals]]） |

## 🔗 关联实体

- [[人物_Ivan_Burazin]] · [[公司_SemiAnalysis]] · [[人物_Dylan_Patel]] — CPU 短缺预测来源
- [[概念_Evals]] — RLAIF 与 RL 的评分机制高度重叠
- [[概念_Agent]] — RL 训练出的模型是 agent 的核心推理引擎

---

> 自动生成 · 2026-05-24 · 来源:扫描 22 个 AI Digest 源文件 + LLMWiki entities
> 维护:任何成员可在反链中看到这个实体被引用后,补完本页 TL;DR + 主要观点

## 🔗 关联 LLMWiki

本 wiki 是 AI Digest 反链聚合;同概念的 schema 正版 wiki 页:[[3-资源 Resources/LLMWiki/wiki/concepts/概念_RL|概念_RL]]

---

## 🔗 相关实体(共现 top 5)

基于 AI Digest items 内共现统计(本实体与下列实体在同一篇 digest 出现过 N 次):

- [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] (×1)
- [[人物_Yann_Dubois]] (×1)
- [[3-资源 Resources/AI Digest wiki/概念/概念_Harness]] (×1)
- [[概念_Continual_Learning]] (×1)
- [[3-资源 Resources/AI Digest wiki/产品/产品_ChatGPT]] (×1)

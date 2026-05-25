---
type: concept
tags:
  - 概念
  - RL
  - reinforcement-learning
  - post-training
  - stub
status: stub
created: 2026-05-23
sources:
  - "[[2026-05-23 AI Builders Digest]]"
summary: Reinforcement Learning · 强化学习 · 当前 LLM post-training 阶段的核心技术,从 verifiable rewards(数学/代码竞赛)逐步泛化到 messy real-world 任务
---

# 概念 · RL(Reinforcement Learning)

> [!warning] Stub · 待补充
> 创建于 **2026-05-23 死链修复批次**(原根目录 0 字节空壳已迁移到 wiki/concepts/ 标准位置)。本页是占位 stub,等待后续补充。

## 当前已知(摘自 2026-05-23 digest)

[[人物_Yann_Dubois]](OpenAI post-training frontiers co-lead)在 MAD Podcast 上对当前 RL 的现状给出几个关键判断:

- **从 verifiable rewards 起步**:RL 技术最初是为有标准答案的任务(数学竞赛、代码竞赛)打磨的,在这类任务上奖励信号清晰、容易验证。
- **泛化到 messy real-world**:大约 2026 年初,这套机器开始在真实世界的"脏乱任务"上跑通,这是"AI 突然到处都能用了"这种感觉的真正来源,不是 capability 的跳变,而是 reliability 越过阈值。
- **与 hallucination 的关系**:[[人物_Yann_Dubois]] 引用 John Schulman:SFT 其实是在**主动训练模型产生 hallucination**(教它去引一篇它不知道存在的论文),而**调好了的 RL 基本能规避这个陷阱** —— 因为模型必须先采样到未知答案,奖励信号才会触发。
- **泛化是按 capability class 走的**:一个擅长数学竞赛的 model 通常也擅长代码竞赛,但**这不能说明它能处理 messy 真实任务**,后者才是真正的瓶颈。

## 关联

- 同方向技术:SFT(Supervised Fine-Tuning,Yann 评价"主动训出 hallucination")
- 应用产物:[[3-资源 Resources/AI Digest wiki/产品/产品_ChatGPT]](RLHF 是关键技术之一)
- 相关方法论:[[概念_Continual_Learning]](尚未被攻克的下一目标)
- 涉及人物:[[人物_Yann_Dubois]]
- 涉及厂商:[[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]]

## 来源

- [[2026-05-23 AI Builders Digest]] · Yann Dubois on the MAD Podcast: Why AI Progress Suddenly Feels Real

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_RL|AI Digest · 概念_RL]](从 AI Digest items 自动提取的反链)

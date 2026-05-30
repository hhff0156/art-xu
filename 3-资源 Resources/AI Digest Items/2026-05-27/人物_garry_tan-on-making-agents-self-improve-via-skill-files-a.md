---
date: 2026-05-27
type: ai-content-item
source_type: x
people:
  - 人物_Garry_Tan
companies:
  - 公司_Y_Combinator
products: []
models: []
concepts: []
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-26T23:54:32.927Z
placeholder_links: true
---
# [[人物_Garry_Tan]] on making agents self-improve via skill files and LLM-as-judge ([原推](https://x.com/garrytan/status/2059148823403082154))

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] shared a concrete recipe for making agents self-improve: literally tell the agent "use three different frontier models to look at the inputs and outputs of your skill file, rate it on effectiveness, ask why it isn't a 10, and how to get there." Run it a few times. Because the result lives in a skill file with code, evals (LLM-as-judge), and unit tests, **the gains stick forever**. It is a clean articulation of the eval loop most teams talk about but few actually run.

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 分享了一个让 agent 自我迭代的具体配方:直接对 agent 说 —— "用三个不同的前沿模型,去看你的 skill file 调用代码的输入和输出,给它在有效性上打分。为什么不是 10 分?要怎么改才能到 10 分?"。反复跑几轮。因为结果固化在一个带 evals(LLM-as-judge)和单元测试的 skill file 里,**收益会永远保留下来**。这是很多团队都在谈、但很少真正跑起来的"评估闭环"最干净的一次表述。

#ai/evals #ai/agents

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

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
concepts:
  - 概念_Skill_File
  - 概念_LLM_as_Judge
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-27T00:23:36.413Z
placeholder_links: true
---
# [[人物_Garry_Tan]] — [[公司_Y_Combinator]] CEO 详解 LLM-as-judge 评测闭环

[[公司_Y_Combinator]] President and CEO [[人物_Garry_Tan]] unpacks how he actually runs "evals" on agentic skills: literally tell the agent to call three different frontier models, feed them the inputs and outputs of the [[概念_Skill_File]] that wraps the code, and rate the effectiveness. Ask explicitly why it is not a 10, and how to get there. Run that loop a few times and the skill improves astonishingly fast, and because the [[概念_LLM_as_Judge]] checks plus unit tests live inside the skill file, the improvement is durable instead of melting away with the next refactor.

- https://x.com/garrytan/status/2059148823403082154
- https://x.com/garrytan/status/2059151927011909800
- https://x.com/garrytan/status/2059155926939299968

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 把他对 agent skill 做"evals"的具体做法摊开来讲:直接告诉 agent 用三个不同的 frontier 模型分别看一遍 [[概念_Skill_File]] 调用代码时的 input 和 output,给个有效性评分,并明确追问"为什么不是 10 分?怎样才能做到 10 分?"。这个循环跑几次,skill 提升的速度会快到令人意外;而且因为 [[概念_LLM_as_Judge]] 评测和 unit test 都写进了 skill file,这种改进会沉淀下来,不会在下次重构时蒸发。

- https://x.com/garrytan/status/2059148823403082154
- https://x.com/garrytan/status/2059151927011909800
- https://x.com/garrytan/status/2059155926939299968

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

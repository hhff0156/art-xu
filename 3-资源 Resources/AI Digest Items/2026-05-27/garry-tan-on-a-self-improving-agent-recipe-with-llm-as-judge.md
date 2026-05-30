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
  - 概念_LLM_as_Judge
  - 概念_Evals
  - 概念_Skill_File
tags:
  - ai-content-item
  - ai-source/x
generated_at: 2026-05-26T23:23:08.778Z
placeholder_links: true
---
# Garry Tan on a self-improving agent recipe with LLM-as-judge evals ([原推文](https://x.com/garrytan/status/2059148823403082154))

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] is sharing his concrete recipe for self-improving agents: have the agent itself run [[概念_LLM_as_Judge]] [[概念_Evals]] using three different frontier models against the [[概念_Skill_File]] calling the code, then ask "why isn't this a 10, how could it be made to be so?" Run that loop a few times and capabilities improve fast. Because it lives in a skill file with code, evals, and unit tests, the gains stick. Tan's underlying claim is that the durable abstraction for AI workflows is "skill file plus evals," not raw prompts.

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 给了一份很具体的"让 agent 自我进化"配方:让 agent 自己跑一遍 [[概念_LLM_as_Judge]] [[概念_Evals]],用三个不同的 frontier 模型去检查 [[概念_Skill_File]] 调用的代码输入输出,然后追问"为什么不是 10 分?要怎么改才能拿 10 分?"循环跑几次,效果提升会非常快。因为整个流程沉淀在 skill file、代码、evals 和单元测试里,提升出来的能力是固化的。Tan 真正想说的是:AI 工作流值得长期投入的抽象,是"skill file + evals",不是 prompt 本身。

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

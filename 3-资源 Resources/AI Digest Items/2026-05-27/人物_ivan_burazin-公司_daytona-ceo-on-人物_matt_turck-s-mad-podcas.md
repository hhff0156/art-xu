---
date: 2026-05-27
type: ai-content-item
source_type: podcast
people:
  - 人物_Ivan_Burazin
  - 人物_Matt_Turck
  - 人物_Dylan_Patel
companies:
  - 公司_Daytona
  - 公司_AWS
  - 公司_Azure
products:
  - 产品_Claude
  - 产品_Kubernetes
  - 产品_Nomad
models: []
concepts:
  - 概念_Sandbox
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-27T00:40:50.038Z
placeholder_links: true
---
# [[人物_Ivan_Burazin]] ([[公司_Daytona]] CEO) on [[人物_Matt_Turck]]'s MAD Podcast — "Why AWS and Azure Cannot Run Autonomous AI" ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The Takeaway
> The reason [[公司_AWS]] and [[公司_Azure]] can't natively run autonomous AI isn't a feature gap — it's an architectural one: the hyperscalers were built for *stateless* apps, and agents are fundamentally *stateful* workloads that need their own long-running, resumable, fast-spinning computer.

[[人物_Ivan_Burazin]] is the CEO of [[公司_Daytona]], a "sandbox" infrastructure company that runs the compute underneath autonomous agents at scale (his customers include long-running background-agent products and RL labs, with at least one request for **5 million concurrent sandboxes**). His core mental model: an agent is a digital knowledge worker, and like any knowledge worker, "every agent will need at least one [[概念_Sandbox|sandbox]], sometimes more."

The most visceral moment in the conversation is the story of why he stopped running his own coding agent on his laptop. He was preparing a board deck and asked [[产品_Claude]] to pull data from his bank: *"And then it was like, oh yeah, just log in and give me access. I'm like, log in and give me a no. I will not give you access. Right away fundamentally for me that broke the entire thesis of it."* The fix wasn't a better prompt — it was giving the agent its own machine, its own [[公司_Daytona]] account, its own phone number for 2FA, and its own credit card with a daily cap. Agents need to be treated like employees with scoped credentials, not like extensions of you.

From that premise he derives the architectural argument: hyperscalers optimize the truck (slow, stateless, secure cargo), but agents need the sports car (fast cold-start, stateful, resumable). [[公司_Daytona]] spins sandboxes in **60 ms**, can stand up 50,000 in 70 seconds, and runs billions per day — numbers that forced them to throw out [[产品_Kubernetes]] and [[产品_Nomad]] and write their own scheduler, because nothing off the shelf was built for *long-running, stateful, super-fast* compute. They use the server's local CPU, RAM, and disk (not a network drive) precisely because IOPS jump from hundreds of thousands to tens of millions — the kind of difference that doesn't matter until an agent suddenly needs it.

Two non-obvious second-order points worth holding: (1) **models still don't learn on the job** — even with perfect memory plumbing, the agent that screwed up the same task five times will screw up the sixth, and Burazin flags this as the most underrated bottleneck in the stack; (2) a **CPU shortage** may arrive as soon as October (citing [[人物_Dylan_Patel]] / SemiAnalysis), because agents and RL training together turn CPUs from afterthought into critical path.

> [!quote] [[人物_Ivan_Burazin]]
> "We are part of this super cycle right now and the super cycle does not last forever. So if you're gonna pause by the super cycle, you are ceding market. That is what you're doing."

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

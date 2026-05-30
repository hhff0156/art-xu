---
date: 2026-05-27
type: ai-content-item
source_type: podcast
people:
  - 人物_Ivan_Burazin
  - 人物_Dylan_Patel
  - 人物_Matt_Turck
companies:
  - 公司_Daytona
  - 公司_CodeAnywhere
  - 公司_AWS
  - 公司_Azure
  - 公司_SemiAnalysis
  - 公司_Intel
products:
  - 产品_Kubernetes
  - 产品_MAD_Podcast
models: []
concepts:
  - 概念_RL
url: https://www.youtube.com/watch?v=kMXJrzAa5fM
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-27T00:02:46.307Z
placeholder_links: true
---
# Daytona CEO Ivan Burazin on why AWS and Azure cannot run autonomous AI

> [!tldr] The Takeaway
> The hyperscalers were built for stateless web apps, but agents are stateful, long-running digital workers, so they need a new kind of computer: the sandbox. Every agent will need at least one.

[[人物_Ivan_Burazin]] is the CEO of [[公司_Daytona]], an agent-infrastructure startup that has quietly become the default sandbox provider behind a lot of the "background agent" products people actually use. He has been in this space since 2009, when he co-founded [[公司_CodeAnywhere]] in the cloud-IDE era, which gives his current bets unusual depth.

His core thesis is that [[公司_AWS]], [[公司_Azure]] and every other hyperscaler is architected for the wrong workload. They were optimized for stateless apps where you do not want anything to change on the fly, but agents need stateful, long-running machines that can be paused, snapshotted and forked. He compared the two with a truck-versus-sports-car analogy: same four wheels and an engine, fundamentally different chassis.

The most memorable demo of why agents need their own computer is his bank story: "I would ask Claude, can you go fetch the data from our bank? And then it was like, oh yeah, just log in and give me access. I'm like, log in and give me a no. I will not give you access." His fix was to give the agent its own [[公司_Daytona]] sandbox, its own phone number for 2FA, and bank credentials with read-only scope and a daily-capped card.

The technical numbers are striking. Daytona spins up a sandbox in 60 milliseconds, can create 50,000 in 70 seconds, and now has a customer asking for 5 million concurrent. Only 2.5% of sandboxes run longer than 24 hours but they account for roughly 20% of revenue. Daytona had to throw out [[产品_Kubernetes]] and write its own scheduler because off-the-shelf orchestrators were never built for fast, stateful, long-running machines.

The forward-looking call is contrarian: he expects a CPU shortage, citing [[人物_Dylan_Patel]] and [[公司_SemiAnalysis]]'s projection that supply runs out around October. Because [[概念_RL]] training pipelines need huge CPU fleets to feed the GPUs, "you should definitely invest, not financial advice, in [[公司_Intel]]." He also flags that transformers may not be the end state: wetware-on-doom experiments and fly-brain replication hint that "all our bets are very, very different" if a new model architecture lands.

🎙 [Watch the full episode](https://www.youtube.com/watch?v=kMXJrzAa5fM) on [[产品_MAD_Podcast]] with host [[人物_Matt_Turck]].

> [!tldr] 核心观点
> Hyperscaler 当年是为无状态 Web 应用造的,但 agent 是有状态、长跑的"数字员工",需要一种新的电脑:sandbox。Burazin 的判断是,每个 agent 至少需要一个。

[[人物_Ivan_Burazin]] 是 [[公司_Daytona]] 的 CEO,这家做 agent 基础设施的公司,如今静悄悄地成了一大批 "background agent" 产品背后的默认 sandbox 供应商。他从 2009 年的 cloud IDE 时代就开始干这行(那时他和合伙人创立的是 [[公司_CodeAnywhere]]),所以他现在的判断不是凭空冒出来的。

他的核心命题是:[[公司_AWS]]、[[公司_Azure]] 这些 hyperscaler 的架构,本质上是为错的 workload 设计的。它们围绕"无状态、不能在运行时改变的 web app"做了一整套优化,但 agent 需要的是有状态、长跑、可以随时 pause / snapshot / fork 的机器。他用卡车和跑车的比喻来说:四个轮子加一台发动机看着一样,底盘完全是两回事。

为什么 agent 必须有自己的电脑,他用了一个银行的故事来说明:"我让 Claude 去我们公司银行账户里拉数据,它就说'好啊,你登录一下,把账号给我用一下',我说'no,我才不会把账号给你'。"后来他的做法是给这个 agent 配了一个独立的 [[公司_Daytona]] sandbox、一个独立的手机号做 2FA,还有一张只能看不能花、每天上限封死的银行卡。

技术指标也很扎眼。Daytona 启动一个 sandbox 只要 60 毫秒,70 秒能拉起 50,000 个,目前已经有客户提出 5,000,000 并发的需求。运行超过 24 小时的 sandbox 只占 2.5%,却贡献了大约 20% 的收入。为了支撑这些场景,他们干脆扔掉了 [[产品_Kubernetes]],自己写了一套 scheduler,因为现成的编排器从来没考虑过"又快、又有状态、又长跑"这种组合。

最反共识的一段是他对未来的判断:他预计接下来会出现 CPU 紧缺,引用 [[人物_Dylan_Patel]] 和 [[公司_SemiAnalysis]] 的报告,大约 10 月就会见底。原因是 [[概念_RL]] 训练流水线为了喂饱 GPU,需要大量 CPU 机器在旁边伺候,"你真的应该买 [[公司_Intel]],不是投资建议"。他还提醒:transformer 不一定是终局,湿件跑 doom、果蝇脑被仿到电脑里这些实验都暗示,如果有新的模型架构出现,"你我现在押的赌注完全不一样了"。

🎙 完整节目:[YouTube 链接](https://www.youtube.com/watch?v=kMXJrzAa5fM),来自 [[产品_MAD_Podcast]],主持人 [[人物_Matt_Turck]]。

---

## 来源

- 原文链接: https://www.youtube.com/watch?v=kMXJrzAa5fM
- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

---
date: 2026-05-27
type: ai-content-item
source_type: podcast
people:
  - 人物_Ivan_Burazin
  - 人物_Dylan_Patel
companies:
  - 公司_Daytona
  - 公司_SemiAnalysis
products:
  - 产品_Claude
  - 产品_Firecracker
models: []
concepts: []
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-26T23:23:08.778Z
placeholder_links: true
---
# Ivan Burazin on the MAD Podcast — Why AWS and Azure Cannot Run Autonomous AI ([Watch on YouTube](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The Takeaway
> Every AI agent will need its own computer (a sandbox), and the next infrastructure bottleneck for autonomous AI isn't GPUs but CPUs.

[[人物_Ivan_Burazin]] is the founder and CEO of [[公司_Daytona]], one of the most-talked-about startups in agent infrastructure. His core thesis: agents are digital knowledge workers, and like any knowledge worker, they need a computer to do anything substantial.

> [!quote] Ivan Burazin
> "When I think about agents, I think of them as digital knowledge workers. And to do anything as a knowledge worker, you do need a computer ... My argument is that every agent will need at least one sandbox, sometimes more."

He arrived at this the hard way. He asked [[产品_Claude]] to fetch his company's bank data for a board meeting and watched it casually request login credentials. That moment killed running agents on his own laptop and pushed [[公司_Daytona]] toward giving each agent its own machine, its own account, even its own phone number for 2FA.

The contrarian engineering decisions follow from that frame. Most sandbox providers run [[产品_Firecracker]] microVMs; [[公司_Daytona]] supports four isolation types (containers, Firecracker, cloud hypervisor, QEMU) under one interface because real agent workloads need GPUs, Android devices, or long-running stateful sessions that Firecracker can't handle. They threw out Kubernetes and wrote their own scheduler, because every off-the-shelf orchestrator assumes ephemeral, stateless workloads, and sandboxes are neither. They spin up 50,000 sandboxes in 70 seconds and have a customer asking for 5,000,000 concurrent.

The most contrarian forecast: a CPU shortage is coming. Reinforcement learning has driven most model progress for the last 18-plus months, and RL runs need tens of thousands of CPU sandboxes per cycle so GPU utilization stays maxed. Citing [[人物_Dylan_Patel]] and [[公司_SemiAnalysis]], Burazin says we may be out of CPUs by October. His non-financial-advice corollary: take a hard look at Intel.

He closes with a quieter warning: today's transformers aren't necessarily the end state. Wetware experiments and biological-brain simulations exist; if any of those become viable substrates, the bets every infra company is making (including his own) change overnight.

> [!tldr] 核心要点
> 每一个 AI agent 都需要自己的电脑(也就是 sandbox),自主 AI 下一个基础设施瓶颈不是 GPU,而是 CPU。

[[人物_Ivan_Burazin]] 是 [[公司_Daytona]] 的创始人兼 CEO,这家公司是当下 agent 基础设施领域被讨论最多的初创团队之一。他的核心论点很简单:agent 本质上就是数字化的知识工作者,而任何知识工作者要做事,都需要一台电脑。

> [!quote] Ivan Burazin
> "When I think about agents, I think of them as digital knowledge workers. And to do anything as a knowledge worker, you do need a computer ... My argument is that every agent will need at least one sandbox, sometimes more."

他是踩过坑才得出这个结论的。某次准备董事会前,他让 [[产品_Claude]] 去取公司的银行数据,结果模型很自然地开始向他要登录凭证。那一刻让他彻底放弃了"在自己的笔记本上跑 agent"这条路,推着 [[公司_Daytona]] 走向"每个 agent 自带机器、自带账号、连 2FA 电话号都给它配一个"的方向。

之后的几个反共识工程选择,都是从这个框架推出来的。市场上大部分 sandbox 厂商用的是 [[产品_Firecracker]] microVM;[[公司_Daytona]] 在一个统一接口下同时支持四种隔离方式(container、Firecracker、cloud hypervisor、QEMU),因为真实的 agent 负载需要 GPU、Android 设备,或者长时间运行的有状态会话,而这些 Firecracker 都做不到。他们直接扔掉 Kubernetes 自己写了 scheduler,因为市面上现成的调度器都默认任务是 ephemeral、stateless 的,而 sandbox 两者都不是。Daytona 能在 70 秒内拉起 5 万个 sandbox,客户的并发需求已经报到 500 万。

最反共识的判断是:CPU 短缺正在路上。过去 18 个多月模型的大部分进展来自 RL,而 RL 训练一轮就要拉起几万个 CPU sandbox,只为了让 GPU 利用率不掉下来。他引用 [[人物_Dylan_Patel]] 和 [[公司_SemiAnalysis]] 的报告:可能十月就不够 CPU 用了。他不带投资建议地补了一句:那你真应该看看 Intel 的股价。

他最后留下一个比较安静的提醒:今天的 transformer 不一定是终态。湿件、复刻生物大脑的实验都已经存在,任何一种新的底座一旦跑通,所有基础设施公司(包括他自己的)之前下的注都要重新算。

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

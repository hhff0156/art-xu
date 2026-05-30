---
date: 2026-05-27
type: ai-content-item
source_type: podcast
people:
  - 人物_Ivan_Burazin
  - 人物_Dylan_Patel
companies:
  - 公司_Daytona
  - 公司_AWS
  - 公司_Azure
  - 公司_SemiAnalysis
  - 公司_Intel
products:
  - 产品_Claude
  - 产品_Kubernetes
models: []
concepts:
  - 概念_Agent
  - 概念_Sandbox
  - 概念_RL
url: https://www.youtube.com/watch?v=kMXJrzAa5fM
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-26T23:06:18.818Z
placeholder_links: true
---
# [[人物_Ivan_Burazin]] on MAD Podcast — Why AWS and Azure Cannot Run Autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The Takeaway
> Every AI [[概念_Agent]] needs its own computer, and the [[概念_Sandbox]] layer — not the model — is becoming the chokepoint for autonomous AI.

[[人物_Ivan_Burazin]] is the CEO of [[公司_Daytona]], which sells what he calls "composable computers for AI agents" and increasingly powers the agent infrastructure of the labs you read about. His framing is unusually concrete: an [[概念_Agent]] is a digital knowledge worker, and no knowledge worker gets anything serious done without a computer. The moment that crystallized the thesis came from his own board prep — he asked [[产品_Claude]] to fetch data from his bank account and Claude calmly asked for his login.

> [!quote] Ivan Burazin
> I would ask Claude, can you go fetch the data from our bank? And then it was like, oh yeah, just log in and give me access. I will not give you access. Right away fundamentally for me that was like broke the entire thesis of it.

His fix was to give the agent its own [[公司_Daytona]] sandbox, its own bank account, its own phone number for 2FA, and a credit card capped at $100/day — a digital employee with employee-grade limits. That is why he argues [[公司_AWS]] and [[公司_Azure]] cannot run autonomous AI well today: standard clouds use network-attached drives, which are fine for static workloads but break under real agent work at scale. [[公司_Daytona]] uses local CPU, RAM and disk on each machine (tens of millions of IOPS versus hundreds of thousands on network drives), and to make that work they had to throw out [[产品_Kubernetes]] and write their own scheduler.

His most pointed prediction is a coming CPU shortage. Citing a [[公司_SemiAnalysis]] report by [[人物_Dylan_Patel]], he says we may run out of CPUs around October: agents need them, [[概念_RL]] training needs them, and as GPUs get more powerful in parallel they pull more CPU boxes with them. "You should definitely invest in [[公司_Intel]]," he half-jokes. He closes with a humility note worth keeping: he is wary of assuming transformers are the end state, since wetware and replicated insect brains are real research directions, and a new model class that needs less compute would invalidate everyone's current bets, his own included.

> [!tldr] 核心结论
> 每一个 AI [[概念_Agent]] 都需要属于自己的电脑,而真正卡住自主 AI 的不是模型,而是 [[概念_Sandbox]] 这一层。

[[人物_Ivan_Burazin]] 是 [[公司_Daytona]] 的 CEO,这家公司在卖他口中的"给 AI agent 用的可组合电脑",并越来越多地在为你常听到的那些实验室提供 agent 基础设施。他的表述方式异常具体:[[概念_Agent]] 就是一个数字版的知识工作者,任何知识工作者不靠电脑都干不了正经事。让他彻底坚定这个想法的,是他自己准备董事会汇报时的一次经历——他让 [[产品_Claude]] 帮他去银行账户里取数据,Claude 淡定地向他要登录信息。

> [!quote] Ivan Burazin
> 我让 Claude 去银行账户里取数据,它回了一句"好啊,直接登录就行,把权限给我"。我不会给你权限。那一瞬间就把我对这种用法的整个假设彻底推翻了。

他的解法是给 agent 配了一台自己的 [[公司_Daytona]] sandbox、一个属于它自己的银行账户、一个用于 2FA 的电话号码,以及一张每天上限 100 美元的信用卡——一个有员工级权限边界的数字员工。这也是他为什么认为 [[公司_AWS]] 和 [[公司_Azure]] 今天没法很好地跑自主 AI:标准公有云用的是网络挂载硬盘,对静态负载没问题,但 agent 一旦上规模真正干活,这套架构就崩了。[[公司_Daytona]] 在每台机器上直接用本地的 CPU、内存和硬盘(IOPS 是几千万级,而网络盘只有几十万级),为此他们把 [[产品_Kubernetes]] 抛掉,自己写了一套调度器。

他最尖锐的一个预测是 CPU 即将短缺。他引用 [[公司_SemiAnalysis]] 的 [[人物_Dylan_Patel]] 的报告,说大概在十月前后 CPU 就会不够用:agent 要用,[[概念_RL]] 训练要用,GPU 越强、能并行带动的 CPU 盒子也越多。"你真的应该买点 [[公司_Intel]] 股票",他半开玩笑地说。他最后留了一句值得收下的克制话:他不敢假设 transformer 就是终点——wetware、复制昆虫大脑这些方向都是真实在做的研究,如果未来出现一种需要更少算力的新模型,所有人现在押的注、包括他自己的,都得重新算([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))。

---

## 来源

- 原文链接: https://www.youtube.com/watch?v=kMXJrzAa5fM
- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

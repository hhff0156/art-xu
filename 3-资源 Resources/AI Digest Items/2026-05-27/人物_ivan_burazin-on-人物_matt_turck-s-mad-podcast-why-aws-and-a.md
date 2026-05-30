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
  - 公司_SemiAnalysis
products:
  - 产品_CodeAnywhere
  - 产品_Kubernetes
models: []
concepts:
  - 概念_Sandbox
  - 概念_Agent
  - 概念_RL
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-26T23:54:32.927Z
placeholder_links: true
---
# [[人物_Ivan_Burazin]] on [[人物_Matt_Turck]]'s MAD Podcast — *Why AWS and Azure Cannot Run Autonomous AI* ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr]
> **The Takeaway:** Every AI agent will need at least one [[概念_Sandbox]] — its own computer — and the hyperscalers' stateless, slow-starting infrastructure is the wrong shape for the job.

[[公司_Daytona]] CEO [[人物_Ivan_Burazin]] has been building developer tools for sixteen years (he started [[产品_CodeAnywhere]] in 2009, roughly a decade and a half before its moment). His core argument: an [[概念_Agent]] is a *digital knowledge worker*, and any sophisticated knowledge worker needs a computer. The shift from chat to action means we need millions of cheap, stateful Linux / Windows / Mac / Android boxes — and the [[公司_AWS]] and [[公司_Azure]] stack was built for the opposite world: stateless web apps you do *not* want changing on the fly. As he puts it, a truck factory and a sports car factory have four wheels in common and almost nothing else.

The technical reveal that justifies the title: [[公司_Daytona]] threw out [[产品_Kubernetes]] and wrote their own scheduler, because off-the-shelf orchestrators were built for ephemeral, Lambda-style workloads, not the long-running, snapshot-able, stateful sandboxes agents actually need. Their sandboxes spin up in **60 milliseconds** and they can launch 50,000 in 70 seconds, with customers running billions per day. For [[概念_RL]] researchers, every CPU-sandbox spin-up delay is a GPU idling — and GPUs are the expensive thing.

A few non-obvious points worth keeping:

- **Memory is not solved.** The state of the art is "dump things into MD files." Models do not actually learn on the job — "you do something five times and it can mess up the sixth time, literally every single time."
- **The CPU shortage is coming.** [[人物_Dylan_Patel]] and [[公司_SemiAnalysis]] modeled "no more CPUs around October." Agents and RL both need huge CPU fleets just to keep GPUs hot.
- **Go-to-market = experience, not features.** Burazin runs zero salespeople and drives growth through events, X, and obsessive support response times. His framework: awareness → preference → deterministic differentiators (e.g. FedRAMP). If features are equal, the job is making people prefer you.
- **Do not bet on the architecture.** "I really really don't think [today's transformer stack] is the end state." Wetware experiments and biologically-inspired alternatives could reshape every assumption.

> [!quote]
> *"We are a part of this like super cycle right now, and the super cycle does not last forever. So if you're gonna pause by the super cycle, you are ceding market — that is what you're doing."* — [[人物_Ivan_Burazin]]

[[公司_Daytona]] CEO [[人物_Ivan_Burazin]] 做开发者工具已经 16 年(他 2009 年就开始做 [[产品_CodeAnywhere]],比真正的市场窗口早了整整十多年)。他的核心论点:[[概念_Agent]] 本质上是一个*数字知识工作者*,任何"做正经事"的知识工作者都需要一台电脑。从聊天到行动的转变,意味着我们需要数以百万计的、廉价、可销毁、有状态的 Linux / Windows / Mac / Android 机器 —— 而 [[公司_AWS]] 和 [[公司_Azure]] 的栈是为相反的世界打造的:无状态的 Web 应用,而且你**不希望**它们运行过程中被改动。他打了个比方:卡车厂和跑车厂只有"四个轮子"这一个共同点,其余的架构完全不一样。

支撑标题的技术故事是:[[公司_Daytona]] 直接放弃了 [[产品_Kubernetes]],自己写了调度器。因为现成的编排器是为 Lambda 那种 ephemeral 工作负载设计的,不是为 agent 实际需要的"长生命周期、可快照、有状态"沙盒设计的。他们的沙盒**60 毫秒**冷启动,70 秒内能拉起 5 万个,有客户一天用掉几十亿个。对 [[概念_RL]] 研究者来说,CPU 沙盒每多一秒冷启动,就意味着 GPU 多空闲一秒 —— 而 GPU 才是真正贵的东西。

几个值得记住的、不那么显然的观点:

- **记忆问题还没解决。** 当下的 SOTA 就是"把东西丢进 markdown 文件"。模型其实并不会在工作中学习 —— "同一件事让它做五次都对,第六次照样会搞砸,每次都这样。"
- **CPU 短缺正在路上。** [[人物_Dylan_Patel]] 和 [[公司_SemiAnalysis]] 测算大约在 10 月就"没 CPU 可买了"。Agent 和 RL 都需要海量 CPU 集群来喂饱 GPU。
- **Go-to-market 拼的是体验,不是 feature。** Burazin 团队零销售,增长靠线下活动、X、以及极致的客户响应速度。他的框架是:awareness → preference → 确定性差异化(比如 FedRAMP)。功能相当时,核心任务就是让用户偏好你。
- **别赌当前的架构是终局。** "我真的、真的不认为(今天的 transformer 栈)是最终形态。" 类脑湿件实验、生物启发的替代方案,都可能颠覆现在所有的假设。

> [!quote]
> *"我们正处在一个超级周期里,而超级周期不会一直持续。所以如果你在这个超级周期里选择暂停,那你就是在拱手让出市场 —— 你做的就是这件事。"* —— [[人物_Ivan_Burazin]]

#ai/agents #ai/infrastructure #ai/sandbox

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

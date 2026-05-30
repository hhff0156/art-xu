---
date: 2026-05-27
type: ai-content-item
source_type: podcast
people:
  - 人物_Matt_Turck
  - 人物_Ivan_Burazin
companies:
  - 公司_AWS
  - 公司_Microsoft_Azure
  - 公司_Daytona
  - 公司_Intel
products:
  - 产品_SysBox
models: []
concepts:
  - 概念_Sandbox
  - 概念_Kubernetes
  - 概念_Firecracker
  - 概念_MCP
  - 概念_Harness
  - 概念_RL
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-27T00:16:41.657Z
placeholder_links: true
---
# [[人物_Matt_Turck]] × [[人物_Ivan_Burazin]]: Why [[公司_AWS]] and [[公司_Microsoft_Azure]] Cannot Run Autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The Takeaway
> Every AI agent will need at least one [[概念_Sandbox]] — and hyperscalers can't deliver it, because their entire stack was built for stateless web apps, not for stateful, long-running digital workers.

[[人物_Ivan_Burazin]] is the CEO of [[公司_Daytona]], one of the most-talked-about startups in agent infrastructure, and the arc of his career *is* the story: 2009's cloud-IDE attempt with his co-founder was a decade and a half too early, and the same thesis applied to agents is now landing right on time. His core claim is brutally simple — "every agent will need at least one sandbox, sometimes more" — and his most contrarian read is that the hyperscalers are the wrong place to build it.

Why? [[公司_AWS]], [[公司_Microsoft_Azure]], and the rest were engineered for stateless deployment: websites and apps you do *not* want mutating on the fly. Agents are the opposite — stateful, long-running, sometimes millions concurrent. His truck-versus-sports-car analogy: same four wheels and an engine, completely different chassis. So [[公司_Daytona]] threw out [[概念_Kubernetes]] and wrote their own scheduler, spinning up [[概念_Sandbox]]es in ~60ms, 50,000 of them in 90 seconds, and serving customers with usage running into the billions per day. They also support multiple isolation primitives behind one interface — [[概念_Firecracker]], cloud hypervisor, QEMU, hardened Docker via [[产品_SysBox]] — because GPU-attached or Android-inside sandboxes need things Firecracker simply can't provide.

The framing that lands hardest is the digital-worker analogy. Models are the brain, [[概念_Sandbox]]es are the computer, [[概念_MCP]] tools and headless utilities are the hands, the [[概念_Harness]] is the shaping in between. Memory and on-the-job learning are the still-unsolved seats. [[人物_Ivan_Burazin]] admits markdown files as memory feel "quite trivial for the problem," but says solving it is outside [[公司_Daytona]]'s mandate; he reserves more worry for the fact that models don't actually learn after deployment — "it is sort of weird to work with someone that actually doesn't get smarter."

He closes with a forecast worth pinning: a CPU shortage may be the *next* bottleneck. Now that [[概念_RL]] drives most model progress, more powerful GPUs parallelize across more CPU-side sandboxes; he cites Dylan Patel's SemiAnalysis flagging the crunch arriving as early as October. ("Not financial advice," he adds, "you should invest in [[公司_Intel]].")

> [!quote]
> "I would ask Claude, can you go fetch the data from our bank? And then it was like, oh yeah, just log in and give me access. I will not give you access. Right away fundamentally for me that was like broke the entire thesis of it. So you give it its own machine."

https://www.youtube.com/watch?v=kMXJrzAa5fM

> [!tldr] 一句话总结
> 每个 AI agent 都至少需要一个 [[概念_Sandbox]] —— 而 hyperscaler 给不了,因为它们整套架构都是为无状态网站而生,不是为有状态、长跑型的"数字员工"。

[[人物_Ivan_Burazin]] 是 [[公司_Daytona]] 的 CEO,这家公司在 agent 基础设施圈里几乎是被点名最多的之一。他和联合创始人 2009 年就在做 cloud IDE,只是早了十五年;同一个 thesis 套到 2026 年的 agent,正好踩点。他的核心结论非常直接:"每个 agent 至少需要一个 [[概念_Sandbox]],有时候不止一个。"而他最反共识的判断是 —— 这件事不能交给 hyperscaler 来做。

为什么?[[公司_AWS]]、[[公司_Microsoft_Azure]] 这些巨头的整套架构,都是为无状态部署而生:像 eBay 这种 web app 你绝对不希望它在运行时被改。Agent 恰好相反 —— 有状态、长跑,有时还要并发上百万。他用一个"卡车 vs 跑车"的比喻总结:都是四个轮子加一台发动机,底盘完全是两种东西。所以 [[公司_Daytona]] 干脆把 [[概念_Kubernetes]] 扔了,自己写 scheduler,做到 ~60ms 启动一个 [[概念_Sandbox]],90 秒可以起 50,000 个,有客户日用量级到百亿。他们也在一套统一接口下同时支持多种隔离原语:[[概念_Firecracker]]、cloud hypervisor、QEMU、被 [[产品_SysBox]] 加固过的 Docker —— 因为带 GPU 或者要在沙箱里跑 Android 的场景,Firecracker 根本搞不定。

最打动人的还是那个"数字员工"的比喻。模型是大脑,[[概念_Sandbox]] 是电脑,[[概念_MCP]] 工具和 headless 工具集是手,[[概念_Harness]] 则是中间那一层"塑形"。记忆和"在工作中学习"这两把椅子还空着。[[人物_Ivan_Burazin]] 自己也承认,用 markdown 文件做 memory 看起来对这个问题"过于轻量",但解 memory 不是 [[公司_Daytona]] 的本职。他更担心的是另一件事:模型部署之后根本不会再学习 ——"和一个永远不会变聪明的人共事,本身就挺奇怪的。"

结尾他抛了一个值得留意的预测:下一个瓶颈可能是 CPU 短缺。在 [[概念_RL]] 范式下,更猛的 GPU 会并行调度更多 CPU 侧的沙箱;他引用了 Dylan Patel 的 SemiAnalysis,时间点甚至可能早到 10 月。他还半玩笑半认真地补了一句:"不是投资建议哈,你真应该看看 [[公司_Intel]] 的股价。"

> [!quote]
> "我让 Claude 去帮我拉银行的数据,它说'好啊,你登录一下让我访问就行'。我说不,我不会给你访问权限。在那一刻,整个 thesis 就在我脑子里被击穿了 —— 所以你得给它一台它自己的机器。"

https://www.youtube.com/watch?v=kMXJrzAa5fM

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

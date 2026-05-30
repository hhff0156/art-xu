---
date: 2026-05-27
type: ai-content-item
source_type: podcast
people:
  - 人物_Ivan_Burazin
companies:
  - 公司_Daytona
products:
  - 产品_Claude
models: []
concepts:
  - 概念_Agent
  - 概念_Sandbox
  - 概念_RL
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-27T00:09:47.785Z
placeholder_links: true
---
# [[人物_Ivan_Burazin]] ([[公司_Daytona]] CEO) on The MAD Podcast — Why AWS and Azure Cannot Run Autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The Takeaway
> Every [[概念_Agent]] is a digital knowledge worker, and like any knowledge worker it needs its own computer — a [[概念_Sandbox]]. The hyperscalers can't supply that primitive because their entire stack was built for the opposite job: stateless, predictable apps, not stateful, mutating, long-running agent workloads. The next squeeze isn't GPUs — it's CPUs.

[[公司_Daytona]] CEO [[人物_Ivan_Burazin]] is one of the people building the missing layer underneath the agent stack. His core argument is deceptively simple: agents are digital knowledge workers, and to do anything substantive a knowledge worker needs a computer. So every agent needs at least one sandbox — sometimes many. The reason this matters now is that the hyperscalers' architecture is fundamentally wrong for it. AWS, Azure, GCP were built for stateless, slow-changing app workloads (the truck); agent workloads are stateful, fast, mutating (the sports car). Same chassis, completely different vehicle.

His most personal example for why agents need their own machine: when he asked [[产品_Claude]] to fetch his bank data for a board meeting, Claude asked him to log in and hand over access. "I will not give you access. Right away fundamentally for me that was like broke the entire thesis of it." So he gave the agent its own [[公司_Daytona]] account, its own phone number for 2FA, its own credit card with a $100/day limit — a digital employee with its own laptop.

The technical surface area he walks through is unusually concrete. [[公司_Daytona]] spins up a sandbox in ~60 milliseconds and can launch 50,000 in 70 seconds; some customers run billions per day. The reason speed matters isn't UX — it's [[概念_RL]] economics: GPUs must never idle while the CPU-side sandboxes flip between training runs. Most sandbox providers are stuck on Firecracker micro-VMs; Daytona built its own scheduler so it can mix Firecracker, cloud hypervisor and QEMU per use case (need a GPU or an Android device? Firecracker can't do it). And unlike standard clouds they use the server's local CPU+RAM+disk instead of network drives — orders of magnitude more IOPS, at the cost of much harder operational management.

The closing prediction is the contrarian one. Everyone is focused on the GPU shortage; Burazin says the next shortage is CPUs, because every agent needs one and [[概念_RL]] training amplifies the demand. Semianalysis' Dylan Patel has already written it up. And the deeper hedge: he doesn't believe transformers are the end state — wetware experiments where biological neurons learn to play Doom, fly-brain emulations — these hint that "all our bets, yours and ours, are very very different" if the next generation of intelligence doesn't look like the current one.
- https://www.youtube.com/watch?v=kMXJrzAa5fM

> [!tldr] 核心要点
> 每一个 [[概念_Agent]] 都是数字知识工作者,而知识工作者要做事,就需要自己的电脑——也就是 [[概念_Sandbox]]。Hyperscaler(AWS/Azure 这类)没办法提供这个 primitive,因为他们整个技术栈是为相反的工作设计的:无状态、可预测的应用,而不是有状态、不断变化、长时间运行的 agent 工作负载。下一个稀缺资源不是 GPU,而是 CPU。

[[公司_Daytona]] CEO [[人物_Ivan_Burazin]] 是正在为 agent 栈补全底层的少数人之一。他的核心论点看似简单:agent 是数字知识工作者,而知识工作者要做任何实质性的事情都需要一台电脑。所以每个 agent 都至少需要一个 sandbox,有时候要好几个。这件事现在变得重要的原因是,hyperscaler 的架构从根本上就不适合干这个。AWS、Azure、GCP 是为无状态、变化缓慢的应用负载设计的(卡车);agent 的负载是有状态、高速、不断变化的(跑车)。底盘一样,完全不同的车。

他自己最私人化的例子:某次准备董事会汇报,他让 [[产品_Claude]] 去拉银行数据,Claude 让他登录账号、把访问权交给它。"I will not give you access. 这件事当下就在根本上击碎了我对这件事的整个 thesis。" 于是他给 agent 配了一个独立的 [[公司_Daytona]] 账号、一个能收 2FA 的独立手机号、一张每天限额 100 美金的信用卡——一个有自己电脑的数字员工。

他讲到的技术细节非常具体。[[公司_Daytona]] 启动一个 sandbox 大约 60 毫秒,70 秒能拉起 5 万个;有客户一天跑几十亿个。速度重要的原因不是用户体验,而是 [[概念_RL]] 的经济学:GPU 不能闲着,CPU 侧的 sandbox 必须在训练任务之间快速切换。大多数 sandbox 厂商只能跑 Firecracker 微 VM;Daytona 自己写了 scheduler,可以按场景混用 Firecracker、cloud hypervisor 和 QEMU(要 GPU 或 Android 设备?Firecracker 根本搞不定)。和标准云不同,他们直接使用服务器本地的 CPU+RAM+硬盘,而不是网络盘,IOPS 高出几个数量级,代价是运维难度大很多。

收尾的预测才是真正反共识的部分。所有人都盯着 GPU 短缺;Burazin 说下一个短缺是 CPU,因为每个 agent 都要用一个,而 [[概念_RL]] 训练会进一步放大需求。Semianalysis 的 Dylan Patel 已经写过报告。更深一层的对冲是:他并不相信 transformer 就是终点——生物神经元学着玩 Doom 的湿件实验、果蝇脑的数字复刻——这些都在暗示,如果下一代智能长得和现在不一样,"你和我现在押的所有注,会完全不是同一回事。"
- https://www.youtube.com/watch?v=kMXJrzAa5fM

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

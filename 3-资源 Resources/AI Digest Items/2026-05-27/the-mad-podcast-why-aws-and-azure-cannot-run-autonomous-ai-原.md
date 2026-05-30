---
date: 2026-05-27
type: ai-content-item
source_type: podcast
people:
  - 人物_Ivan_Burazin
  - 人物_Dylan_Patel
companies:
  - 公司_Daytona
  - 公司_Replit
  - 公司_OpenAI
  - 公司_SemiAnalysis
products:
  - 产品_Kubernetes
  - 产品_Firecracker
models: []
concepts:
  - 概念_Agent
  - 概念_Sandbox
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-26T23:31:31.874Z
placeholder_links: true
---
# The MAD Podcast — Why AWS and Azure Cannot Run Autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The Takeaway
> Every AI [[概念_Agent]] needs its own computer, a stateful isolated [[概念_Sandbox]], and the hyperscalers can't deliver it because they were architected for stateless web apps, not for digital workers that must persist, fork, snapshot, and run for days.
>
> 每个 AI [[概念_Agent]] 都需要自己的电脑,也就是一个有状态、隔离的 [[概念_Sandbox]];这件事 AWS、Azure 这些 hyperscaler 是干不了的,因为它们的底层是为无状态 web app 设计的,不是给那些得长期存在、能 fork、能 snapshot、能跑好几天的 digital worker 准备的。

[[人物_Ivan_Burazin]], CEO of [[公司_Daytona]], spent sixteen years building developer tooling. First it was the cloud IDE CodeAnywhere (a [[公司_Replit]] before Replit, a decade too early), now it's the [[概念_Sandbox]] layer running underneath [[公司_OpenAI]]'s Agents SDK and most well-known [[概念_Agent]] products. His core argument is that an agent is a "digital knowledge worker," and any knowledge worker needs a computer for non-trivial work. The public clouds were built for the opposite shape of workload, stateless web apps that should never change on the fly. [[公司_Daytona]] had to throw out [[产品_Kubernetes]] and write their own scheduler because nothing off the shelf supports millions of stateful, long-lived, sub-second-cold-start machines.

[[公司_Daytona]] 的 CEO [[人物_Ivan_Burazin]] 在开发者工具这个赛道做了十六年。最早做的是 cloud IDE CodeAnywhere(基本上是早了十年的 [[公司_Replit]]),现在则是在做跑在 [[公司_OpenAI]] Agents SDK 之下、以及绝大多数知名 [[概念_Agent]] 产品之下的 [[概念_Sandbox]] 层。他的核心观点是:agent 就是一个"数字知识工作者",任何知识工作者要干像样的活就得有台电脑。问题在于,public cloud 当年是为完全相反形状的 workload 设计的,是给那种永远不应该在运行中改变的无状态 web app 准备的。[[公司_Daytona]] 不得不把 [[产品_Kubernetes]] 丢掉、重写自己的 scheduler,就是因为现成的东西没有一个能支撑成百万台、长时间运行、又要秒级冷启动的有状态机器。

Burazin is unromantic about the rest of the agent stack: memory is mostly dumping markdown files, and models don't actually learn on the job, so "you do something five times and it can mess up... literally screws up the sixth time." [[公司_Daytona]] spins a [[概念_Sandbox]] in 60 milliseconds and was recently asked to support five million concurrent sandboxes. Most providers use [[产品_Firecracker]] micro VMs (the engine behind AWS Lambda), but Firecracker can't attach GPUs or run Windows or Android, so Daytona transparently mixes Firecracker, cloud hypervisor, QEMU, and SysBox-hardened Docker depending on the use case.

Burazin 对 agent stack 的其它部分也不带滤镜:所谓 memory,目前主要就是把东西丢进 markdown 文件;而 model 在工作过程中其实并不会学习,所以"同一件事它可以成功五次,第六次就翻车"。[[公司_Daytona]] 现在能在 60 毫秒内拉起一个 [[概念_Sandbox]],最近还收到了一个要求支撑五百万并发 sandbox 的请求。大多数同行用的是 [[产品_Firecracker]] micro VM(也就是 AWS Lambda 背后的那套),但 Firecracker 没法接 GPU,也跑不了 Windows、Android;所以 Daytona 在底层透明地混用 Firecracker、cloud hypervisor、QEMU 和经过 SysBox 加固的 Docker,按 use case 自动挑。

His sharpest anecdote captures why agents need their own machine, not yours.

> [!quote] Ivan Burazin
> I would ask Claude, can you go fetch the data from our bank? And then it was like, oh yeah, just log in and give me access. I'm like, log in and give me a no. I will not give you access. Right away fundamentally for me that was like broke the entire thesis of it.

His fix: give the agent its own [[公司_Daytona]] account, its own phone number for 2FA, and a credit card with a $100 / day cap. The agent becomes a digital employee with its own identity, not a guest on yours.

他最有画面感的一段故事,正好说明为什么 agent 应该用自己的电脑、而不是你的。

> [!quote] Ivan Burazin
> 我让 Claude 帮我去拿银行的数据。它就来了句:"行啊,你登录一下,把权限给我。" 我说:登录、把权限给你?不行,我不会给你权限。那一刻对我来说,这件事整个 thesis 就崩了。

他的解决方案是:给 agent 配它自己的 [[公司_Daytona]] 账号、自己的手机号用来做 2FA、再加一张每天 100 美元上限的信用卡。这样 agent 就变成了一个有自己身份的"数字员工",而不是借住在你身份下的客人。

Two contrarian predictions worth holding onto. First, the next bottleneck is CPUs, not GPUs. [[人物_Dylan_Patel]] and [[公司_SemiAnalysis]] have put the exhaustion point around October, because RL training and agent fleets both burn CPU machines at scale. Second, the transformer is probably not the end state: Burazin points to wetware experiments (lab-grown human neurons learning to play Doom, a fly brain replicated in silicon) and is openly wary that "this is not the end all," which would change every bet currently being made. #ai/infra #ai/agents #ai/sandbox

还有两个反共识预测值得记下来。第一,下一个瓶颈不是 GPU,而是 CPU;[[人物_Dylan_Patel]] 和 [[公司_SemiAnalysis]] 把耗尽时间点估在十月前后,因为 RL 训练和大规模 agent 集群同时都在大量吃 CPU 机器。第二,transformer 大概不是终点;Burazin 提到了 wetware 那一类实验(实验室培养的人类神经元学会玩 Doom、苍蝇的大脑被在硅片上复制出来),并明确表示"这不会是终态",一旦真的换底层,现在所有人正在押的赌注都得重算。 #ai/infra #ai/agents #ai/sandbox

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

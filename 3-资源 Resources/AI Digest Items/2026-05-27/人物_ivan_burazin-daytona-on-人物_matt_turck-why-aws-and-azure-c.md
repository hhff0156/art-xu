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
  - 公司_FirstMark
  - 公司_SemiAnalysis
products:
  - 产品_Kubernetes
  - 产品_Claude
  - 产品_Firecracker
models: []
concepts:
  - 概念_Sandbox
  - 概念_MCP
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-26T23:40:26.111Z
placeholder_links: true
---
# [[人物_Ivan_Burazin]] (Daytona) on [[人物_Matt_Turck]] — why AWS and Azure cannot run autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The takeaway
> Every agent needs at least one [[概念_Sandbox]], and the cloud built for stateless web apps cannot be the cloud that runs agents — which is why [[公司_Daytona]] threw out [[产品_Kubernetes]] and wrote its own scheduler.

[[公司_Daytona]] CEO [[人物_Ivan_Burazin]] sits with [[公司_FirstMark]]'s [[人物_Matt_Turck]] to explain why *"every agent will need at least one sandbox, sometimes more."* The mental model: agents are digital knowledge workers, and like any knowledge worker they need their own computer to do anything sophisticated. The hook is a lived-experience anecdote — Burazin asked [[产品_Claude]] to pull data from his bank, and Claude asked for his login. *"Log in and give me a — no. I will not give you access. Right away fundamentally for me that broke the entire thesis."* The fix: give the agent its own [[公司_Daytona]] account, its own phone number for 2FA, its own credit card with a daily cap, and let it operate only inside an isolated sandbox.

The technical case is that the hyperscalers were built for stateless workloads — the eBay engineer who doesn't want the website mutating on the fly. Agents need the opposite: stateful, long-running, fast-spinning compute that can pause, snapshot, fork and resume. [[公司_Daytona]] spins up in 60ms, can launch 50,000 sandboxes in 70 seconds, and is fielding requests for 5 million concurrent. To get there they discarded [[产品_Kubernetes]] and wrote their own scheduler, then layered four different isolation backends ([[产品_Firecracker]], cloud hypervisor, QEMU, hardened containers) so a single API can serve Linux / Windows / Mac / Android / GPU sandboxes depending on workload. They also keep CPU, RAM and disk co-located on each host (tens of millions of IOPS vs hundreds of thousands with network storage), at the cost of much harder recovery when a node dies.

The walk-through of the agent stack covers models, sandboxes, tools / [[概念_MCP]], memory, orchestration and observability. Burazin's most contrarian beats: memory today is still *"just dumping things into .md files and compressing"*; models **don't actually learn on the job**, which is a fundamental unsolved blocker (*"it is sort of weird to work with someone that actually doesn't get smarter"*); and he is openly skeptical that today's transformer is the end state, pointing at wetware experiments — fly brains replicated in silicon — as hints that a different architecture could rewrite every infrastructure bet downstream. He also surfaces a non-obvious near-term constraint: a [[公司_SemiAnalysis]] report from [[人物_Dylan_Patel]]'s team projects a CPU shortage potentially as early as October, because agents are consuming CPU sandboxes at a rate nobody priced in while everyone was worried about GPUs.

The go-to-market detour is worth its own listen for technical founders. Sixteen years of running developer conferences taught him to break "experience" into incentives across speakers, audience and sponsors; the same playbook now drives [[公司_Daytona]]'s entire GTM (no salespeople, dinners and meetups instead of outbound), built around three levers — awareness, preference, and deterministic must-haves like FedRAMP. His support philosophy is just as concrete: respond fast, set an expected resolution time, then proactively message a new ETA *before* the customer notices a slip. *"You thought about it before they thought about it."*

[[公司_Daytona]] CEO [[人物_Ivan_Burazin]] 在 [[公司_FirstMark]] 的 [[人物_Matt_Turck]] 的 podcast 上,解释为什么"每个 agent 至少需要一个 sandbox,有时还不止一个"。他的心智模型是:agent 就是数字版的 knowledge worker,而任何 knowledge worker 想做稍微复杂一点的事都需要一台自己的电脑。让人记得住的钩子是他亲身的故事 — 他让 [[产品_Claude]] 去银行账户里拉一份数据,Claude 直接开口要他的登录账号。"登进去再给你账号,不可能。这一下就把整个 thesis 给戳穿了。" 解法:给 agent 配一个自己的 [[公司_Daytona]] 账号、一个自己的手机号(用来 2FA)、一张设了日额度的信用卡,然后只允许它在隔离的 sandbox 里跑。

技术层面他的论点是:hyperscaler 是为 stateless 工作负载设计的 — 类比一个 eBay 的工程师不希望网站在用户访问的时候随时变。但 agent 需要的恰好相反:stateful、长时间运行、能秒级冷启动、能 pause / snapshot / fork / resume 的算力。[[公司_Daytona]] 60ms 启动一个 sandbox,70 秒能拉起 50,000 个,目前已经有 500 万并发的需求摆在桌上。为了做到这点他们扔掉了 [[产品_Kubernetes]],自己写了 scheduler,再在下面铺四种 isolation backend([[产品_Firecracker]]、cloud hypervisor、QEMU、加固过的容器),让一个 API 就能根据工作负载分别交付 Linux / Windows / Mac / Android、甚至带 GPU 的 sandbox。他们还把 CPU、RAM 和磁盘都放在同一台机器上(IOPS 是 tens of millions 级别,而走 network storage 只有 hundreds of thousands),代价是节点挂掉时恢复要复杂得多。

agent stack 的拆解涵盖 model、sandbox、tool / [[概念_MCP]]、memory、orchestration 和 observability。Burazin 最反共识的几个判断:今天的 memory 还停留在"把东西扔进 .md 文件再做压缩"的水平;model **根本不会在工作中学习**,这是一个底层未解的瓶颈("跟一个根本不会变聪明的同事一起工作其实挺怪的");他也公开怀疑今天的 transformer 是不是终局,引用了苍蝇脑被复制到电脑里这种 wetware 的实验,暗示一旦底层架构换掉,所有这套基础设施的押注都得重来。他还点出一个被严重低估的近期约束:[[公司_SemiAnalysis]]([[人物_Dylan_Patel]] 团队)那份报告判断,大约 10 月可能就会出现 CPU 短缺 — 因为 agent 正在以一个完全没被 price in 的速度吃掉 CPU sandbox,而过去所有人都只盯着 GPU。

go-to-market 那一段对技术型创始人单独值得听。16 年办 developer 大会的经验,让他学会把"体验"拆成 speaker / audience / sponsor 三方之间的激励问题。同一套方法论现在驱动 [[公司_Daytona]] 整个 GTM(没有 salesperson,用饭局和 meetup 取代 outbound),核心抓三件事 — awareness、preference,以及像 FedRAMP 这种"只有你能给"的确定性筹码。他对 customer support 的哲学一样朴素直接:第一时间响应,给一个预期解决时间,然后在客户察觉到延迟之前就主动给一个新的 ETA。"在他们想到这件事之前,你已经替他们想过了。"

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

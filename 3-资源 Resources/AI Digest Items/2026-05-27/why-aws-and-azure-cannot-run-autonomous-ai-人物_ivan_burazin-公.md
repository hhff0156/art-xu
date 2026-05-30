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
products:
  - 产品_Claude
  - 产品_Kubernetes
  - 产品_Firecracker
models: []
concepts:
  - 概念_Sandbox
  - 概念_Agent
  - 概念_RL
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-27T00:23:36.413Z
placeholder_links: true
---
# Why AWS and Azure Cannot Run Autonomous AI — [[人物_Ivan_Burazin]] ([[公司_Daytona]]) on The MAD Podcast ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The Takeaway
> Every autonomous AI agent needs its own computer, and the [[公司_AWS]]/[[公司_Azure]] hyperscaler stack was architected for stateless web apps, which is exactly the wrong shape for stateful, long-running agents.

[[公司_Daytona]] CEO [[人物_Ivan_Burazin]] has spent sixteen years building developer-tools startups, and his pitch for why [[概念_Sandbox]] suddenly matters cuts through the hype: an [[概念_Agent]] is just a digital knowledge worker, and knowledge workers need a computer. The moment he realized this was when he asked [[产品_Claude]] to pull a board report from his bank and Claude asked for his login. He refused, gave the agent its own [[公司_Daytona]] sandbox, its own phone number for 2FA, and its own scoped bank account. That broke the thesis that agents should run on your laptop and forced him to treat each agent like a digital employee with bounded blast radius.

The contrarian claim is structural: hyperscalers were built for stateless apps that don't change on the fly, but a sandbox is the opposite, stateful, fork-able, snapshot-able, sometimes alive for 24+ hours. [[产品_Kubernetes]] and off-the-shelf schedulers assume Lambda-style ephemerality, so [[公司_Daytona]] threw them out and wrote their own. The result: 60ms cold starts, 50,000 sandboxes spun up in 70 seconds, and one prospective customer asking for 5 million concurrent. Different workloads need different primitives, [[产品_Firecracker]] micro-VMs for speed, QEMU for GPU or Android, hardened containers for density, all behind one interface.

Burazin's GTM lesson for technical founders is equally specific: awareness, preference, and a deterministic must-have are the three reasons anyone picks your product, and most engineering-led teams ignore the first two. He runs zero salespeople, treats response latency as a brand, and credits a single semi-viral holiday tweet ("if you're taking a break these holidays, you're NGMI") with proving that even people who hate your take will become customers if they need the product.

He closes with a forecast worth flagging: thanks to [[概念_RL]] and agent fleets, the world may hit a CPU shortage as severe as the GPU one, [[人物_Dylan_Patel]]'s [[公司_SemiAnalysis]] put a marker around October.

> [!quote] Ivan Burazin
> "When I think about agents, I think of them as digital knowledge workers. And to do anything as a knowledge worker, you do need a computer. My argument is that every agent will need at least one sandbox, sometimes more."

[[公司_Daytona]] CEO [[人物_Ivan_Burazin]] 在 developer tools 领域做了十六年,他对"为什么 [[概念_Sandbox]] 现在突然重要"的解释直接绕开了流行话术:[[概念_Agent]] 本质上就是一个 digital knowledge worker,而 knowledge worker 是要用电脑的。他真正想明白这件事是有一次让 [[产品_Claude]] 帮他从公司的银行拉一份董事会报告,Claude 居然让他把账号密码交出来。他当场拒绝,转而给 agent 一个独立的 [[公司_Daytona]] sandbox、一个独立的 2FA 手机号、一个独立且受限的银行账号,像对待一个数字员工一样,把 blast radius 限制住。

他真正的反直觉判断是结构性的:hyperscaler 当年是为 stateless、不能在运行中乱改的 web app 设计的,而 sandbox 完全相反:有状态、可 fork、可 snapshot,有时候还要连续跑 24 小时以上。[[产品_Kubernetes]] 和现成的 scheduler 默认 Lambda 式的短命任务,所以 [[公司_Daytona]] 干脆把它们扔了,自己写了一套调度器。结果是冷启动 60ms,70 秒内拉起 5 万个 sandbox,某位潜在客户甚至上门要 500 万 concurrent。不同 workload 配不同 primitive:速度敏感用 [[产品_Firecracker]] micro-VM,GPU 或 Android 用 QEMU,密度敏感用经过加固的 container,全部藏在同一个对外接口背后。

Burazin 给技术型创始人的 GTM 课同样具体:用户选你的产品只有三个理由,awareness、preference、以及某个对方必须要你独有的确定性,而工程师主导的团队几乎只盯着第三个。[[公司_Daytona]] 没有任何销售,把"客服响应速度"当作品牌的一部分,他把一条假日里半爆的 tweet("如果你今年假期还在休假,you're NGMI")当作一次实验,验证了"哪怕反对你观点的人,只要他们需要你的产品,也会成为客户"。

他最后给了一个值得标记的预测:由于 [[概念_RL]] 和成群的 agent,世界可能很快撞上一波和 GPU 短缺同样严重的 CPU 短缺,[[人物_Dylan_Patel]] 的 [[公司_SemiAnalysis]] 报告把这个时间点放在了大约今年 10 月。

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

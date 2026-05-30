---
date: 2026-05-27
type: ai-content-item
source_type: podcast
people:
  - 人物_Matt_Turck
  - 人物_Ivan_Burazin
  - 人物_Dylan_Patel
companies:
  - 公司_AWS
  - 公司_Azure
  - 公司_Daytona
  - 公司_Semianalysis
  - 公司_Intel
products: []
models: []
concepts:
  - 概念_Sandbox
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-26T23:14:05.114Z
placeholder_links: true
---
# [[人物_Matt_Turck]] interviews [[人物_Ivan_Burazin]] on The MAD Podcast — "Why AWS and Azure Cannot Run Autonomous AI – Ivan Burazin (Daytona)" ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

> [!tldr] The Takeaway
> Every AI agent needs its own dedicated computer (a "sandbox"), and the hyperscalers can't supply it because [[公司_AWS]] and [[公司_Azure]] were architected for stateless web apps, not the stateful, instantly-spawning, long-running workloads agents actually require.

[[人物_Ivan_Burazin]] is the CEO of [[公司_Daytona]], a sandbox infrastructure startup serving long-running agent workloads at the scale of billions of containers per day. His framing: agents are digital knowledge workers, and like human workers they can't get sophisticated work done without a computer. That computer is the [[概念_Sandbox]] — an isolated full machine the agent can install tools on, browse from, and run code in. He learned the security argument the hard way when he asked Claude to fetch bank data during board prep, and the model asked him to just log in and hand over access. That broke the thesis of running agents on his own laptop; now his agent has its own Daytona account, its own phone number for 2FA, and a $100/day credit card.

Why can't [[公司_AWS]] or [[公司_Azure]] just provide this? Because their entire stack was built for stateless deployments. Hyperscaler VMs are slow to spin up, locked to a fixed size after boot, and assume the app shouldn't change on the fly. Daytona spins up a sandbox in 60 milliseconds, can launch 50,000 in 70 seconds, and lets you resize CPU, RAM, and disk while the machine is running. Kubernetes couldn't handle the shape of this workload, so they wrote their own scheduler.

Two counterintuitive takeaways are worth flagging. First: models don't actually learn on the job. Memory and context help, but the underlying model never gets smarter from doing the work. As Burazin puts it, "it is sort of weird to work with someone that actually doesn't get smarter... you do something five times and it can mess up the sixth time." Second: a CPU shortage is coming. Agents consume CPU-bound sandboxes by the millions (one customer wants 5 million concurrent), and [[人物_Dylan_Patel]] at [[公司_Semianalysis]] put a rough date on it — around October. Burazin's only-half-joking suggestion: look at [[公司_Intel]]'s stock price.

https://www.youtube.com/watch?v=kMXJrzAa5fM

[[人物_Ivan_Burazin]] 是 [[公司_Daytona]] 的 CEO,这家公司专做面向长时间运行 agent 的 sandbox 基础设施,日均吞吐量已经到了数十亿个容器级别。他的核心论点是:agent 就是数字版的知识工作者,和人类一样,要完成有难度的活就离不开一台电脑。那台电脑就是 [[概念_Sandbox]],一台隔离的、功能完整的机器,agent 可以在里面装工具、上网、跑代码。他亲身体验过一次安全教训:某次准备董事会材料时,他让 Claude 去取银行数据,Claude 居然让他直接登录把账号交出去。这一下打破了他在本地跑 agent 的全部论点,现在他给 agent 配了独立的 Daytona 账号、独立的 2FA 手机号,还有一张日上限 100 美元的信用卡。

那为什么 [[公司_AWS]] 和 [[公司_Azure]] 自己干不了这事?因为它们整套架构都是围绕"无状态部署"建起来的。Hyperscaler 的 VM 启动慢,启动后规格基本就被锁死,而且默认你的 app 不该在运行时变化。而 Daytona 一个 sandbox 60 毫秒就能拉起来,70 秒可以并发拉 5 万个,运行中还能给 CPU、RAM、磁盘扩容。Kubernetes 扛不住这种工作负载的形状,他们干脆自己重写了一个调度器。

有两个反直觉的结论值得划重点。第一,模型本身并不会"边干边学"。记忆和上下文能帮上忙,但底层模型不会因为干过活就变聪明。用 Burazin 的原话说:"跟一个永远不会变聪明的同事合作真的挺怪,一件事它做五次都没问题,第六次照样翻车。"第二,CPU 短缺正在路上。Agent 工作负载主要吃 CPU,sandbox 动辄百万级(有客户一次性要 500 万并发),[[公司_Semianalysis]] 的 [[人物_Dylan_Patel]] 给出了大致时间窗口,大约在 10 月。Burazin 半开玩笑地建议:可以去看看 [[公司_Intel]] 的股价。

https://www.youtube.com/watch?v=kMXJrzAa5fM

---

## 来源

- 收录于今日 digest: [[2026-05-27 AI Builders Digest]]

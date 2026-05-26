---
date: 2026-05-27
type: ai-digest
sources:
  - podcast
  - x
  - blog
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-26T23:06:18.818Z
---
# AI Builders Digest — 2026-05-27

> [!info] 来源
> 今日 feed:9 位 X builder / 18 条推文,1 期播客。已按 substance 过滤,跳过纯转发、活动公告和没有原创观点的链接帖。

## X / Twitter

### [[人物_Peter_Yang]] — Codex vs Claude、Tokenmaxxing、Systems-first

[[公司_Roblox]] product manager and AI newsletter writer [[人物_Peter_Yang]] gave a blunt model lineup take: [[产品_Codex]] impresses him by actually using the browser to test its own work, but for design and frontend tasks [[产品_Claude]] still wins (https://x.com/petergyang/status/2059099566377693305). He frames [[概念_Tokenmaxxing]] as eating crab legs at the all-you-can-eat buffet — the unlimited AI plans will not last forever, so use them while you can (https://x.com/petergyang/status/2059070818798465330). His sharpest take: what used to feel like procrastination — building documentation and systems before shipping an MVP — is now a prerequisite to ship effectively with agents. He quotes [[人物_Ryan_Carson]]: wire docs into cron jobs and skill files and one person ends up "doing the work of 10" (https://x.com/petergyang/status/2059029752858775581).

[[公司_Roblox]] 产品经理、AI 新闻信作者 [[人物_Peter_Yang]] 直白地比较了当前模型阵容:[[产品_Codex]] 让他印象深刻的是它会主动用浏览器来测试自己的产出,但在设计和前端任务上,[[产品_Claude]] 依然胜出(https://x.com/petergyang/status/2059099566377693305)。他把 [[概念_Tokenmaxxing]] 比作在自助餐里猛吃蟹腿:不限量的 AI 订阅不会一直存在,趁能吃就多吃(https://x.com/petergyang/status/2059070818798465330)。他最犀利的一条:以前会被当作拖延症的事——先把文档和系统搭好再做 MVP——现在反而是用 agent 出活的前提。他引用 [[人物_Ryan_Carson]] 的说法:把文档接到 cron job 和 skill 文件里,一个人最后能干出十个人的活(https://x.com/petergyang/status/2059029752858775581)。

### [[人物_Amanda_Askell]] — 防冒名声明

[[公司_Anthropic]] philosopher and AI ethicist [[人物_Amanda_Askell]] posted a short anti-impersonation notice: she has not written a personal blog post in over five years, so anything circulating under her name is not hers. She hinted she might start writing again, but until then any "new Askell post" should be treated as fake (https://x.com/AmandaAskell/status/2058994218484338726).

[[公司_Anthropic]] 的哲学家、AI 伦理学者 [[人物_Amanda_Askell]] 发了一条简短的防冒名声明:她已经五年多没写过个人博客,所以任何挂她名字流传的新文章都不是她写的。她暗示自己可能会重新开始写,但在那之前,凡是号称是她新文章的内容都应当视为假冒(https://x.com/AmandaAskell/status/2058994218484338726)。

### [[人物_Aaron_Levie]] — 反驳"AI 抢工作"的悲观论

[[公司_Box]] CEO [[人物_Aaron_Levie]] sides with the [[公司_Goldman_Sachs]] CEO against the pessimistic AI-and-jobs narrative. His argument: by the same logic, every prior wave of automation should have already wiped out jobs, but in practice we just keep demanding more from every product and service — more analysis from analysts, more comprehensive legal advice, more tailored financial offerings, deeper medical workups. Whoever uses automation to raise the bar forces everyone else to follow, so total output expands rather than headcount collapsing (https://x.com/levie/status/2059025559896883489).

[[公司_Box]] CEO [[人物_Aaron_Levie]] 站到了 [[公司_Goldman_Sachs]] CEO 一边,反对关于 AI 抢工作的悲观叙事。他的论点是:按同样的逻辑,过去每一轮自动化早就该消灭工作了,但现实是我们对每一种产品和服务的要求一直在抬高——要分析师写更多分析、法律意见要更全面、金融服务要更个性化、医疗也要更深的检查和判断。谁先用自动化把标准拉高,其他人就被迫跟上,于是总体产出在扩张,而不是岗位在塌缩(https://x.com/levie/status/2059025559896883489)。

### [[人物_Garry_Tan]] — 用三个前沿模型当评委逼 skill 自我迭代

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] shared a concrete recipe for making an agent self-improve: tell the agent to take everything you just discussed, point three different frontier models at the inputs and outputs of its [[概念_Skill]] file, score the work on effectiveness, and ask why it is not a 10 and how to get there. Run the loop a few times and the skill gets dramatically better — and because the improvements live as code plus [[概念_Evals]] (LLM as judge) plus unit tests, the gains stick (https://x.com/garrytan/status/2059148823403082154).

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 给出了一个让 agent 自我迭代的具体做法:让 agent 把你们刚才讨论过的东西整理出来,然后用三个不同的前沿模型分别去看它 [[概念_Skill]] 文件的输入和输出,给效果打分,再问"为什么不是 10 分?要怎么才能做到?"。这样循环几次,skill 的质量会突飞猛进;而且因为改进最终落在了带 [[概念_Evals]](LLM 当评委)和单元测试的代码里,这些提升能稳稳留下来(https://x.com/garrytan/status/2059148823403082154)。

### [[人物_Nikunj_Kothari]] — 为什么 VC 也得亲自下场写代码

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] pushes back on the people DM-ing him asking why a VC bothers building anything himself. His view: the space moves so fast that building is the only way to stay at the frontier — priors need to be rethought every few months, and you find undocumented model capabilities by poking at the edges. He frames it as a bitter-lesson choice for everyone: automate your own work or get automated (https://x.com/nikunj/status/2058927145519562867).

[[公司_FPV_Ventures]] 合伙人 [[人物_Nikunj_Kothari]] 反驳那些每周 DM 他、问"你是 VC,干嘛还自己写代码"的人。他的观点是:这个领域跑得太快,自己动手做东西是保持在前沿的唯一办法,先验认知每几个月就得推翻一次,而模型那些没写进文档的能力,就是要在边缘上试出来的。他把这件事上升成一个"苦涩教训"式的选择:要么自己把工作自动化,要么被自动化(https://x.com/nikunj/status/2058927145519562867)。

### [[人物_Peter_Steinberger]] — 给 [[公司_OpenClaw]] 瘦身、给 skill 作者提醒

[[公司_OpenClaw]] founder [[人物_Peter_Steinberger]] is on a dependency-purge streak: he ripped Sharp and Jimp out of [[公司_OpenClaw]] and replaced them with photon, a small WebAssembly module running compiled Rust for image processing — 2MB instead of 140MB (https://x.com/steipete/status/2058922222790525272). His follow-up message to skill authors: keep skill descriptions token-efficient and let the grammar relax, because every bloated description gets loaded into every context. He published a skill that hunts down the worst offenders (https://x.com/steipete/status/2058917897590673525).

[[公司_OpenClaw]] 创始人 [[人物_Peter_Steinberger]] 在持续给依赖瘦身:他把 [[公司_OpenClaw]] 里的 Sharp 和 Jimp 直接拔掉,换成了 photon——一个体积很小、用编译后的 Rust 做图像处理的 WebAssembly 模块,2MB 替代了原来的 140MB(https://x.com/steipete/status/2058922222790525272)。他随后给写 skill 的人发出提醒:skill 描述要省 token、语法可以放松,因为每一段啰嗦的描述都会被塞进每一次上下文里。他还发了一个专门用来揪出"最啰嗦 skill"的 skill(https://x.com/steipete/status/2058917897590673525)。

## Podcasts

### [[人物_Ivan_Burazin]] on MAD Podcast — Why AWS and Azure Cannot Run Autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders


---
## Update 07-14

# AI Builders Digest — 2026-05-27

> [!tldr] 今日要点
> [[人物_Peter_Yang]] 把 AI 包月套餐比作"自助餐里抢蟹腿":趁套餐还在,使劲吃。 [[人物_Ivan_Burazin]]([[公司_Daytona]] CEO)在 [[人物_Matt_Turck]] 的 MAD Podcast 上解释了为什么 [[公司_AWS]] 和 [[公司_Azure]] 跑不了自主 agent,以及一场 CPU 短缺可能正在路上。

## X / Twitter

### [[人物_Peter_Yang]] (Product at [[公司_Roblox]])

[[公司_Roblox]] product lead [[人物_Peter_Yang]] put [[产品_Codex]] and [[产品_Claude]] head-to-head and concluded that Codex's ability to use the browser to test its own work is genuinely impressive — but on anything design or frontend, Claude still wins. He also reframes the AI subscription gold rush as [[概念_Tokenmaxxing]]: the all-you-can-eat plans won't last forever, so eat the crab legs while you still can. His sharpest take, quoting [[人物_Ryan_Carson]]: what used to feel like procrastination ("building systems instead of shipping the MVP") has flipped into a prerequisite for shipping with agents. Spend the time on docs, cron jobs, and skill files, and "suddenly you're doing the work of 10 people."

- https://x.com/petergyang/status/2059099566377693305
- https://x.com/petergyang/status/2059070818798465330
- https://x.com/petergyang/status/2059029752858775581

[[公司_Roblox]] 产品负责人 [[人物_Peter_Yang]] 把 [[产品_Codex]] 和 [[产品_Claude]] 拉来正面对比,结论是 Codex 用浏览器自测代码的能力确实惊艳,但凡涉及设计或前端任务,Claude 依旧更胜一筹。他还把这一轮 AI 订阅热潮重新框架成 [[概念_Tokenmaxxing]]:这些 all-you-can-eat 的套餐不会永远存在,趁自助餐还开着,该吃就多吃几条蟹腿。他最锋利的一条引用了 [[人物_Ryan_Carson]] 的原话:过去大家信奉的"先别折腾系统,把 MVP 跑出来再说"如今已经完全反过来,愿意花时间把文档、cron job 和 skill 文件搭好的人,"立刻就能干出十个人的活"。

- https://x.com/petergyang/status/2059099566377693305
- https://x.com/petergyang/status/2059070818798465330
- https://x.com/petergyang/status/2059029752858775581

### [[人物_Amanda_Askell]] (philosopher and ethicist at [[公司_Anthropic]])

[[公司_Anthropic]] philosopher and ethicist [[人物_Amanda_Askell]] posted a short but pointed clarification: she hasn't written a personal blog post in over five years, so any post circulating under her name is not hers. She'll update if that ever changes, and hinted that maybe it should.

> [!info] 为什么值得留意
> Public AI researchers' names get borrowed by content farms and impersonators. Verify attribution before resharing.

- https://x.com/AmandaAskell/status/2058994218484338726

[[公司_Anthropic]] 的哲学家与伦理研究员 [[人物_Amanda_Askell]] 发了一条简短但分量不轻的澄清:她已经超过五年没写过个人博客了,任何挂着她名字流传的文章都不是出自她本人之手。如果哪天情况改变她会再公告,并暗示也许真该改变了。

> [!info] 为什么值得留意
> AI 圈知名研究者的名字常被内容农场和冒名者借用,看到署名为名人的"博文"前,记得先核实出处再转。

- https://x.com/AmandaAskell/status/2058994218484338726

### [[人物_Aaron_Levie]] ([[公司_Box]] CEO)

[[公司_Box]] CEO [[人物_Aaron_Levie]] takes the optimistic side of the AI-and-jobs debate, riffing off a recent comment by [[公司_Goldman_Sachs]]' CEO. His core claim: a static view of the world makes automation look apocalyptic, but in practice we never pocket the savings, we demand more. More analysis from analysts, more comprehensive legal advice, more tailored financial services, deeper medical workups, better software in niches we never thought worth automating. Market expectations ratchet up, competitors that don't respond get squeezed out, and AI just accelerates a treadmill we've already been running on for decades.

- https://x.com/levie/status/2059025559896883489

[[公司_Box]] CEO [[人物_Aaron_Levie]] 在"AI 与就业"这场争论里站到了乐观的一边,顺着 [[公司_Goldman_Sachs]] CEO 最近的表态展开。他的核心观点是:用静态眼光看世界,自动化永远显得末日临近;但现实里我们从来不会把节省下来的成本揣进口袋,而是会要求更多东西。分析师要交出更厚的分析,法律意见要更全面,金融服务要更贴身定制,医疗要更深入,以前不值得做的小众软件如今也得做。市场预期被一路抬高,跟不上的玩家自然出局,AI 不过是把我们已经跑了几十年的跑步机继续加速。

- https://x.com/levie/status/2059025559896883489

### [[人物_Garry_Tan]] ([[公司_Y_Combinator]] CEO)

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] shared a concrete technique for tightening agent workflows: literally tell your agent to use three different frontier models as judges on the inputs and outputs of your skill file's code, rate it on effectiveness, and ask "why isn't it a 10? How could it be?" Run that loop a few times and the improvements come surprisingly fast. The kicker: because the loop lives in a skill file plus code, backed by [[概念_Evals]] (LLM-as-judge) and unit tests, the gains stay locked in.

- https://x.com/garrytan/status/2059148823403082154

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 分享了一个能立刻拿来用的 agent 工作流调优技巧:直接让 agent 用三个不同的前沿模型当评委,围绕你 skill 文件里代码的输入输出打分,逼它回答"为什么不是 10 分?要怎样才能拿 10 分?"。这样跑几轮,提升速度会快得让人吃惊。最妙的地方在于:因为整个流程封装在 skill 文件 + 代码里,又配上 [[概念_Evals]](LLM 当评委)和单元测试,改进效果一旦达成就能长期锁定。

- https://x.com/garrytan/status/2059148823403082154

### [[人物_Nikunj_Kothari]] (partner at [[公司_FPV_Ventures]])

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] pushes back on the "you're a VC, why are you building?" question that he says fills his DMs every week. His answer: in a space moving this fast, building is the only way to stay at the frontier. Priors need to be rethought every few months, and you discover undocumented model capabilities by poking at them yourself. His framing is sharp: "Automate or get automated is the bitter lesson we all need to learn."

- https://x.com/nikunj/status/2058927145519562867

[[公司_FPV_Ventures]] 合伙人 [[人物_Nikunj_Kothari]] 反驳了一个每周都会涌进他私信的问题:"你不是 VC 吗,为什么还要自己写代码?"他的回答是:在变化这么快的赛道里,亲手 build 是唯一能站在前沿的方式。过去的判断每隔几个月就要推翻重来,模型里那些没写进文档的新能力,只有自己上手戳才会发现。他的总结很锋利:"自动化别人,或者被自动化掉,这就是我们都得学会的 bitter lesson。"

- https://x.com/nikunj/status/2058927145519562867

### [[人物_Peter_Steinberger]] (maintainer of [[产品_OpenClaw]])

[[产品_OpenClaw]] maintainer [[人物_Peter_Steinberger]] is on a dependency diet: he replaced Sharp and Jimp with photon, a small WebAssembly module that runs compiled Rust for image processing, cutting 140MB down to 2MB. Separately, he warns skill authors to be ruthless about token efficiency in skill descriptions, because those long-winded prose blocks get loaded into every context window. He shipped a skill that finds the worst offenders.

- https://x.com/steipete/status/2058922222790525272
- https://x.com/steipete/status/2058917897590673525

[[产品_OpenClaw]] 维护者 [[人物_Peter_Steinberger]] 正在给项目做"依赖瘦身":他用 photon 替换掉了 Sharp 和 Jimp,一个跑编译后 Rust 的小型 WebAssembly 模块负责图像处理,140MB 直接压到 2MB。另外,他提醒所有写 skill 的人要对 skill 描述里的 token 用量斤斤计较,因为那些啰嗦的长段说明每次请求都会被塞进上下文窗口。他甚至自己写了一个 skill,专门用来揪出最严重的违规者。

- https://x.com/steipete/status/2058922222790525272
- https://x.com/steipete/status/2058917897590673525

### [[人物_Dan_Shipper]] ([[公司_Every]] CEO)

[[公司_Every]] CEO [[人物_Dan_Shipper]] flagged a Pope quote on AI: "Humanity, created by God in all its grandeur is today facing a pivotal choice: either to construct a new Tower of Babel or to build the city in which God and humanity dwell together." His tongue-in-cheek take: the Pope has obviously been reading [[公司_Every]] since 2024.

- https://x.com/danshipper/status/2058962119287038145

[[公司_Every]] CEO [[人物_Dan_Shipper]] 转贴了教宗一段关于 AI 的发言:"被上帝创造、承载着全部尊贵的人类,今天面临一个关键抉择:要么再造一座新的巴别塔,要么建一座神与人共居之城。"他半开玩笑地评论:看来教宗从 2024 年起就一直在读 [[公司_Every]]。

- https://x.com/danshipper/status/2058962119287038145

## Podcasts

### [[人物_Matt_Turck]] interviews [[人物_Ivan_Burazin]] on The MAD Podcast — "Why AWS and Azure Cannot Run Autonomous AI – Ivan Burazin (Daytona)" ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders


---
## Update 07-23

# AI Builders Digest — 2026-05-27

> [!info] 关于今日 digest / About today's digest
> Sources: highlights from 7 builders on X + 1 podcast episode from The MAD Podcast. Feed generated 2026-05-26.
> 来源:X 上 7 位 builder 的精华 + The MAD Podcast 一期。Feed 生成时间 2026-05-26。

## X / Twitter

### Peter Yang on tokenmaxxing, system-building, and Codex vs Claude ([原推文](https://x.com/petergyang/status/2059029752858775581))

[[公司_Roblox]] product lead [[人物_Peter_Yang]] is pushing a counterintuitive workflow update: the old startup mantra of "ship the MVP, skip the systems" has flipped. Quoting [[人物_Ryan_Carson]] on shipping 10 PRs a day, Yang argues that heavy upfront investment in documentation and [[概念_Skill_File]] cron jobs is now what makes one developer do the work of ten. On the model bake-off, he gives [[产品_Codex]] credit for using a browser to test its own work, while [[产品_Claude]] still wins design and frontend tasks. He also frames [[概念_Tokenmaxxing]] vividly as crab legs at a buffet: burn through the all-you-can-eat AI plans before pricing changes.

[[公司_Roblox]] 产品负责人 [[人物_Peter_Yang]] 在更新一个反直觉的工作流观点:过去创业圈说的"先把 MVP 跑通,别浪费时间搭系统",现在彻底翻转了。他援引 [[人物_Ryan_Carson]] 一天交付 10 个 PR 的经验,认为前期把文档、[[概念_Skill_File]] 配合 cron job 全部搭好,才是让一个人发挥十个人产出的关键。模型对比上,他给 [[产品_Codex]] 不少肯定,尤其是它会用浏览器自己去验证产出;但在设计和前端任务上,[[产品_Claude]] 仍然更稳。他还把 [[概念_Tokenmaxxing]] 比作自助餐里的螃蟹腿:"AI 包月吃到饱"不会永远存在,趁还能薅就猛薅。

更多原推文 / More tweets:
- [Codex vs Claude on design tasks](https://x.com/petergyang/status/2059099566377693305)
- [Tokenmaxxing as buffet crab legs](https://x.com/petergyang/status/2059070818798465330)

### Amanda Askell on AI-generated impersonation ([原推文](https://x.com/AmandaAskell/status/2058994218484338726))

[[公司_Anthropic]] philosopher and AI ethicist [[人物_Amanda_Askell]] issued a short impersonation warning: she has not written a personal blog post in over five years, so any post claiming to be by her is fake. She added, "Maybe it should" change. Coming from someone whose day job is making AI behave, the implicit signal is worth noting: synthetic content under real names is now common enough to require pinned denials.

[[公司_Anthropic]] 的哲学家、AI 伦理研究员 [[人物_Amanda_Askell]] 发出一条简短的"防冒名"声明:她已经五年多没写过个人 blog,任何号称是她写的文章都不是她的。她还顺手加了一句:"也许我应该开始写。"她日常的工作就是研究 AI 的行为边界,这条提醒其实更值得玩味:挂着真名的合成内容,如今已经多到需要本人专门出来澄清。

### Aaron Levie on why AI raises expectations, not unemployment ([原推文](https://x.com/levie/status/2059025559896883489))

[[公司_Box]] CEO [[人物_Aaron_Levie]] is backing [[公司_Goldman_Sachs]] CEO David Solomon's optimistic take on AI and jobs with a clean mental model: the labor market is not static, so AI doesn't just delete tasks, it raises the floor on what everyone expects from a product or service. Analysts produce more financial work, lawyers give more comprehensive advice, healthcare providers run more tests, and the players who don't ride that expectation curve get out-competed. Levie's framing reframes the "AI will eliminate jobs" debate as a "demand expands to absorb new capacity" story.

[[公司_Box]] CEO [[人物_Aaron_Levie]] 站到 [[公司_Goldman_Sachs]] CEO David Solomon 那边,反驳"AI 会消灭就业"的悲观论。他的思路很干净:劳动力市场不是静态的,AI 不会只是抹掉某项工作,而是把所有人对一个产品或服务的预期顶高一截。分析师能输出更多的财务分析、律师能给更全面的法律意见、医生会多开一些检查项,谁不跟上这条"预期曲线"谁就出局。他把"AI 会不会让人没工作"重新框定成"需求会扩张去吸收新产能"的故事。

### Garry Tan on a self-improving agent recipe with LLM-as-judge evals ([原推文](https://x.com/garrytan/status/2059148823403082154))

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] is sharing his concrete recipe for self-improving agents: have the agent itself run [[概念_LLM_as_Judge]] [[概念_Evals]] using three different frontier models against the [[概念_Skill_File]] calling the code, then ask "why isn't this a 10, how could it be made to be so?" Run that loop a few times and capabilities improve fast. Because it lives in a skill file with code, evals, and unit tests, the gains stick. Tan's underlying claim is that the durable abstraction for AI workflows is "skill file plus evals," not raw prompts.

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 给了一份很具体的"让 agent 自我进化"配方:让 agent 自己跑一遍 [[概念_LLM_as_Judge]] [[概念_Evals]],用三个不同的 frontier 模型去检查 [[概念_Skill_File]] 调用的代码输入输出,然后追问"为什么不是 10 分?要怎么改才能拿 10 分?"循环跑几次,效果提升会非常快。因为整个流程沉淀在 skill file、代码、evals 和单元测试里,提升出来的能力是固化的。Tan 真正想说的是:AI 工作流值得长期投入的抽象,是"skill file + evals",不是 prompt 本身。

### Nikunj Kothari on VCs who ship code ([原推文](https://x.com/nikunj/status/2058927145519562867))

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] is pushing back on "why are you a VC who builds?" DMs with a sharper claim: in a space where priors get rewritten every few months, building is the only way to stay at the frontier. He calls the current models "alien super intelligence" too valuable to leave untouched out of comfort. His one-liner: "Automate or get automated is the bitter lesson we all need to learn."

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] 回怼那些追着问"你是 VC 干嘛要自己写代码"的人:在一个先验每隔几个月就要重写一次的领域,亲手 build 是保持在前沿的唯一办法。他形容现在的模型是"外星超级智能",舍不得用就太可惜了。他给了一句话总结:"automate or get automated 是我们都要学会的 bitter lesson。"

### Peter Steinberger on dependency dieting and token-efficient skills ([原推文](https://x.com/steipete/status/2058922222790525272))

[[公司_OpenClaw]] founder [[人物_Peter_Steinberger]] shipped two pragmatic takes on agent infra. First, dependency dieting: OpenClaw replaced [[产品_Sharp]] and [[产品_Jimp]] with [[产品_photon]], a small WebAssembly running compiled Rust for image processing, going from 140MB to 2MB. Second, a callout to skill authors: stop dumping books into [[概念_Skill_File]] descriptions, because the whole thing gets loaded into every context. He asks authors to make their agents write token-efficient skills with relaxed grammar, and even shipped a skill that hunts down the worst offenders.

[[公司_OpenClaw]] 创始人 [[人物_Peter_Steinberger]] 同时丢出两条很务实的 agent 基建观点。第一条是依赖瘦身:OpenClaw 用 [[产品_photon]](一个跑编译后 Rust 的小型 WebAssembly)替掉了 [[产品_Sharp]] 和 [[产品_Jimp]],体积从 140MB 砍到 2MB。第二条是给 [[概念_Skill_File]] 作者的提醒:别在 skill 描述里写一本书,这些内容会被加载进每一次 context;让 agent 自己写得 token 高效一些,语法放松点。他还顺手写了一个 skill 专门揪"写最啰嗦"的 skill。

更多原推文 / More tweets:
- [Skill files that load books into context](https://x.com/steipete/status/2058917897590673525)

## Podcasts

### Ivan Burazin on the MAD Podcast — Why AWS and Azure Cannot Run Autonomous AI ([Watch on YouTube](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

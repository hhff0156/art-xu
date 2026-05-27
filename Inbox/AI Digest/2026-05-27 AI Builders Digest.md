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


---
## Update 07-31

# AI Builders Digest — 2026-05-27

> [!tldr] Today's signal
> [[人物_Ivan_Burazin]] (Daytona) lays out why every agent needs its own computer, and why the hyperscalers can't run it. On X, builders converge on a theme: the AI super-cycle is a buffet you should not pace yourself at — tokenmaxx now, build systems first, and don't assume transformers are the end state.
>
> [[人物_Ivan_Burazin]](Daytona)详细解释了为什么每个 agent 都需要自己的电脑、为什么 AWS / Azure 跑不了这套。X 上几位 builder 不约而同地讲同一件事:现在的 AI super cycle 是自助餐,别假装克制,趁能吃就多吃;先把 systems 搭好再 ship;别把 transformer 当成终点。

## X / Twitter

### [[人物_Peter_Yang]] — [[公司_Roblox]] PM, runs a 140K-reader AI newsletter

[[公司_Roblox]] PM and AI newsletter author [[人物_Peter_Yang]] frames the current moment as a buffet you shouldn't pace yourself at: he calls [[概念_Tokenmaxxing]] "eating crab legs at the buffet" because all-you-can-eat AI plans won't last forever ([tweet](https://x.com/petergyang/status/2059070818798465330)). He argues that what used to feel like procrastination, like writing docs and skill files instead of just shipping the MVP, is now the prerequisite for shipping with agents, quoting [[人物_Ryan_Carson]]: "We used to say just do the bare minimum to get the MVP out... It's literally reversed now. You have to spend a lot of time setting up your documentation. Build all that into a cron job with a skill file, and suddenly you're doing the work of 10 people." ([tweet](https://x.com/petergyang/status/2059029752858775581)). On tools, he says [[产品_Codex]] impresses him most by how it uses the browser to test its own work, but for design and frontend tasks [[产品_Claude]] still wins ([tweet](https://x.com/petergyang/status/2059099566377693305)). #ai/agents #ai/products

[[公司_Roblox]] 的 PM、AI newsletter 作者 [[人物_Peter_Yang]] 把当下这一波形容成不该慢慢吃的自助餐:他说 [[概念_Tokenmaxxing]] 就像"在自助餐厅猛吃蟹腿",因为现在这些 all-you-can-eat 的 AI 套餐不会一直存在([tweet](https://x.com/petergyang/status/2059070818798465330))。他认为以前看起来像拖延的事情,比如先写文档、写 skill file、而不是直接搞 MVP,现在反而是用 agent 出活的前提,他引用 [[人物_Ryan_Carson]] 的话:"我们以前说,先把 MVP 拉出来就行,别浪费时间搞系统。现在彻底反过来了。你得花大量时间把文档建好,再把这些塞进 cron job 加 skill file,突然之间你就一个人干十个人的活。"([tweet](https://x.com/petergyang/status/2059029752858775581))。讲工具的时候他说 [[产品_Codex]] 最让他惊喜的地方,是会用浏览器自己测自己的产出;但只要涉及 design 和前端,[[产品_Claude]] 还是更强([tweet](https://x.com/petergyang/status/2059099566377693305))。 #ai/agents #ai/products

### [[人物_Amanda_Askell]] — [[公司_Anthropic]] philosopher & ethicist

[[公司_Anthropic]] philosopher and ethicist [[人物_Amanda_Askell]] put up a short but useful disclaimer: she hasn't written a personal blog post in over five years, so any post claiming to be written by her is not. She promised to update if that ever changes, hinting "maybe it should" ([tweet](https://x.com/AmandaAskell/status/2058994218484338726)). A worth-noting signal in an era where impersonating prominent AI researchers via LLM-written essays is increasingly cheap. #ai/safety

[[公司_Anthropic]] 的哲学家与伦理研究员 [[人物_Amanda_Askell]] 发了一条简短但有用的声明:她已经五年多没写过个人 blog,所以任何署她名字的文章都不是她写的;如果哪天改主意了,她会再来更新,顺便提了一句"也许真该写一篇"([tweet](https://x.com/AmandaAskell/status/2058994218484338726))。在用 LLM 仿冒知名 AI 研究员博客的成本越来越低的当下,这条提醒值得留意。 #ai/safety

### [[人物_Aaron_Levie]] — [[公司_Box]] CEO

[[公司_Box]] CEO [[人物_Aaron_Levie]] pushes back on AI-will-eat-the-jobs pessimism by pointing to the [[公司_Goldman_Sachs]] CEO's contrarian take. His own thesis: every time work gets automated, expectations get bigger rather than the deliverable getting cheaper. We don't take the savings, we demand more financial analysis, more comprehensive legal advice, more tailored services, more thorough medical tests. "Some players in the market decide to do more with the automation, and it raises everyone's expectations. So those that don't respond can't compete." He frames the static-world view as the core mistake in most AI-and-jobs takes ([tweet](https://x.com/levie/status/2059025559896883489)). #ai/economy

[[公司_Box]] CEO [[人物_Aaron_Levie]] 顶住"AI 要把工作全干掉"的悲观论调,顺着 [[公司_Goldman_Sachs]] CEO 的反向观点说事。他自己的核心观点是:每次某个环节被自动化,大家的期望都会被推得更高,而不是产出变便宜。我们并不会把节省下来的成本拿走,而是要求更多 financial analysis、更细致的法律建议、更个性化的服务、更全面的体检。"有些玩家会用自动化做更多事情,这就把所有人的期望都拉高了。跟不上的就竞争不过。"他认为把世界看成静态的,就是大多数"AI 和就业"判断里最根本的那个错([tweet](https://x.com/levie/status/2059025559896883489))。 #ai/economy

### [[人物_Garry_Tan]] — [[公司_Y_Combinator]] President & CEO

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] shared a concrete pattern for iteratively improving an agentic skill: tell the agent to use three different frontier models as judges over the inputs and outputs of its own skill file, rate it on effectiveness, then ask why it isn't a 10 and how to get there. "Run this a few times and you will be surprised how fast it gets astonishingly better. And since it is in a skill file plus code with evals (LLM as judge) and unit tests, it stays better forever." A clean, copyable recipe for self-improving skill files using LLM-as-judge plus unit tests as a permanent ratchet ([tweet](https://x.com/garrytan/status/2059148823403082154)). #ai/agents #ai/evals

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 给了一个非常具体的、可以反复套用的招数,用来迭代 agent 的 skill file:让 agent 调用三个不同的 frontier model 当评委,去看它自己 skill file 调用代码的输入输出,给一个有效性打分,再反问"为什么不是 10 分?要怎么改才能拿 10 分?"。"跑几轮,你会被它进步的速度惊到。而且因为这些都落在 skill file 加代码里,有 evals(LLM as judge)加 unit test 兜底,它就永远不会退化。"这是一套很干净的 self-improving skill file 方案,用 LLM-as-judge 加单元测试当作不可逆的棘轮([tweet](https://x.com/garrytan/status/2059148823403082154))。 #ai/agents #ai/evals

### [[人物_Nikunj_Kothari]] — [[公司_FPV_Ventures]] partner

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] makes the case that VCs in this space have to be hands-on builders, not just allocators. His argument is that the space moves so fast that priors need to be rethought every few months, and the only way to stay at the frontier is to build with the models yourself. He's blunt about the deeper failure mode he sees: "We have alien super intelligence in our hands and you want to spend hours doing it the same way just because it's comfortable? Automate or get automated is the bitter lesson we all need to learn." ([tweet](https://x.com/nikunj/status/2058927145519562867)). #ai/investing #ai/agents

[[公司_FPV_Ventures]] 的 partner [[人物_Nikunj_Kothari]] 说,这一波里做 VC 不能只当资金分配者,得真的下场写代码。他的论点是:这个领域变化太快,每隔几个月你脑子里的 prior 就得重写一遍,唯一能留在前沿的方式就是亲手拿模型搭东西。他对深层失败模式的描述毫不留情:"我们手里现在握着 alien super intelligence,你还愿意花几个小时用老方法干活,就因为那样舒服?自动化别人,或者被自动化,是我们都得吞下去的 bitter lesson。"([tweet](https://x.com/nikunj/status/2058927145519562867))。 #ai/investing #ai/agents

### [[人物_Peter_Steinberger]] — [[产品_OpenClaw]] / [[公司_OpenAI]]

[[人物_Peter_Steinberger]], one of the people building on [[产品_OpenClaw]] (and at [[公司_OpenAI]]), reported a fairly extreme dependency cut: he replaced Sharp and Jimp in [[产品_OpenClaw]] with `photon`, a small WebAssembly module that ships compiled Rust for image processing — 2MB versus 140MB ([tweet](https://x.com/steipete/status/2058922222790525272)). In a separate post, he made a practical point about skill authoring that's easy to miss: "when you write skills, ask your agent to be token efficient, relax grammar. I see too many skills that write books in the skill description, and all that crap is loaded into every context." He shipped a skill that grades other skills on this and surfaces the worst offenders ([tweet](https://x.com/steipete/status/2058917897590673525)). #ai/skills #ai/tooling

在 [[产品_OpenClaw]] 上写代码、同时也在 [[公司_OpenAI]] 的 [[人物_Peter_Steinberger]] 干了一件相当激进的依赖清理:把 [[产品_OpenClaw]] 里的 Sharp 和 Jimp 全删掉,换成 `photon`,一个跑编译过的 Rust 来做图像处理的小型 WebAssembly,体积从 140MB 直接压到 2MB([tweet](https://x.com/steipete/status/2058922222790525272))。另一条 post 里他提了一个写 skill 时很容易忽略的实操要点:"写 skill 的时候,记得让你的 agent 节省 token,语法放宽一点。我看到太多 skill 在描述里写成长篇大论,而这些垃圾会被加载进每一轮 context。"他还顺手做了一个 skill,专门去给别的 skill 打分,把最罗嗦的那几个揪出来([tweet](https://x.com/steipete/status/2058917897590673525))。 #ai/skills #ai/tooling

## Podcasts

### The MAD Podcast — Why AWS and Azure Cannot Run Autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders


---
## Update 07-40

# AI Builders Digest — 2026-05-27

> [!tldr] Today's takeaway
> Builders are converging on the same realization: with agents in the loop, **infrastructure work (skills, evals, systems, sandboxes) IS the product work**. [[人物_Peter_Yang]], [[人物_Garry_Tan]] and [[人物_Peter_Steinberger]] each circle this from different angles; [[人物_Ivan_Burazin]] on [[人物_Matt_Turck]]'s podcast lays out the infra layer underneath it all.
>
> 今日要点:builders 正在收敛到同一个判断 — 当 agent 进入工作流之后,**基础设施层(skills、evals、systems、sandbox)就是产品本身**。[[人物_Peter_Yang]]、[[人物_Garry_Tan]] 和 [[人物_Peter_Steinberger]] 从各自角度反复印证;[[人物_Ivan_Burazin]] 在 [[人物_Matt_Turck]] 的 podcast 里把底下那层基础设施讲透了。

## 🐦 X / Twitter

### [[人物_Peter_Yang]] — Codex vs Claude, tokenmaxxing, and systems-first shipping

[[公司_Roblox]] product lead [[人物_Peter_Yang]] posted a three-part read on how the new generation of coding agents is changing what "leverage" looks like.

First, on raw model comparison: [[产品_Codex]] has impressed him with how it uses the browser to verify its own work, but for design and frontend tasks [[产品_Claude]] still wins. ([原贴](https://x.com/petergyang/status/2059099566377693305))

Second, a sharp metaphor for [[概念_Tokenmaxxing]]: *"You have to think of tokenmaxxing as eating crab legs at the buffet. The buffet (all you can eat AI plans) is not going to last forever so you better eat all the crab legs while you still can."* A warning that unlimited-plan pricing is structurally temporary. ([原贴](https://x.com/petergyang/status/2059070818798465330))

Third, quoting [[人物_Ryan_Carson]] on how he ships 10 PRs a day: *"We used to say just do the bare minimum to get the MVP out. Don't spend time on systems. It's literally reversed now. You have to spend a lot of time setting up your documentation. Build all that into a cron job with a skill file, and suddenly you're doing the work of 10 people."* What used to feel like procrastination is now the prerequisite to shipping with agents. ([原贴](https://x.com/petergyang/status/2059029752858775581))

[[公司_Roblox]] 产品负责人 [[人物_Peter_Yang]] 今天发了三条相关的观察,围绕新一代编码 agent 在重新定义什么叫"杠杆"。

第一条是模型对比:他说 [[产品_Codex]] 让他印象很深的是它会主动用 browser 去验证自己的输出,但只要涉及设计和 frontend,[[产品_Claude]] 仍然更强。([原贴](https://x.com/petergyang/status/2059099566377693305))

第二条给 [[概念_Tokenmaxxing]] 配了一个很扎心的比喻:"把 tokenmaxxing 想成在 buffet 里吃蟹脚。这个 buffet(也就是无限量的 AI 套餐)不会永远开下去,所以趁还能吃就多吃点。" 言外之意:今天这种 all-you-can-eat 的定价从结构上就是临时的。([原贴](https://x.com/petergyang/status/2059070818798465330))

第三条引用 [[人物_Ryan_Carson]] 关于每天怎么交付 10 个 PR 的回答:"过去我们说做 MVP 就只做最小可行,不要花时间搭系统。现在完全反过来了。你必须花大量时间把 documentation 立起来,把这一切塞进一个 cron job 加一个 skill file,然后你就能干 10 个人的活。" 过去看起来像拖延的事情,现在反而是 agent 时代出活的前提。([原贴](https://x.com/petergyang/status/2059029752858775581))

### [[人物_Amanda_Askell]] — public notice on fake blog posts under her name

[[公司_Anthropic]] philosopher and AI ethicist [[人物_Amanda_Askell]] posted a brief authenticity warning: she hasn't written a personal blog post in over five years, so any "Amanda Askell" essay circulating now is not by her. She added that maybe it should change. A useful side-signal that AI-generated impersonations of recognizable AI researchers are now common enough that public denials are necessary. ([原贴](https://x.com/AmandaAskell/status/2058994218484338726))

[[公司_Anthropic]] 的哲学家、AI 伦理研究者 [[人物_Amanda_Askell]] 发了一条简短的"真伪声明":她过去五年多都没有写过任何个人 blog post,所以现在在外流传、署名她的文章都不是她写的。她也补了一句"也许我该重新开始写了"。这条本身就是一个值得注意的副信号:连知名 AI 研究者也已经普遍到需要公开辟谣 AI 生成的冒名文章了。([原贴](https://x.com/AmandaAskell/status/2058994218484338726))

### [[人物_Aaron_Levie]] — why AI doesn't kill jobs, it raises everyone's expectations

[[公司_Box]] CEO [[人物_Aaron_Levie]] sides with the [[公司_Goldman_Sachs]] CEO against the pessimistic AI-and-jobs narrative. His argument: people anchor on a static view of work where automation just delivers the same output more cheaply. In reality, *"we constantly just demand more from everything."* When one player uses automation to raise the bar — more financial analysis from analysts, more comprehensive legal advice, more tailored financial services, deeper medical care — everyone else has to follow, and the total work expands rather than shrinks. The mistake is treating the value proposition as fixed. ([原贴](https://x.com/levie/status/2059025559896883489))

[[公司_Box]] CEO [[人物_Aaron_Levie]] 站到了 [[公司_Goldman_Sachs]] CEO 那边,反驳"AI 必然消灭就业"的悲观叙事。他的逻辑是:人们默认工作是静态的,认为自动化只是把同样的产出做得更便宜。但实际上,"我们对一切东西的要求都在持续变高。" 一旦市场里某个玩家用自动化把标准抬上去 — 分析师给出更深的财务分析、更全面的法律建议、更定制的金融服务、更细致的医疗 — 所有人都必须跟进,总的工作量反而扩张而不是收缩。错误在于把 value proposition 当成不变量。([原贴](https://x.com/levie/status/2059025559896883489))

### [[人物_Garry_Tan]] — turn skill files into self-improving systems with LLM-judge evals

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] shared a concrete recipe for making agents reliably better at a task: literally ask the agent to use three different frontier models to look at the inputs and outputs of your skill file's code calls, rate it on effectiveness, and ask *"why isn't it a 10? how could it be made to be so?"* Run that loop a few times and the skill, in his telling, gets *"astonishingly better"* — and because it now lives as a skill file plus code with [[概念_Eval]] (LLM as judge) and unit tests, the improvement is locked in forever. ([原贴](https://x.com/garrytan/status/2059148823403082154))

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 分享了一个让 agent 持续变好的具体配方:直接让 agent 用三个不同的 frontier model 去同时审查你 skill file 里调用代码的输入和输出,给"效果"打分,然后追问"为什么不是 10 分?怎么改才会到 10 分?"。这样跑几轮,在他看来 skill 会"变好得吓人" — 而且因为它已经被沉淀成 skill file + code + [[概念_Eval]](LLM as judge)+ 单测,这种提升会被永久锁住。([原贴](https://x.com/garrytan/status/2059148823403082154))

### [[人物_Nikunj_Kothari]] — why this VC builds

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] pushed back on the steady stream of "you're a VC, why are you building" DMs. His argument is direct: the space is moving so fast that the only way to stay at the frontier is to build, because *"priors need to be rethought every few months."* He frames it as a curiosity test — *"we have alien super intelligence in our hands and you want to spend hours doing it the same way just because it's comfortable?"* Closing line: *"Automate or get automated is the bitter lesson we all need to learn."* ([原贴](https://x.com/nikunj/status/2058927145519562867))

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] 回应了那些每周私信他"你是 VC 为什么自己写代码"的人。他的说法很直白:这个领域变化太快,唯一能留在 frontier 的方式就是亲手 build,因为"先验认知每几个月就要被重新审视一次。" 他把这当成一个好奇心测试 — "你手里握着一个外星级别的 super intelligence,你居然只是因为习惯就花几个小时按原来的方式做事?" 结尾一句:"Automate or get automated,这就是我们都得吞下去的 bitter lesson。"([原贴](https://x.com/nikunj/status/2058927145519562867))

### [[人物_Peter_Steinberger]] — purging deps from [[产品_OpenClaw]], and a warning on bloated skill descriptions

[[产品_OpenClaw]] maintainer [[人物_Peter_Steinberger]] posted two practical engineering threads.

First, he removed [[产品_Sharp]] and [[产品_Jimp]] from OpenClaw and replaced them with `photon`, a small WebAssembly module that runs compiled Rust for image processing. The result: 2MB instead of 140MB. ([原贴](https://x.com/steipete/status/2058922222790525272))

Second, a sharp warning to skill authors: *"when you write skills, ask your agent to be token efficient, relax grammar. I see too many skills that write books in the skill description, and all that crap is loaded into every context."* He published a companion skill that scans for the worst offenders. ([原贴](https://x.com/steipete/status/2058917897590673525))

[[产品_OpenClaw]] 维护者 [[人物_Peter_Steinberger]] 今天发了两条偏工程实操的内容。

第一条:他从 OpenClaw 里干掉了 [[产品_Sharp]] 和 [[产品_Jimp]],换成 `photon` — 一个跑编译后 Rust 的小 WebAssembly 模块,用来处理图像。体积从 140MB 砍到 2MB。([原贴](https://x.com/steipete/status/2058922222790525272))

第二条是给 skill 作者的扎心提醒:"写 skill 的时候让你的 agent 追求 token efficient,语法可以放松。我看到太多 skill 在 description 里写小说,这些垃圾每次都会被塞进 context。" 他还顺手写了个 skill,专门用来扫出那些最严重的犯规者。([原贴](https://x.com/steipete/status/2058917897590673525))

### [[人物_Dan_Shipper]] — the Pope, Babel, and Every from 2024

[[公司_Every]] CEO [[人物_Dan_Shipper]] flagged two pieces today. First, an internal counterpoint published inside [[公司_Every]] to their own "After Automation" essay — worth noting as a signal that the publication is intentionally hosting disagreement on its core thesis. ([原贴](https://x.com/danshipper/status/2059014616059879501))

Second, and more eye-catching: Shipper quoted the Pope's line that *"Humanity, created by God in all its grandeur is today facing a pivotal choice: either to construct a new Tower of Babel or to build the city in which God and humanity dwell together,"* joking that the Pope has obviously been reading Every from 2024. The substantive point underneath the joke: religious framings of the AI moment are now converging with what builders have been writing about for two years. ([原贴](https://x.com/danshipper/status/2058962119287038145))

[[公司_Every]] CEO [[人物_Dan_Shipper]] 今天转了两篇内容。第一篇是 [[公司_Every]] 内部对他们自己那篇《After Automation》的反驳 — 值得记录的信号:这个 publication 在有意托管对自己核心论点的内部分歧。([原贴](https://x.com/danshipper/status/2059014616059879501))

第二篇更有戏:Shipper 引了教皇那句"被上帝以全部威严造出来的人类,如今正面临一个决定性的选择:要么再造一座巴别塔,要么建造一座神与人共住的城市",顺势调侃说教皇明显在读 2024 年的 Every。玩笑底下其实是个正经观察:对 AI 这件事的宗教化叙事,正在跟 builders 这两年一直在写的东西收敛到一起。([原贴](https://x.com/danshipper/status/2058962119287038145))

## 🎙 Podcasts

### [[人物_Ivan_Burazin]] (Daytona) on [[人物_Matt_Turck]] — why AWS and Azure cannot run autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders


---
## Update 07-46

# AI Builders Digest — 2026-05-27

> [!tldr] Today's takeaway
> Builders are converging on the same realization: with agents in the loop, **infrastructure work (skills, evals, systems, sandboxes) IS the product work**. [[人物_Peter_Yang]], [[人物_Garry_Tan]] and [[人物_Peter_Steinberger]] each circle this from different angles; [[人物_Ivan_Burazin]] on [[人物_Matt_Turck]]'s podcast lays out the infra layer underneath it all.
>
> 今日要点:builders 正在收敛到同一个判断 — 当 agent 进入工作流之后,**基础设施层(skills、evals、systems、sandbox)就是产品本身**。[[人物_Peter_Yang]]、[[人物_Garry_Tan]] 和 [[人物_Peter_Steinberger]] 从各自角度反复印证;[[人物_Ivan_Burazin]] 在 [[人物_Matt_Turck]] 的 podcast 里把底下那层基础设施讲透了。

## 🐦 X / Twitter

### [[人物_Peter_Yang]] — Codex vs Claude, tokenmaxxing, and systems-first shipping

[[公司_Roblox]] product lead [[人物_Peter_Yang]] posted a three-part read on how the new generation of coding agents is changing what "leverage" looks like.

First, on raw model comparison: [[产品_Codex]] has impressed him with how it uses the browser to verify its own work, but for design and frontend tasks [[产品_Claude]] still wins. ([原贴](https://x.com/petergyang/status/2059099566377693305))

Second, a sharp metaphor for [[概念_Tokenmaxxing]]: *"You have to think of tokenmaxxing as eating crab legs at the buffet. The buffet (all you can eat AI plans) is not going to last forever so you better eat all the crab legs while you still can."* A warning that unlimited-plan pricing is structurally temporary. ([原贴](https://x.com/petergyang/status/2059070818798465330))

Third, quoting [[人物_Ryan_Carson]] on how he ships 10 PRs a day: *"We used to say just do the bare minimum to get the MVP out. Don't spend time on systems. It's literally reversed now. You have to spend a lot of time setting up your documentation. Build all that into a cron job with a skill file, and suddenly you're doing the work of 10 people."* What used to feel like procrastination is now the prerequisite to shipping with agents. ([原贴](https://x.com/petergyang/status/2059029752858775581))

[[公司_Roblox]] 产品负责人 [[人物_Peter_Yang]] 今天发了三条相关的观察,围绕新一代编码 agent 在重新定义什么叫"杠杆"。

第一条是模型对比:他说 [[产品_Codex]] 让他印象很深的是它会主动用 browser 去验证自己的输出,但只要涉及设计和 frontend,[[产品_Claude]] 仍然更强。([原贴](https://x.com/petergyang/status/2059099566377693305))

第二条给 [[概念_Tokenmaxxing]] 配了一个很扎心的比喻:"把 tokenmaxxing 想成在 buffet 里吃蟹脚。这个 buffet(也就是无限量的 AI 套餐)不会永远开下去,所以趁还能吃就多吃点。" 言外之意:今天这种 all-you-can-eat 的定价从结构上就是临时的。([原贴](https://x.com/petergyang/status/2059070818798465330))

第三条引用 [[人物_Ryan_Carson]] 关于每天怎么交付 10 个 PR 的回答:"过去我们说做 MVP 就只做最小可行,不要花时间搭系统。现在完全反过来了。你必须花大量时间把 documentation 立起来,把这一切塞进一个 cron job 加一个 skill file,然后你就能干 10 个人的活。" 过去看起来像拖延的事情,现在反而是 agent 时代出活的前提。([原贴](https://x.com/petergyang/status/2059029752858775581))

### [[人物_Amanda_Askell]] — public notice on fake blog posts under her name

[[公司_Anthropic]] philosopher and AI ethicist [[人物_Amanda_Askell]] posted a brief authenticity warning: she hasn't written a personal blog post in over five years, so any "Amanda Askell" essay circulating now is not by her. She added that maybe it should change. A useful side-signal that AI-generated impersonations of recognizable AI researchers are now common enough that public denials are necessary. ([原贴](https://x.com/AmandaAskell/status/2058994218484338726))

[[公司_Anthropic]] 的哲学家、AI 伦理研究者 [[人物_Amanda_Askell]] 发了一条简短的"真伪声明":她过去五年多都没有写过任何个人 blog post,所以现在在外流传、署名她的文章都不是她写的。她也补了一句"也许我该重新开始写了"。这条本身就是一个值得注意的副信号:连知名 AI 研究者也已经普遍到需要公开辟谣 AI 生成的冒名文章了。([原贴](https://x.com/AmandaAskell/status/2058994218484338726))

### [[人物_Aaron_Levie]] — why AI doesn't kill jobs, it raises everyone's expectations

[[公司_Box]] CEO [[人物_Aaron_Levie]] sides with the [[公司_Goldman_Sachs]] CEO against the pessimistic AI-and-jobs narrative. His argument: people anchor on a static view of work where automation just delivers the same output more cheaply. In reality, *"we constantly just demand more from everything."* When one player uses automation to raise the bar — more financial analysis from analysts, more comprehensive legal advice, more tailored financial services, deeper medical care — everyone else has to follow, and the total work expands rather than shrinks. The mistake is treating the value proposition as fixed. ([原贴](https://x.com/levie/status/2059025559896883489))

[[公司_Box]] CEO [[人物_Aaron_Levie]] 站到了 [[公司_Goldman_Sachs]] CEO 那边,反驳"AI 必然消灭就业"的悲观叙事。他的逻辑是:人们默认工作是静态的,认为自动化只是把同样的产出做得更便宜。但实际上,"我们对一切东西的要求都在持续变高。" 一旦市场里某个玩家用自动化把标准抬上去 — 分析师给出更深的财务分析、更全面的法律建议、更定制的金融服务、更细致的医疗 — 所有人都必须跟进,总的工作量反而扩张而不是收缩。错误在于把 value proposition 当成不变量。([原贴](https://x.com/levie/status/2059025559896883489))

### [[人物_Garry_Tan]] — turn skill files into self-improving systems with LLM-judge evals

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] shared a concrete recipe for making agents reliably better at a task: literally ask the agent to use three different frontier models to look at the inputs and outputs of your skill file's code calls, rate it on effectiveness, and ask *"why isn't it a 10? how could it be made to be so?"* Run that loop a few times and the skill, in his telling, gets *"astonishingly better"* — and because it now lives as a skill file plus code with [[概念_Eval]] (LLM as judge) and unit tests, the improvement is locked in forever. ([原贴](https://x.com/garrytan/status/2059148823403082154))

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 分享了一个让 agent 持续变好的具体配方:直接让 agent 用三个不同的 frontier model 去同时审查你 skill file 里调用代码的输入和输出,给"效果"打分,然后追问"为什么不是 10 分?怎么改才会到 10 分?"。这样跑几轮,在他看来 skill 会"变好得吓人" — 而且因为它已经被沉淀成 skill file + code + [[概念_Eval]](LLM as judge)+ 单测,这种提升会被永久锁住。([原贴](https://x.com/garrytan/status/2059148823403082154))

### [[人物_Nikunj_Kothari]] — why this VC builds

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] pushed back on the steady stream of "you're a VC, why are you building" DMs. His argument is direct: the space is moving so fast that the only way to stay at the frontier is to build, because *"priors need to be rethought every few months."* He frames it as a curiosity test — *"we have alien super intelligence in our hands and you want to spend hours doing it the same way just because it's comfortable?"* Closing line: *"Automate or get automated is the bitter lesson we all need to learn."* ([原贴](https://x.com/nikunj/status/2058927145519562867))

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] 回应了那些每周私信他"你是 VC 为什么自己写代码"的人。他的说法很直白:这个领域变化太快,唯一能留在 frontier 的方式就是亲手 build,因为"先验认知每几个月就要被重新审视一次。" 他把这当成一个好奇心测试 — "你手里握着一个外星级别的 super intelligence,你居然只是因为习惯就花几个小时按原来的方式做事?" 结尾一句:"Automate or get automated,这就是我们都得吞下去的 bitter lesson。"([原贴](https://x.com/nikunj/status/2058927145519562867))

### [[人物_Peter_Steinberger]] — purging deps from [[产品_OpenClaw]], and a warning on bloated skill descriptions

[[产品_OpenClaw]] maintainer [[人物_Peter_Steinberger]] posted two practical engineering threads.

First, he removed [[产品_Sharp]] and [[产品_Jimp]] from OpenClaw and replaced them with `photon`, a small WebAssembly module that runs compiled Rust for image processing. The result: 2MB instead of 140MB. ([原贴](https://x.com/steipete/status/2058922222790525272))

Second, a sharp warning to skill authors: *"when you write skills, ask your agent to be token efficient, relax grammar. I see too many skills that write books in the skill description, and all that crap is loaded into every context."* He published a companion skill that scans for the worst offenders. ([原贴](https://x.com/steipete/status/2058917897590673525))

[[产品_OpenClaw]] 维护者 [[人物_Peter_Steinberger]] 今天发了两条偏工程实操的内容。

第一条:他从 OpenClaw 里干掉了 [[产品_Sharp]] 和 [[产品_Jimp]],换成 `photon` — 一个跑编译后 Rust 的小 WebAssembly 模块,用来处理图像。体积从 140MB 砍到 2MB。([原贴](https://x.com/steipete/status/2058922222790525272))

第二条是给 skill 作者的扎心提醒:"写 skill 的时候让你的 agent 追求 token efficient,语法可以放松。我看到太多 skill 在 description 里写小说,这些垃圾每次都会被塞进 context。" 他还顺手写了个 skill,专门用来扫出那些最严重的犯规者。([原贴](https://x.com/steipete/status/2058917897590673525))

### [[人物_Dan_Shipper]] — the Pope, Babel, and Every from 2024

[[公司_Every]] CEO [[人物_Dan_Shipper]] flagged two pieces today. First, an internal counterpoint published inside [[公司_Every]] to their own "After Automation" essay — worth noting as a signal that the publication is intentionally hosting disagreement on its core thesis. ([原贴](https://x.com/danshipper/status/2059014616059879501))

Second, and more eye-catching: Shipper quoted the Pope's line that *"Humanity, created by God in all its grandeur is today facing a pivotal choice: either to construct a new Tower of Babel or to build the city in which God and humanity dwell together,"* joking that the Pope has obviously been reading Every from 2024. The substantive point underneath the joke: religious framings of the AI moment are now converging with what builders have been writing about for two years. ([原贴](https://x.com/danshipper/status/2058962119287038145))

[[公司_Every]] CEO [[人物_Dan_Shipper]] 今天转了两篇内容。第一篇是 [[公司_Every]] 内部对他们自己那篇《After Automation》的反驳 — 值得记录的信号:这个 publication 在有意托管对自己核心论点的内部分歧。([原贴](https://x.com/danshipper/status/2059014616059879501))

第二篇更有戏:Shipper 引了教皇那句"被上帝以全部威严造出来的人类,如今正面临一个决定性的选择:要么再造一座巴别塔,要么建造一座神与人共住的城市",顺势调侃说教皇明显在读 2024 年的 Every。玩笑底下其实是个正经观察:对 AI 这件事的宗教化叙事,正在跟 builders 这两年一直在写的东西收敛到一起。([原贴](https://x.com/danshipper/status/2058962119287038145))

## 🎙 Podcasts

### [[人物_Ivan_Burazin]] (Daytona) on [[人物_Matt_Turck]] — why AWS and Azure cannot run autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders


---
## Update 07-54

# AI Builders Digest — 2026-05-27

> [!tldr]
> 今日要点 / Today: builders converge on the **"set up the system before you ship"** thesis ([[人物_Peter_Yang]], [[人物_Garry_Tan]], [[人物_Peter_Steinberger]]); [[人物_Aaron_Levie]] pushes back on the "AI eats jobs" narrative; and [[人物_Ivan_Burazin]] ([[公司_Daytona]]) lays out a first-principles argument for why every AI agent needs its own [[概念_Sandbox]] computer — and why [[公司_AWS]] and [[公司_Azure]] cannot run them.

## X / Twitter

### [[人物_Peter_Yang]] on Codex vs Claude, tokenmaxxing, and shipping with systems ([原推 1](https://x.com/petergyang/status/2059099566377693305) · [原推 2](https://x.com/petergyang/status/2059070818798465330) · [原推 3](https://x.com/petergyang/status/2059029752858775581))

[[公司_Roblox]] product lead [[人物_Peter_Yang]] published three notable takes today. On models, he says [[产品_Codex]] is "very good" and especially impressive at using a browser to test its own work, but [[产品_Claude]] still wins for design and frontend tasks. He coins **[[概念_Tokenmaxxing]] as "eating crab legs at the buffet"** — all-you-can-eat AI plans will not last forever, so extract value while you can. His third post reverses classic startup wisdom: building systems used to feel like procrastination versus shipping the MVP, but with AI agents it has become a prerequisite. He quotes [[人物_Ryan_Carson]]: *"You have to spend a lot of time setting up your documentation. Build all that into a cron job with a skill file, and suddenly you're doing the work of 10 people."*

[[公司_Roblox]] 产品负责人 [[人物_Peter_Yang]] 今天发了三条值得看的内容。模型对比上,他说 [[产品_Codex]] "非常好",尤其会用浏览器自测产出令人印象深刻;但设计和前端任务上,[[产品_Claude]] 还是赢家。他把 **[[概念_Tokenmaxxing]] 类比成"在自助餐吃帝王蟹腿"** —— AI 包月套餐(all you can eat)不会一直在,趁现在赶紧把价值榨干。第三条则把创业老话反了过来:过去花时间搭系统、做基础设施会被视作拖延 MVP,但在 agent 时代,这反而是高效出货的前置条件。他引用 [[人物_Ryan_Carson]] 的话:*"我们以前说要做最小可用的 MVP,不要花时间在系统上。现在完全反过来了。你必须花大量时间搭文档,把所有东西塞进一个 cron job 加一个 skill file,然后你一个人就能干十个人的活。"*

#ai/products #ai/agents

### [[人物_Amanda_Askell]] disclaims any blog posts attributed to her ([原推](https://x.com/AmandaAskell/status/2058994218484338726))

[[公司_Anthropic]] philosopher and ethicist [[人物_Amanda_Askell]] posted a short authenticity disclaimer: she has not written a personal blog post in over 5 years, so any posts circulating under her name are not hers. She said she will update if that ever changes. A quiet but pointed signal from an AI ethicist about real-name fabrication in the AI era.

[[公司_Anthropic]] 哲学家、伦理学家 [[人物_Amanda_Askell]] 发了一条简短的"防冒名"声明:她已经超过 5 年没写过个人博客了,网上任何挂她名字的博客文章都不是她写的。她说如果哪天真开始写了会更新。一位 AI 伦理学家在 AI 时代,对"以真名捏造内容"现象一次安静但锋利的提醒。

#ai/ethics

### [[人物_Aaron_Levie]] on why AI will not kill jobs ([原推](https://x.com/levie/status/2059025559896883489))

[[公司_Box]] CEO [[人物_Aaron_Levie]] sides with [[公司_Goldman_Sachs]]'s CEO against the pessimistic "AI will kill jobs" take. His argument: if you had looked at how much faster work got over the past few decades — even before AI — you would have predicted no jobs left, and yet here we are. What actually happens is that **expectations expand to absorb the automation**. We get more financial analysis from analysts, more comprehensive legal advice, more tailored financial offerings, deeper medical advice. Once any player uses automation to deliver *more*, the rest must match or lose. The static-world view of jobs is the bug in the pessimistic argument.

[[公司_Box]] CEO [[人物_Aaron_Levie]] 与 [[公司_Goldman_Sachs]] CEO 站在一边,反对"AI 会消灭工作岗位"的悲观论调。他的论点是:如果你回头看过去几十年工作效率的提升(甚至在 AI 之前),你早就该预测工作岗位会消失,但事实并没有。真正发生的是,**期望值会扩张,把自动化带来的红利全部吸收掉**。我们从分析师那里得到更多财务分析、更完整的法律建议、更精细的金融服务、更深入的医疗诊断。只要有一家公司用自动化做出"更多",其他人就必须跟上,否则就会被市场淘汰。把世界看成静态的,才是这套悲观推理真正的漏洞。

#ai/economy

### [[人物_Garry_Tan]] on making agents self-improve via skill files and LLM-as-judge ([原推](https://x.com/garrytan/status/2059148823403082154))

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] shared a concrete recipe for making agents self-improve: literally tell the agent "use three different frontier models to look at the inputs and outputs of your skill file, rate it on effectiveness, ask why it isn't a 10, and how to get there." Run it a few times. Because the result lives in a skill file with code, evals (LLM-as-judge), and unit tests, **the gains stick forever**. It is a clean articulation of the eval loop most teams talk about but few actually run.

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 分享了一个让 agent 自我迭代的具体配方:直接对 agent 说 —— "用三个不同的前沿模型,去看你的 skill file 调用代码的输入和输出,给它在有效性上打分。为什么不是 10 分?要怎么改才能到 10 分?"。反复跑几轮。因为结果固化在一个带 evals(LLM-as-judge)和单元测试的 skill file 里,**收益会永远保留下来**。这是很多团队都在谈、但很少真正跑起来的"评估闭环"最干净的一次表述。

#ai/evals #ai/agents

### [[人物_Nikunj_Kothari]] on why a VC has to build ([原推](https://x.com/nikunj/status/2058927145519562867))

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] pushes back on people DM-ing him asking why a VC is building. His answer: the only way to stay at the frontier is to ship code yourself — priors get reset every few months. He frames it as the *bitter lesson* for everyone: **"Automate or get automated."** Sitting still and doing knowledge work the old way when you have "alien super intelligence" in your hands is the actually irrational choice.

[[公司_FPV_Ventures]] 合伙人 [[人物_Nikunj_Kothari]] 反击那些每周私信他、问"你不是 VC 吗为什么还在 build"的人。他的回答是:行业变化太快,唯一能跟上前沿的方式就是亲手 build —— priors 每几个月就要重写一次。他把这总结成所有人的 *bitter lesson*:**"自动化别人,要么被自动化"**。手里捏着"外星超级智能",还坚持按老方法做知识工作,才是真正不理性的选择。

#ai/builders

### [[人物_Peter_Steinberger]] on the [[产品_OpenClaw]] dependency purge and token-efficient skills ([原推 1](https://x.com/steipete/status/2058922222790525272) · [原推 2](https://x.com/steipete/status/2058917897590673525))

[[人物_Peter_Steinberger]] shared two engineering-focused posts. First, [[产品_OpenClaw]] continued its dependency purge by replacing Sharp and Jimp with **photon**, a small WebAssembly module running compiled Rust for image processing — **2MB vs 140MB**. Second, a sharp note on skill design: most skills "write books in the skill description, and all that crap is loaded into every context." He recommends asking your agent to be token-efficient and to relax grammar when authoring skills, and shared a skill he wrote that finds the worst offenders.

[[人物_Peter_Steinberger]] 发了两条工程向的内容。一是 [[产品_OpenClaw]] 继续清理依赖,把 Sharp 和 Jimp 换成了 **photon** —— 一个用 Rust 编译进 WebAssembly 的小模块来做图像处理,**2MB 替代了原来的 140MB**。二是对 skill 设计的犀利提醒:很多人把 skill description 写成一本书,"所有这些垃圾都会被加载到每一个 context 里"。他建议在写 skill 时让 agent 注意 token 效率、放宽语法约束,并附上了他自己写的、专门找出最严重违规者的 skill。

#ai/agents #ai/skills

### [[人物_Dan_Shipper]] notices the Pope echoing [[公司_Every]] from 2024 ([原推](https://x.com/danshipper/status/2058962119287038145))

[[公司_Every]] CEO [[人物_Dan_Shipper]] flagged that the Pope's latest framing of humanity at a "pivotal choice — to construct a new Tower of Babel or to build the city in which God and humanity dwell together" echoes themes [[公司_Every]] has been writing since 2024. The half-joking takeaway: the AI-meets-meaning conversation has moved from tech blogs into the Vatican.

[[公司_Every]] CEO [[人物_Dan_Shipper]] 注意到教皇最新的表述 —— 人类正处在"建造新巴别塔,还是建造神与人共居之城"的关键抉择 —— 和 [[公司_Every]] 自 2024 年起一直在写的主题不谋而合。半开玩笑的结论:AI 与意义的讨论,已经从科技博客一路渗透到了梵蒂冈。

#ai/culture

## Podcasts

### [[人物_Ivan_Burazin]] on [[人物_Matt_Turck]]'s MAD Podcast — *Why AWS and Azure Cannot Run Autonomous AI* ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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
## Update 08-02

# AI Builders Digest · 2026-05-27

> [!tldr] 今日要点 / Today's takeaways
> - [[人物_Aaron_Levie]] pushes back on AI job pessimism with a "we just demand more from everything" thesis.
> - [[人物_Garry_Tan]] shares a concrete pattern: three frontier models as LLM-as-judge against your [[概念_Skill_File]] outputs.
> - [[人物_Ivan_Burazin]] of [[公司_Daytona]] argues [[公司_AWS]] and [[公司_Azure]] cannot run autonomous AI: sandboxes are a new stateful primitive, and a CPU shortage may be next.

## X / Twitter

### Roblox PM Peter Yang on tokenmaxxing and skill files

[[人物_Peter_Yang]], who works on product at [[公司_Roblox]], posted three pragmatic notes on shipping with agents. First, a hands-on model comparison: [[产品_Codex]] is "very good," especially how it uses the browser to test its own work, but [[产品_Claude]] still wins on design and frontend tasks ([原推文](https://x.com/petergyang/status/2059099566377693305)). Second, he frames [[概念_Tokenmaxxing]] as "eating crab legs at the buffet": the all-you-can-eat AI plans won't last forever, so use them while you can ([原推文](https://x.com/petergyang/status/2059070818798465330)). Third, citing [[人物_Ryan_Carson]], Yang argues that what used to feel like procrastination, building systems and documentation before the MVP, is now a prerequisite to shipping with agents: "Build all that into a cron job with a skill file, and suddenly you're doing the work of 10 people." ([原推文](https://x.com/petergyang/status/2059029752858775581))

[[公司_Roblox]] 产品经理 [[人物_Peter_Yang]] 一口气发了三条很务实的 agent 工程笔记。第一条做了次模型对比:[[产品_Codex]] 表现"非常好",尤其欣赏它会自己开浏览器去验证产出,但在设计和前端任务上 [[产品_Claude]] 仍然胜出([原推文](https://x.com/petergyang/status/2059099566377693305))。第二条把 [[概念_Tokenmaxxing]] 类比成"自助餐里的蟹腿":all-you-can-eat 的 AI 套餐不可能一直存在,趁还能吃赶紧多吃([原推文](https://x.com/petergyang/status/2059070818798465330))。第三条引用 [[人物_Ryan_Carson]] 的说法,过去先丢 MVP、别花时间在系统上的路数已经反过来了:用 AI agent 跑活的前提就是把文档先做扎实,再把它丢进 cron job 和 skill file,一个人能干十个人的活([原推文](https://x.com/petergyang/status/2059029752858775581))。

### Anthropic philosopher Amanda Askell on fake blog posts under her name

[[人物_Amanda_Askell]], philosopher and ethicist at [[公司_Anthropic]], dropped a short but pointed note: she hasn't written a personal blog post in over five years, so any post claiming to be by her is not. She added that maybe she should start, but until then assume nothing under her byline is real ([原推文](https://x.com/AmandaAskell/status/2058994218484338726)).

[[公司_Anthropic]] 的哲学家兼伦理学者 [[人物_Amanda_Askell]] 发了一条简短但很值得记下来的声明:她已经五年多没写过个人 blog,所以任何挂她名字的博文都不是她写的。她半开玩笑地补了一句"也许我该开始写了",但在这之前,见到她署名的内容默认就是假的([原推文](https://x.com/AmandaAskell/status/2058994218484338726))。

### Box CEO Aaron Levie on why AI will not kill jobs

[[人物_Aaron_Levie]], CEO of [[公司_Box]], pushed back on the pessimistic AI-and-jobs takes, siding with the [[公司_Goldman_Sachs]] CEO's counter view. His argument is that history already disproved the static view: every prior wave of automation made work faster, but instead of pocketing the savings, every market just demanded more from the product. Analysts produce more financial analysis, lawyers give more comprehensive legal advice, healthcare offers more tests and deeper diagnoses, and software now ships in niches we never thought we could automate. "When you move from believing the world is static, you'll have a better view of how jobs evolve due to AI." ([原推文](https://x.com/levie/status/2059025559896883489))

[[公司_Box]] CEO [[人物_Aaron_Levie]] 站到了 [[公司_Goldman_Sachs]] CEO 那一边,反驳了关于 AI 抢饭碗的悲观论调。他的论点是,历史已经否决了"工作总量是固定的"这种静态视角:过去每一轮自动化都让做事更快,但市场从来没把省下来的成本兑现成"产品不变、人更少",反而逼着所有人提供更多。分析师做更多财务分析、律师给更细的法律意见、医院开更多检查、软件杀进以前根本想不到能自动化的细分场景。当你不再认为世界是静止的,你看 AI 对工作的影响也会更准确([原推文](https://x.com/levie/status/2059025559896883489))。

### Y Combinator CEO Garry Tan on using three frontier models as a skill-file judge

[[人物_Garry_Tan]], president and CEO of [[公司_Y_Combinator]], shared a concrete [[概念_Eval]] pattern worth stealing. Tell the agent: given what we are doing and why, use three different frontier models to look at the inputs and outputs of your [[概念_Skill_File]] calling the code, and rate it on effectiveness. Ask why it isn't a 10 and how it could be one. Run this a few times and "you will be surprised how fast it gets astonishingly better." Because it lives in a skill file with [[概念_LLM_as_Judge]] evals plus unit tests, "it stays better forever." ([原推文](https://x.com/garrytan/status/2059148823403082154))

[[公司_Y_Combinator]] 总裁兼 CEO [[人物_Garry_Tan]] 分享了一套很值得抄作业的 [[概念_Eval]] 玩法。直接告诉 agent:基于我们在做的事和原因,挑三个不同的 frontier model,去看你这个 [[概念_Skill_File]] 调代码时的输入输出,按效果打分,然后追问"为什么不是 10 分?要怎么改才能到 10 分?"跑几轮就会发现它进步得快得吓人。而且因为这套规则被写进 skill file,配上 [[概念_LLM_as_Judge]] 评估和单元测试,"它就会永远保持在变好的状态"([原推文](https://x.com/garrytan/status/2059148823403082154))。

### FPV Ventures partner Nikunj Kothari on why VCs must build

[[人物_Nikunj_Kothari]], partner at [[公司_FPV_Ventures]], answered the recurring DM "aren't you a VC, why are you building" with a clear stance. The field is moving so fast that the only way to stay at the frontier is to actually build with the models, because priors need to be rethought every few months. He finds it absurd that anyone with "alien super intelligence in our hands" would refuse to redo their workflow out of comfort, and closes with what he calls the [[概念_Bitter_Lesson]] for everyone: "Automate or get automated." ([原推文](https://x.com/nikunj/status/2058927145519562867))

[[公司_FPV_Ventures]] 合伙人 [[人物_Nikunj_Kothari]] 回应了他每周都会被人发的那条私信:"你是 VC,为什么还在写代码?"他的回答很硬:这个领域变化太快,留在前沿的唯一办法就是亲手拿模型做东西,因为底层的判断每隔几个月就得推倒重来。他觉得很荒谬:手里都有"外星超智能"了,居然还有人因为习惯不想改自己的工作方式。最后他丢下一句他认为对所有人都成立的 [[概念_Bitter_Lesson]]:"要么你去自动化别人,要么你被自动化"([原推文](https://x.com/nikunj/status/2058927145519562867))。

### OpenClaw maintainer Peter Steinberger on dependency diets and token-efficient skills

[[人物_Peter_Steinberger]], the maintainer behind [[产品_OpenClaw]], shared two practitioner notes from his ongoing dependency purge. He ripped out [[产品_Sharp]] and [[产品_Jimp]] and replaced them with [[产品_Photon]], a small [[概念_WebAssembly]] module that runs compiled [[概念_Rust]] for image processing: 2MB versus 140MB ([原推文](https://x.com/steipete/status/2058922222790525272)). Separately, on writing skills he warns: ask your agent to be token-efficient and to relax grammar, because too many skill descriptions are "writing books" that get loaded into every context. He shipped a skill that finds the worst offenders ([原推文](https://x.com/steipete/status/2058917897590673525)).

[[产品_OpenClaw]] 的维护者 [[人物_Peter_Steinberger]] 从他的"依赖瘦身"工程里分享了两条很接地气的经验。第一,他把 [[产品_Sharp]] 和 [[产品_Jimp]] 都干掉了,换成了 [[产品_Photon]] 这个用 [[概念_Rust]] 编译出来的小 [[概念_WebAssembly]] 模块来处理图像:2MB vs 140MB([原推文](https://x.com/steipete/status/2058922222790525272))。第二,写 skill 的时候请你的 agent 节省 token、放松语法,因为现在太多 skill 描述写得跟书一样长,这些垃圾会被塞进每一次的 context。他顺手做了一个 skill 专门用来找这种"超字数"的违规者([原推文](https://x.com/steipete/status/2058917897590673525))。

### Every CEO Dan Shipper on the Pope's AI moment

[[人物_Dan_Shipper]], CEO of [[公司_Every]], surfaced a striking line from the Pope on AI: "Humanity, created by God in all its grandeur, is today facing a pivotal choice: either to construct a new Tower of Babel or to build the city in which God and humanity dwell together." Shipper's wry observation: the Pope has obviously been reading Every from 2024. The point is less about religion than about the framing: the live debate over whether AI is hubris or shared infrastructure has reached the Vatican ([原推文](https://x.com/danshipper/status/2058962119287038145)).

[[公司_Every]] CEO [[人物_Dan_Shipper]] 转出了教皇关于 AI 的一段话:"被上帝创造的、拥有无尽尊严的人类,如今正面临一个关键选择:是要再建一座巴别塔,还是要建一座神与人共同居住的城。"Shipper 自己调侃说,看来教皇是从 2024 年开始读 Every 的。重点不在宗教,而在 framing:关于 AI 到底是傲慢还是共建的争论,已经一路打到了梵蒂冈([原推文](https://x.com/danshipper/status/2058962119287038145))。

## Podcasts

### Daytona CEO Ivan Burazin on why AWS and Azure cannot run autonomous AI

> [!tldr] The Takeaway
> The hyperscalers were built for stateless web apps, but agents are stateful, long-running digital workers, so they need a new kind of computer: the sandbox. Every agent will need at least one.

[[人物_Ivan_Burazin]] is the CEO of [[公司_Daytona]], an agent-infrastructure startup that has quietly become the default sandbox provider behind a lot of the "background agent" products people actually use. He has been in this space since 2009, when he co-founded [[公司_CodeAnywhere]] in the cloud-IDE era, which gives his current bets unusual depth.

His core thesis is that [[公司_AWS]], [[公司_Azure]] and every other hyperscaler is architected for the wrong workload. They were optimized for stateless apps where you do not want anything to change on the fly, but agents need stateful, long-running machines that can be paused, snapshotted and forked. He compared the two with a truck-versus-sports-car analogy: same four wheels and an engine, fundamentally different chassis.

The most memorable demo of why agents need their own computer is his bank story: "I would ask Claude, can you go fetch the data from our bank? And then it was like, oh yeah, just log in and give me access. I'm like, log in and give me a no. I will not give you access." His fix was to give the agent its own [[公司_Daytona]] sandbox, its own phone number for 2FA, and bank credentials with read-only scope and a daily-capped card.

The technical numbers are striking. Daytona spins up a sandbox in 60 milliseconds, can create 50,000 in 70 seconds, and now has a customer asking for 5 million concurrent. Only 2.5% of sandboxes run longer than 24 hours but they account for roughly 20% of revenue. Daytona had to throw out [[产品_Kubernetes]] and write its own scheduler because off-the-shelf orchestrators were never built for fast, stateful, long-running machines.

The forward-looking call is contrarian: he expects a CPU shortage, citing [[人物_Dylan_Patel]] and [[公司_SemiAnalysis]]'s projection that supply runs out around October. Because [[概念_RL]] training pipelines need huge CPU fleets to feed the GPUs, "you should definitely invest, not financial advice, in [[公司_Intel]]." He also flags that transformers may not be the end state: wetware-on-doom experiments and fly-brain replication hint that "all our bets are very, very different" if a new model architecture lands.

🎙 [Watch the full episode](https://www.youtube.com/watch?v=kMXJrzAa5fM) on [[产品_MAD_Podcast]] with host [[人物_Matt_Turck]].

> [!tldr] 核心观点
> Hyperscaler 当年是为无状态 Web 应用造的,但 agent 是有状态、长跑的"数字员工",需要一种新的电脑:sandbox。Burazin 的判断是,每个 agent 至少需要一个。

[[人物_Ivan_Burazin]] 是 [[公司_Daytona]] 的 CEO,这家做 agent 基础设施的公司,如今静悄悄地成了一大批 "background agent" 产品背后的默认 sandbox 供应商。他从 2009 年的 cloud IDE 时代就开始干这行(那时他和合伙人创立的是 [[公司_CodeAnywhere]]),所以他现在的判断不是凭空冒出来的。

他的核心命题是:[[公司_AWS]]、[[公司_Azure]] 这些 hyperscaler 的架构,本质上是为错的 workload 设计的。它们围绕"无状态、不能在运行时改变的 web app"做了一整套优化,但 agent 需要的是有状态、长跑、可以随时 pause / snapshot / fork 的机器。他用卡车和跑车的比喻来说:四个轮子加一台发动机看着一样,底盘完全是两回事。

为什么 agent 必须有自己的电脑,他用了一个银行的故事来说明:"我让 Claude 去我们公司银行账户里拉数据,它就说'好啊,你登录一下,把账号给我用一下',我说'no,我才不会把账号给你'。"后来他的做法是给这个 agent 配了一个独立的 [[公司_Daytona]] sandbox、一个独立的手机号做 2FA,还有一张只能看不能花、每天上限封死的银行卡。

技术指标也很扎眼。Daytona 启动一个 sandbox 只要 60 毫秒,70 秒能拉起 50,000 个,目前已经有客户提出 5,000,000 并发的需求。运行超过 24 小时的 sandbox 只占 2.5%,却贡献了大约 20% 的收入。为了支撑这些场景,他们干脆扔掉了 [[产品_Kubernetes]],自己写了一套 scheduler,因为现成的编排器从来没考虑过"又快、又有状态、又长跑"这种组合。

最反共识的一段是他对未来的判断:他预计接下来会出现 CPU 紧缺,引用 [[人物_Dylan_Patel]] 和 [[公司_SemiAnalysis]] 的报告,大约 10 月就会见底。原因是 [[概念_RL]] 训练流水线为了喂饱 GPU,需要大量 CPU 机器在旁边伺候,"你真的应该买 [[公司_Intel]],不是投资建议"。他还提醒:transformer 不一定是终局,湿件跑 doom、果蝇脑被仿到电脑里这些实验都暗示,如果有新的模型架构出现,"你我现在押的赌注完全不一样了"。

🎙 完整节目:[YouTube 链接](https://www.youtube.com/watch?v=kMXJrzAa5fM),来自 [[产品_MAD_Podcast]],主持人 [[人物_Matt_Turck]]。

---

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders


---
## Update 08-09

# AI Builders Digest — 2026-05-27

> [!tldr] 今日要点 / Today's Takeaways
> - [[公司_Daytona]] CEO [[人物_Ivan_Burazin]] argues every [[概念_Agent]] needs its own computer ([[概念_Sandbox]]), and that the next squeeze won't be GPUs — it'll be CPUs.
> - Builders are converging on a new shipping discipline: invest upfront in [[概念_Skill]] files, docs, evals and harnesses — that's how a single human now ships "the work of 10 people."
> - [[公司_Box]] CEO [[人物_Aaron_Levie]] sides with Goldman's CEO against AI-jobs doomerism: history shows we just demand more from every service when costs drop.

---

## X / Twitter

### [[人物_Peter_Yang]] ([[公司_Roblox]] PM, AI newsletter operator) — Codex vs Claude, tokenmaxxing, and systems-first shipping

[[公司_Roblox]] PM [[人物_Peter_Yang]] gave a sharp split-verdict on the two leading coding agents: [[产品_Codex]] is "very good," especially at using a browser to test its own work, but for design and frontend tasks [[产品_Claude]] still wins. He also coined a memorable framing for the current model-pricing window — [[概念_Tokenmaxxing]] is "like eating crab legs at the buffet": the all-you-can-eat AI plans aren't going to last forever, so eat the crab legs while you can. His most actionable thread relays a quote from Ryan Carson on shipping 10 PRs a day: what used to feel like procrastination (building docs, systems, cron jobs, [[概念_Skill]] files instead of the MVP) is now the prerequisite to ship effectively with agents. "We used to say just do the bare minimum to get the MVP out. Don't spend time on systems. It's literally reversed now… suddenly you're doing the work of 10 people."
- https://x.com/petergyang/status/2059099566377693305
- https://x.com/petergyang/status/2059070818798465330
- https://x.com/petergyang/status/2059029752858775581

[[公司_Roblox]] PM [[人物_Peter_Yang]] 给两大 coding agent 下了一个清晰的分裂判决:[[产品_Codex]] "非常好",尤其擅长用浏览器自己测自己写的东西;但只要涉及设计和前端,[[产品_Claude]] 仍然胜出。他还给当前的模型定价窗口起了一个非常形象的说法——[[概念_Tokenmaxxing]] 就像 "在自助餐里啃蟹腿":这种 all-you-can-eat 的 AI 套餐不会一直存在,趁还能吃就赶紧多吃。他最具操作性的一条转引自 Ryan Carson 关于每天 ship 10 个 PR 的经验:以前被当作 "拖延" 的事情(花时间写文档、搭系统、配 cron、写 [[概念_Skill]] 文件,而不是先把 MVP 干出来),现在反而成了用 agent 出货的前提。"我们以前说,先把 MVP 用最低成本干出来,别浪费时间搭系统。现在彻底反过来了……突然之间,你一个人能干 10 个人的活。"
- https://x.com/petergyang/status/2059099566377693305
- https://x.com/petergyang/status/2059070818798465330
- https://x.com/petergyang/status/2059029752858775581

### [[人物_Amanda_Askell]] ([[公司_Anthropic]] philosopher & ethicist) — A short impersonation warning

[[公司_Anthropic]] philosopher and AI ethicist [[人物_Amanda_Askell]] posted a brief but pointed note: she hasn't written a personal blog post in over five years, so anything online claiming to be a blog post by her is fake. She added that she'll update if that ever changes — "maybe it should" — a small hint that she's at least entertaining the idea of writing publicly again.
- https://x.com/AmandaAskell/status/2058994218484338726

[[公司_Anthropic]] 哲学家、AI 伦理研究员 [[人物_Amanda_Askell]] 发了一条简短但很重要的提醒:她已经超过 5 年没有写过个人博客了,所以网上任何号称是她写的博客文章都是假的。她补了一句,如果哪天真的开始写,会更新——"也许我应该写",算是隐晦地暗示自己在考虑重新公开写作。
- https://x.com/AmandaAskell/status/2058994218484338726

### [[人物_Aaron_Levie]] ([[公司_Box]] CEO) — Why the AI-kills-jobs thesis keeps failing

[[公司_Box]] CEO [[人物_Aaron_Levie]] piggybacked on [[公司_Goldman_Sachs]]' CEO pushing back on AI-jobs pessimism. His argument: if you'd looked at how much faster work got over the last few decades (pre-AI), you'd have predicted no jobs left — and yet here we are. What actually happens is that we never just deliver "the same value cheaper"; whenever one player automates a task, they raise the bar and everyone else has to do more.

> [!quote] [[人物_Aaron_Levie]]
> "We get more financial analysis from analysts. We get much more comprehensive legal advice… better software in niches we never thought we could automate. Our healthcare providers offer more tests and deeper medical advice. This just goes on and on."

The implication for AI: when you stop treating the world as static, the picture of how jobs evolve under AI looks very different from the doomer version.
- https://x.com/levie/status/2059025559896883489

[[公司_Box]] CEO [[人物_Aaron_Levie]] 借 [[公司_Goldman_Sachs]] CEO 反驳 "AI 灭工作" 论调的机会表达了自己的看法。他的论证是:如果你回头看过去几十年(还没 AI 的时候)工作效率提升了多少,本来早就应该 "没工作了" 才对,但显然没有发生。真正发生的事情是:我们从来不会满足于 "用更便宜的方式提供同样的价值";只要市场里有一家公司用自动化把标准抬高了,所有人都必须跟上做得更多。

> [!quote] [[人物_Aaron_Levie]]
> "分析师给我们更多的财务分析。我们拿到更全面的法律意见……以前以为做不出的细分市场,现在出现了更好的软件。医疗服务方提供更多检查、更深入的医疗建议。这种循环不会停。"

对 AI 的启示:一旦你不再把世界当成静态的,AI 对就业的影响就会和那些悲观叙事描绘的完全不同。
- https://x.com/levie/status/2059025559896883489

### [[人物_Garry_Tan]] ([[公司_YCombinator]] President & CEO) — Use frontier models as judges on your skill files

[[公司_YCombinator]] President & CEO [[人物_Garry_Tan]] shared the most concrete agent-quality tip of the week. Rather than eyeballing whether a [[概念_Skill]] file is working, literally instruct the agent: "given what we discussed about what we are doing and why, use three different frontier models to look at the inputs and outputs of your skill file calling the code, and rate it on effectiveness. Why isn't it a 10? How could it be made to be so?" Run it a few times and the quality climbs astonishingly fast. Because the work is captured in a skill file plus code plus [[概念_Eval]] (LLM-as-judge) plus unit tests, the gains stick — it "stays better forever."
- https://x.com/garrytan/status/2059148823403082154

[[公司_YCombinator]] 总裁兼 CEO [[人物_Garry_Tan]] 分享了本周最具体的一条 agent 调优技巧。与其靠肉眼判断 [[概念_Skill]] 文件好不好用,不如直接告诉 agent:"基于我们讨论过的目标和当前情况,用三个不同的前沿模型分别去看你这个 skill 文件调用代码的输入和输出,给一个有效性评分。为什么不是 10 分?怎么才能到 10 分?" 反复跑几轮,质量提升会快得惊人。而且因为整个流程被沉淀在 skill 文件 + 代码 + [[概念_Eval]](LLM 当评委)+ 单元测试里,改进是可以累积的——"会一直变好"。
- https://x.com/garrytan/status/2059148823403082154

### [[人物_Nikunj_Kothari]] ([[公司_FPV_Ventures]] partner) — Why this VC keeps building

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] pushed back on the steady stream of "aren't you a VC, why are you building?" DMs. His answer: the space is moving so fast that building is the only way to stay at the frontier — priors need to be rethought every few months, and the most interesting capabilities are still undocumented edges of the models. He frames the choice in stark terms: "Automate or get automated is the bitter lesson we all need to learn." A notable signal for any investor or operator who treats building as beneath them — at this pace it's the cheapest source of taste.
- https://x.com/nikunj/status/2058927145519562867

[[公司_FPV_Ventures]] 合伙人 [[人物_Nikunj_Kothari]] 回应了那种 "你不是 VC 吗,怎么还在自己写代码" 的私信。他的答案是:这个领域变得太快,亲自动手是唯一能跟上前沿的方式——每隔几个月就要重写一遍自己的判断,而最有意思的能力其实还藏在模型里没人写文档的边角处。他把选择讲得很直接:"Automate or get automated,这是我们都得学的苦涩一课。" 对任何把 "亲自 build" 当作掉价的投资人或高管来说,这都是个值得注意的信号——按这个节奏,这其实是最便宜的获取品味的方式。
- https://x.com/nikunj/status/2058927145519562867

### [[人物_Peter_Steinberger]] ([[产品_OpenClaw]] creator) — Killing fat deps & writing lean skills

[[产品_OpenClaw]] creator [[人物_Peter_Steinberger]] had three engineering-flavored notes worth pulling out. First, the [[产品_OpenClaw]] dependency purge continues — Sharp and Jimp are gone, replaced by photon, a small WebAssembly module wrapping compiled Rust for image processing: 2MB vs 140MB. Second, an unusually pragmatic [[概念_Skill]]-writing rule: ask your agent to keep skill descriptions token-efficient with relaxed grammar, because every skill that "writes books in the skill description" gets loaded into every context. He's published a meta-skill that finds the worst offenders. Third, a one-liner on the difference between real "security" and "clankers" — code that just makes noise without protecting anything.
- https://x.com/steipete/status/2058922222790525272
- https://x.com/steipete/status/2058917897590673525
- https://x.com/steipete/status/2058884046940225918

[[产品_OpenClaw]] 作者 [[人物_Peter_Steinberger]] 这次发了三条偏工程的内容,都值得拎出来看。第一,[[产品_OpenClaw]] 的依赖瘦身还在继续——Sharp 和 Jimp 被砍掉了,替换成 photon:一个用 WebAssembly 封装编译后的 Rust 来处理图片的小模块,体积从 140MB 降到 2MB。第二,一条非常实用的 [[概念_Skill]] 写作原则:让你的 agent 在 skill description 里追求 token 效率、语法可以放松,因为那些把 skill description 写成长篇大论的 skill,内容会被加载到每一个 context 里。他甚至写了一个 meta-skill 来找出最严重的那几个。第三,他用一句话讽刺了 "真正的安全" 和 "clankers"(只制造噪音、不真正保护东西的代码)之间的区别。
- https://x.com/steipete/status/2058922222790525272
- https://x.com/steipete/status/2058917897590673525
- https://x.com/steipete/status/2058884046940225918

### [[人物_Dan_Shipper]] ([[公司_Every]] CEO) — The Pope, accidentally, on AI

[[公司_Every]] CEO [[人物_Dan_Shipper]] surfaced an unexpected piece of zeitgeist: the Pope, talking about humanity's pivotal choice — "either to construct a new Tower of Babel or to build the city in which God and humanity dwell together" — sounds, in Shipper's framing, exactly like an [[公司_Every]] essay from 2024. The half-joke points to something real: the AI conversation has reached the level where religious institutions are choosing language that mirrors what the builder-essayists were writing two years earlier.
- https://x.com/danshipper/status/2058962119287038145

[[公司_Every]] CEO [[人物_Dan_Shipper]] 抓到了一段意料之外的时代切片:教皇在谈到人类正面临的关键抉择时说——"要么造一座新的巴别塔,要么建一座神与人共同居住的城。" 在 Shipper 看来,这段话听起来就像 [[公司_Every]] 在 2024 年写的某篇文章。这个半玩笑式的对照其实指向一个真实信号:AI 这场讨论已经发酵到这种程度——连宗教机构选用的语言,都开始和两年前那些 builder-essayist 写的东西高度相似。
- https://x.com/danshipper/status/2058962119287038145

---

## Podcasts

### [[人物_Ivan_Burazin]] ([[公司_Daytona]] CEO) on The MAD Podcast — Why AWS and Azure Cannot Run Autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders


---
## Update 08-16

# AI Builders Digest — 2026-05-27

> [!tldr] Today's Beat
> Five builders shipped substantive posts; one MAD Podcast episode with [[公司_Daytona]] CEO [[人物_Ivan_Burazin]] on why hyperscalers can't run autonomous AI. Two threads worth lingering on: [[人物_Garry_Tan]]'s recipe for self-improving skill files, and [[人物_Peter_Yang]]'s reversal of the "skip systems, just ship the MVP" rule.

## X / Twitter

### [[人物_Aaron_Levie]] (CEO of [[公司_Box]]) on AI and jobs

[[公司_Box]] CEO [[人物_Aaron_Levie]] pushes back on the doomer take on AI and jobs, siding with the CEO of [[公司_Goldman_Sachs]]. His core argument: every prior wave of productivity gains made us produce *more*, not employ fewer people. "What happens is we constantly just demand more from everything. Instead of automating a task and delivering the same value proposition, but cheaper, we just expect more from the overall product or service." Once one competitor uses AI to deliver deeper financial analysis, more comprehensive legal advice, or more tailored offerings, the market floor rises for everyone — and laggards can't compete. His frame: drop the static-world assumption and AI starts to look like every previous "more-with-the-same" cycle.
https://x.com/levie/status/2059025559896883489

[[公司_Box]] CEO [[人物_Aaron_Levie]] 不认同当下流行的"AI 会让人失业"的悲观叙事,反而和 [[公司_Goldman_Sachs]] CEO 站在同一边。他的核心论点:历史上每一轮生产力跃升,我们都没把人省下来,而是同步抬高了产品和服务的标准。"市场会持续对一切提出更高要求 —— 我们不是用 AI 把原来的活做便宜,而是同样的成本让产品/服务比以前更厚。"只要有一家用 AI 给客户做出更深的财务分析、更细致的法律建议、更贴身的金融方案,所有同行就被迫跟上,跟不上的就出局。换句话说,丢掉"世界是静态的"这一前提,AI 看起来就只是又一轮"用同样的人,做更多的事"的循环。
https://x.com/levie/status/2059025559896883489

---

### [[人物_Peter_Yang]] (Product at [[公司_Roblox]]) on coding agents, [[概念_Tokenmaxxing]] and MVPs

[[公司_Roblox]] PM [[人物_Peter_Yang]] dropped three quick hits worth saving. First, a head-to-head verdict on coding agents: "[[产品_Codex]] is very good. I'm especially impressed by how it uses the browse to test its own work. But any design related / frontend tasks, [[产品_Claude]] still wins." Second, a metaphor for the unlimited-AI moment: "You have to think of [[概念_Tokenmaxxing]] as eating crab legs at the buffet. The buffet (all you can eat AI plans) is not going to last forever so you better eat all the crab legs while you still can." Third, the biggest lesson he took from [[人物_Ryan_Carson]] on shipping 10 PRs a day: the old "skip systems, just ship the MVP" advice has inverted — "You have to spend a lot of time setting up your documentation. Build all that into a cron job with a skill file, and suddenly you're doing the work of 10 people."
https://x.com/petergyang/status/2059099566377693305
https://x.com/petergyang/status/2059070818798465330
https://x.com/petergyang/status/2059029752858775581

[[公司_Roblox]] 产品经理 [[人物_Peter_Yang]] 今天发了三条都值得记一下。一是模型对比:"[[产品_Codex]] 非常强,尤其惊讶于它会主动用浏览器去验证自己的产物。但只要是设计、前端相关的活,[[产品_Claude]] 还是更胜一筹。"二是个比喻:"现在的 [[概念_Tokenmaxxing]] 要当成在自助餐里啃帝王蟹腿 —— 这种 all-you-can-eat 的 AI 套餐不会永远存在,趁还能吃赶紧吃。"三是他从 [[人物_Ryan_Carson]] 一天发 10 个 PR 的访谈里拎出的最大教训:以前我们都说"别折腾系统、把 MVP 先扔出去就好",现在彻底反过来了 ——"你必须前置花大量时间把文档建好,把流程都做成 cron 配 [[概念_Skill_File]],一个人突然就能干出十个人的活。"前置投入在 agent 时代不是拖延,而是必要条件。
https://x.com/petergyang/status/2059099566377693305
https://x.com/petergyang/status/2059070818798465330
https://x.com/petergyang/status/2059029752858775581

---

### [[人物_Garry_Tan]] (President & CEO of [[公司_Y_Combinator]]) on running [[概念_Evals]] inside [[概念_Skill_File]]s

[[公司_Y_Combinator]]'s [[人物_Garry_Tan]] shared a concrete recipe for getting agents to self-improve. "By evals I mean literally tell the agent: given what we discussed about what we are doing and why and what happened, use three different frontier models to look at inputs and outputs of your skill file calling the code, and rate it on effectiveness. Why isn't it a 10? How could it be made to be so? Run this a few times and you will be surprised how fast it gets astonishingly better." His punchline is why this matters: because the result lives in a [[概念_Skill_File]] plus code with LLM-as-judge [[概念_Evals]] and unit tests, the improvement is durable — "it stays better forever."
https://x.com/garrytan/status/2059148823403082154

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 给了一套很具体的"让 agent 自我迭代"做法:"所谓 [[概念_Evals]],就是直接告诉 agent —— 把我们讨论过的目标、过程和结果摆给它,让它调三个不同的 frontier model 去看 [[概念_Skill_File]] 调用代码时的输入输出,给整体效果打分。问它为什么不是 10 分?要怎么改才能拿 10 分?跑几轮你就会震惊它能进步多快。"他的核心立意是:因为最终成果落在 skill file + 代码 + LLM-as-judge eval + 单元测试这一整套里,这次"变更好"是可以沉淀的 ——"它会永远停在更好的位置上。"
https://x.com/garrytan/status/2059148823403082154

---

### [[人物_Nikunj_Kothari]] ([[公司_FPV_Ventures]] partner) on why VCs should build

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] is tired of being asked why a VC is shipping code. His take: the field moves so fast that the only way to stay at the frontier is to build, because priors need to be re-formed every few months. He frames it as a curiosity test too — "We have alien super intelligence in our hands and you want to spend hours doing it the same way just because it's comfortable?" His closing line, "Automate or get automated is the bitter lesson we all need to learn," is aimed less at fellow VCs than at anyone defaulting to the old workflow because it's familiar.
https://x.com/nikunj/status/2058927145519562867

[[公司_FPV_Ventures]] 合伙人 [[人物_Nikunj_Kothari]] 对"你是 VC 为啥还在写代码"这种私信已经有点烦了。他的回应:这领域跑得太快了,留在 frontier 的唯一方式就是亲自上手 build,因为基本盘每隔几个月就得重做一次。他还把这事当成一个好奇心测试 ——"我们手里捏着 alien super intelligence,你居然甘心继续用老办法干活,只因为那样舒服?"最后那句"Automate or get automated, this is the bitter lesson"其实不只是说给同行 VC 听,而是说给任何还在惯性里走的人。
https://x.com/nikunj/status/2058927145519562867

---

### [[人物_Peter_Steinberger]] ([[产品_OpenClaw]] / [[公司_OpenAI]]) on dep bloat and writing leaner [[概念_Skill_File]]s

[[产品_OpenClaw]]'s [[人物_Peter_Steinberger]] posted two practitioner-grade notes. First, a concrete dependency purge: "[[产品_OpenClaw]]'s dependency purge continues. Killed [[产品_Sharp]] and [[产品_Jimp]]. Replaced it with [[产品_photon]], a small WebAssembly that runs compiled Rust for image processing. 2MB vs 140MB." Second, a craft note for anyone authoring [[概念_Skill_File]]s: "When you write skills, ask your agent to be token efficient, relax grammar. I see too many skills that write books in the skill description, and all that crap is loaded into every context." He's also shipped a skill that finds the worst offenders.
https://x.com/steipete/status/2058922222790525272
https://x.com/steipete/status/2058917897590673525

[[产品_OpenClaw]] 背后的 [[人物_Peter_Steinberger]] 今天有两条偏工程实战的内容。一条是依赖瘦身实录:"[[产品_OpenClaw]] 的依赖清理还在继续。干掉了 [[产品_Sharp]] 和 [[产品_Jimp]],换成 [[产品_photon]] —— 一个调用 Rust 编译产物的小型 WebAssembly,做图像处理。2MB 对 140MB。"另一条是给所有写 skill 的人:"写 [[概念_Skill_File]] 的时候,记得让你的 agent 走 token-efficient 风格,语法可以宽松点。我看到太多 skill 在 description 里写了一整本书,这些垃圾会被塞进每一次上下文。"他还顺手做了个 skill 专门揪出最严重的那些。
https://x.com/steipete/status/2058922222790525272
https://x.com/steipete/status/2058917897590673525

---

## Podcasts

### [[人物_Matt_Turck]] × [[人物_Ivan_Burazin]]: Why [[公司_AWS]] and [[公司_Microsoft_Azure]] Cannot Run Autonomous AI ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders


---
## Update 08-23

# AI Builders Digest — 2026-05-27

> [!tldr] 今日要点 / Today
> 9 位 builder 在 X 上的更新 + 一集 MAD Podcast(Daytona CEO Ivan Burazin 谈 sandbox 与 agent infra)。
> Box CEO 反驳 AI 失业论;Peter Yang 总结 Ryan Carson "先建系统、再写 MVP" 的反直觉教训;Garry Tan 详解 LLM-as-judge + skill file 评测闭环;Ivan Burazin 把 sandbox 解释为 "agent 的笔记本电脑",并预测 CPU 也将像 GPU 一样短缺。

## X / Twitter

### [[人物_Aaron_Levie]] — [[公司_Box]] CEO on AI、就业与"无限期待"

[[公司_Box]] CEO [[人物_Aaron_Levie]] takes the same side as Goldman Sachs's CEO on AI and jobs: the pessimists are wrong because productivity gains historically do not destroy jobs, they raise everyone's expectations of what the product or service should deliver. Decades ago you'd have predicted the same job collapse from any prior productivity wave, yet humans simply demanded more: more financial analysis from analysts, more comprehensive legal advice, more tailored software in previously un-automatable niches, deeper medical workups. His framing: stop thinking of the economy as static and the AI/jobs story changes shape.

> [!quote] Aaron Levie
> "When you move from believing the world is static, you'll have a better view of how jobs evolve due to AI."

- https://x.com/levie/status/2059025559896883489

[[公司_Box]] CEO [[人物_Aaron_Levie]] 这一次和 Goldman Sachs CEO 站在同一边,反驳关于 AI 抢工作的悲观论调:历史上每一波生产力跃迁理论上都该让大量岗位消失,但实际上市场会不断"加码"对产品和服务的期待。分析师交付更深的财务分析、律师给出更全面的法律意见、healthcare 多做几轮检查、过去无法自动化的细分软件领域也被自动化重做。他的核心观点是:只要你不再把世界当成静态的,AI 对就业的影响就完全是另一幅图景。

- https://x.com/levie/status/2059025559896883489

### [[人物_Peter_Yang]] — [[公司_Roblox]] PM:先建系统才是新的 MVP

[[公司_Roblox]] PM and AI-tutorial newsletter author [[人物_Peter_Yang]] flips the classic startup playbook: what used to feel like procrastination, building documentation, cron jobs, and [[概念_Skill_File]] scaffolding before shipping, is now the prerequisite to ship effectively with [[概念_Agent]]. He credits the lesson to [[人物_Ryan_Carson]], who claims he ships 10 PRs a day by doing exactly that. Yang also has two side takes: [[产品_Codex]] impresses him by browsing to test its own work, but for frontend and design tasks [[产品_Claude]] still wins; and you should think of "tokenmaxxing" like eating crab legs at a buffet, the all-you-can-eat AI plans will not last, so eat now.

- https://x.com/petergyang/status/2059099566377693305
- https://x.com/petergyang/status/2059070818798465330
- https://x.com/petergyang/status/2059029752858775581

[[公司_Roblox]] PM、AI 教程作者 [[人物_Peter_Yang]] 把 startup 老剧本翻了个面:过去被视为拖延的"先写文档、配 cron、搭 [[概念_Skill_File]] 骨架"现在反而是用 [[概念_Agent]] 高效出活的前置条件。他把这套打法归功于 [[人物_Ryan_Carson]],对方据说靠这种方式一天能 ship 10 个 PR。Yang 还顺手丢了两个观察:[[产品_Codex]] 用 browser 自我验证这点让他印象深刻,但前端和设计相关任务他仍然首选 [[产品_Claude]];以及他把"tokenmaxxing"比作自助餐里的蟹腿,all-you-can-eat AI 套餐不会一直存在,现在不吃以后就没得吃。

- https://x.com/petergyang/status/2059099566377693305
- https://x.com/petergyang/status/2059070818798465330
- https://x.com/petergyang/status/2059029752858775581

### [[人物_Garry_Tan]] — [[公司_Y_Combinator]] CEO 详解 LLM-as-judge 评测闭环

[[公司_Y_Combinator]] President and CEO [[人物_Garry_Tan]] unpacks how he actually runs "evals" on agentic skills: literally tell the agent to call three different frontier models, feed them the inputs and outputs of the [[概念_Skill_File]] that wraps the code, and rate the effectiveness. Ask explicitly why it is not a 10, and how to get there. Run that loop a few times and the skill improves astonishingly fast, and because the [[概念_LLM_as_Judge]] checks plus unit tests live inside the skill file, the improvement is durable instead of melting away with the next refactor.

- https://x.com/garrytan/status/2059148823403082154
- https://x.com/garrytan/status/2059151927011909800
- https://x.com/garrytan/status/2059155926939299968

[[公司_Y_Combinator]] CEO [[人物_Garry_Tan]] 把他对 agent skill 做"evals"的具体做法摊开来讲:直接告诉 agent 用三个不同的 frontier 模型分别看一遍 [[概念_Skill_File]] 调用代码时的 input 和 output,给个有效性评分,并明确追问"为什么不是 10 分?怎样才能做到 10 分?"。这个循环跑几次,skill 提升的速度会快到令人意外;而且因为 [[概念_LLM_as_Judge]] 评测和 unit test 都写进了 skill file,这种改进会沉淀下来,不会在下次重构时蒸发。

- https://x.com/garrytan/status/2059148823403082154
- https://x.com/garrytan/status/2059151927011909800
- https://x.com/garrytan/status/2059155926939299968

### [[人物_Peter_Steinberger]] — [[产品_OpenClaw]] 的依赖瘦身与 skill 减肥

[[产品_OpenClaw]] founder [[人物_Peter_Steinberger]] shares two builder-grade lessons. First, [[产品_OpenClaw]]'s dependency purge continues: he ripped out Sharp and Jimp and replaced them with photon, a small WebAssembly that runs compiled Rust for image processing, 2MB instead of 140MB. Second, when you author [[概念_Skill_File]], ask the agent to write them token-efficient and to relax grammar; too many skills today ship book-length descriptions that get loaded into every context window. He even shipped a meta-skill that scans for the worst offenders.

- https://x.com/steipete/status/2058922222790525272
- https://x.com/steipete/status/2058917897590673525

[[产品_OpenClaw]] 作者 [[人物_Peter_Steinberger]] 分享了两条实操级心得。第一,[[产品_OpenClaw]] 的依赖瘦身仍在继续:他把 Sharp 和 Jimp 一起干掉,换成 photon,一个跑编译后 Rust 的小型 WebAssembly 图像处理库,体积从 140MB 直接砍到 2MB。第二,写 [[概念_Skill_File]] 时务必让 agent 写得 token 高效、语法可以放松点;太多 skill 把描述写成长篇大论,这些内容会被塞进每一次上下文里。他还专门做了一个 meta-skill,用来扫描最严重的"超长 skill"问题户。

- https://x.com/steipete/status/2058922222790525272
- https://x.com/steipete/status/2058917897590673525

### [[人物_Nikunj_Kothari]] — [[公司_FPV_Ventures]] 合伙人:VC 必须亲自 build

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] pushes back on people who DM him asking why a VC is still building products. His argument: the field is moving so fast that the only way to stay at the frontier is to build, because priors need to be rethought every few months. He also finds it absurd that anyone with "alien super intelligence in our hands" would refuse to redo how they work just for comfort. His bitter-lesson framing: automate or get automated.

- https://x.com/nikunj/status/2058927145519562867

[[公司_FPV_Ventures]] 合伙人 [[人物_Nikunj_Kothari]] 反击那些 DM 问他"你不是 VC 吗,为啥还在 build"的人。他的逻辑很直接:整个领域变化太快,想留在 frontier 唯一的办法就是自己动手做,因为先验认知每几个月就要推倒重来。他还觉得很荒谬:手里握着 "alien super intelligence",居然有人因为舒服就不愿意重新设计自己的工作方式。他的"bitter lesson"版本是:automate or get automated。

- https://x.com/nikunj/status/2058927145519562867

### [[人物_Amanda_Askell]] — [[公司_Anthropic]] 哲学家提醒:那些"我写的博客"不是我

[[公司_Anthropic]] philosopher and AI ethicist [[人物_Amanda_Askell]] posts a short but important identity disclaimer: she has not written a personal blog post in over five years, so any blog posts you see attributed to her are not actually hers. She'll update if that ever changes, and mused that maybe it should.

- https://x.com/AmandaAskell/status/2058994218484338726

[[公司_Anthropic]] 哲学家、AI 伦理研究者 [[人物_Amanda_Askell]] 发了一条短但值得记一下的"身份声明":她已经超过 5 年没写过个人 blog,所以现在网上挂她名字的 blog 文章都不是她写的。如果以后真的开始写,她会更新这条声明;她也半开玩笑地说,或许真该写一写。

- https://x.com/AmandaAskell/status/2058994218484338726

### [[人物_Dan_Shipper]] — [[公司_Every]] CEO 的两条引用

[[公司_Every]] CEO [[人物_Dan_Shipper]] flags an internal counterpoint piece to his own "After Automation" framing, written by another voice at [[公司_Every]]. Separately, he riffs on a recent Pope statement about humanity facing a pivotal choice "either to construct a new Tower of Babel or to build the city in which God and humanity dwell together," joking that the Pope has been reading [[公司_Every]] since 2024.

- https://x.com/danshipper/status/2059014616059879501
- https://x.com/danshipper/status/2058962119287038145

[[公司_Every]] CEO [[人物_Dan_Shipper]] 推了一篇 [[公司_Every]] 内部对他自己提出的 "After Automation" 框架的反向观点文章,作者是 [[公司_Every]] 团队里另一个声音。另外他还玩了个梗:最近教皇发表声明说人类正面临一个关键选择"要么再建一座 Tower of Babel,要么建造一座神与人共居的城",Dan 调侃说教皇估计从 2024 年就开始读 [[公司_Every]] 了。

- https://x.com/danshipper/status/2059014616059879501
- https://x.com/danshipper/status/2058962119287038145

## Podcasts

### Why AWS and Azure Cannot Run Autonomous AI — [[人物_Ivan_Burazin]] ([[公司_Daytona]]) on The MAD Podcast ([原视频](https://www.youtube.com/watch?v=kMXJrzAa5fM))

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

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

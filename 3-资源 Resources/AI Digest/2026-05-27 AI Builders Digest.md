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
placeholder_links: true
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


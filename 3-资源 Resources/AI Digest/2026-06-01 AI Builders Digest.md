---
date: 2026-06-01
type: ai-digest
sources:
  - podcast
  - x
  - blog
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-31T23:12:25.548Z
---
# AI Builders Digest — 2026 年 6 月 1 日

> [!tldr] 今日要点 / The day in one breath
> 模型版本号正在变成「能力 + token 效率」的双重承诺([[人物_Thibault_Sottiaux]]),企业把 AI 省下的钱重新投回业务([[人物_Aaron_Levie]]),而 [[公司_Anthropic]] 给 [[产品_Claude_Managed_Agents]] 加上了会「做梦」自我改进的记忆系统。播客里 [[人物_Oriol_Vinyals]] 抛出最尖锐的一句:真正的 AGI 缺的不是智力,而是「从经验中学习」的能力。
>
> Version numbers are becoming a dual promise of capability plus token efficiency ([[人物_Thibault_Sottiaux]]), enterprises are reinvesting AI savings back into the business ([[人物_Aaron_Levie]]), and [[公司_Anthropic]] gave [[产品_Claude_Managed_Agents]] a memory system that "dreams" to self-improve. On the podcast, [[人物_Oriol_Vinyals]] lands the sharpest line: what real AGI lacks is not intelligence but the ability to learn from experience.

## 𝕏 / Twitter

### [[人物_Thibault_Sottiaux]]:GPT-5.5 版本策略与五百万用户 #ai/products

[[公司_OpenAI]]'s [[人物_Thibault_Sottiaux]], who works on [[产品_Codex]] and ChatGPT, laid out a refreshingly simple versioning philosophy: as the line moves from [[模型_GPT_5]].0 to 5.1 and on to [[模型_GPT_5.5]], every increment should deliver both capability gains and token efficiency (which he frames as speed), and he calls 5.5 their best model yet and a strategy they want to keep. Separately he celebrated crossing five million users by resetting usage limits and nudging people toward "/fast", and openly crowdsourced what has stayed "plain annoying" in [[产品_Codex]].
🔗 [GPT-5.5](https://x.com/thsottiaux/status/2060627747760984429) · [5M users / fast](https://x.com/thsottiaux/status/2060964284117782996) · [Codex annoyances](https://x.com/thsottiaux/status/2060960564676034726)

[[公司_OpenAI]] 的 [[人物_Thibault_Sottiaux]](负责 [[产品_Codex]] 和 ChatGPT)给出了一套难得直白的版本策略:从 [[模型_GPT_5]].0 到 5.1 再到 [[模型_GPT_5.5]],每次版本号递增都应同时带来能力提升和 token 效率提升(他把后者理解为速度提升),并称 5.5 是目前最好的模型,这套打法会继续延续。他还宣布用户数突破五百万,准备重置使用额度庆祝并让大家去试 "/fast",同时公开征集 [[产品_Codex]] 里「一直没修、很烦人」的问题。
🔗 [GPT-5.5](https://x.com/thsottiaux/status/2060627747760984429) · [五百万用户 / fast](https://x.com/thsottiaux/status/2060964284117782996) · [Codex 烦人点](https://x.com/thsottiaux/status/2060960564676034726)

### [[人物_Peter_Yang]]:边玩边学,与两家实验室的内容气质 #ai/products

[[人物_Peter_Yang]], who works on product at [[公司_Roblox]] and writes AI tutorials for a 140K-reader audience, riffed on gamified learning: imagine the ultimate education app where you are playing something like Final Fantasy and learning math and CS at the same time. He shared an hour spent teaching his daughter CS 101 on [[产品_Brilliant]], and tossed off a quip contrasting the two labs' content vibes ([[公司_OpenAI]] [[产品_Codex]] "dank memes" versus [[公司_Anthropic]] essays).
🔗 [Education app](https://x.com/petergyang/status/2060930599565811774) · [Labs' vibes](https://x.com/petergyang/status/2060930334620053998) · [CS 101 with daughter](https://x.com/petergyang/status/2060928818383355907)

在 [[公司_Roblox]] 做产品、同时为 14 万读者写 AI 教程的 [[人物_Peter_Yang]] 聊起了游戏化学习:理想中的终极教育 app,应该是你在玩类似 Final Fantasy 的游戏,同时把数学和计算机科学也学了。他分享了用 [[产品_Brilliant]] 陪女儿上一小时 CS 101 的经历,还顺手调侃了两家实验室的内容气质([[公司_OpenAI]] [[产品_Codex]] 走「沙雕梗图」路线,[[公司_Anthropic]] 则爱写长文)。
🔗 [教育 app](https://x.com/petergyang/status/2060930599565811774) · [两家气质](https://x.com/petergyang/status/2060930334620053998) · [陪娃学 CS](https://x.com/petergyang/status/2060928818383355907)

### [[人物_Guillermo_Rauch]]:做最好的产品,以及 AI Gateway 花费上限 #ai/products

[[公司_Vercel]] CEO [[人物_Guillermo_Rauch]] cut through the AI-or-not debate with a one-liner: "Ship the best product. Use lots of AI, some AI, maybe no AI. Just be the best." On the product side, he announced per-API-key spend caps on [[产品_AI_Gateway]], a concrete control for teams worried about runaway model costs.
🔗 [Be the best](https://x.com/rauchg/status/2060803480823193840) · [Spend caps](https://x.com/rauchg/status/2060787704166776927)

[[公司_Vercel]] CEO [[人物_Guillermo_Rauch]] 用一句话化解了「要不要用 AI」的争论:做出最好的产品,用很多 AI、用一点 AI、甚至不用 AI 都行,关键是做到最好。产品上,他宣布 [[产品_AI_Gateway]] 支持按 API Key 设置花费上限,给担心模型成本失控的团队一个实在的抓手。
🔗 [做到最好](https://x.com/rauchg/status/2060803480823193840) · [花费上限](https://x.com/rauchg/status/2060787704166776927)

### [[人物_Aaron_Levie]]:AI 在创造岗位,而不只是省成本 #ai/products

[[公司_Box]] CEO [[人物_Aaron_Levie]] pushed back on the "AI just cuts jobs" narrative with a counterintuitive read from the field: in the majority of his conversations with large-enterprise CIOs, CTOs, and CEOs, companies are either growing because of AI (new functions like FDEs and engineering) or at minimum reinvesting efficiency savings into sales, marketing, and other underfunded areas. He cited Goldman Sachs CEO David Solomon's recent NYTimes op-ed making the same point, and argued that businesses have always been constrained by how much software, sales, and customer success they can afford. When AI lifts that ceiling, the money flows back into serving customers, and the firms that just chase savings end up doing worse.
🔗 [推文 / Tweet](https://x.com/levie/status/2060923684295221390)

[[公司_Box]] CEO [[人物_Aaron_Levie]] 用一线观察反驳了「AI 只会砍岗位」的叙事:在他与大型企业 CIO、CTO、CEO 的多数对话里,这些公司要么因为 AI 在增长(冒出 FDE、工程等新职能),要么至少把效率省下的钱重新投入销售、市场等过去投入不足的领域。他援引 Goldman Sachs CEO David Solomon 近期在 NYTimes 的评论文章佐证,并指出企业历来都受限于「能负担多少软件、多少销售、多少客户成功投入」。当 AI 抬高这个上限,钱会回流到更好地服务客户上,而只想着省钱的公司反而会过得更差。
🔗 [推文 / Tweet](https://x.com/levie/status/2060923684295221390)

### [[人物_Ryo_Lu]]:[[产品_Cursor]] 的 auto-review 让新手更易上手 #ai/agents

[[产品_Cursor]] designer [[人物_Ryo_Lu]] highlighted what he loves about auto-review: it explains the command and its risk before acting, which makes it much easier for new coders to learn and "just do things" rather than blindly running suggestions.
🔗 [推文 / Tweet](https://x.com/ryolu_/status/2060766674203353190)

[[产品_Cursor]] 设计师 [[人物_Ryo_Lu]] 谈到他喜欢 auto-review 的一点:它会在执行前解释这条命令是什么、有什么风险,这让新手程序员更容易边学边干,而不是盲目执行建议。
🔗 [推文 / Tweet](https://x.com/ryolu_/status/2060766674203353190)

### [[人物_Zara_Zhang]]:[[模型_Claude_Opus_4.8]] 不再使用破折号 #ai/products

Builder [[人物_Zara_Zhang]] shared a small but specific observation about [[模型_Claude_Opus_4.8]]: it has stopped using em-dashes in its writing, a telling tweak to the model's default prose style.
🔗 [推文 / Tweet](https://x.com/zarazhangrui/status/2060962160872919043)

Builder [[人物_Zara_Zhang]] 分享了一个关于 [[模型_Claude_Opus_4.8]] 的小而具体的观察:它在写作里不再使用破折号(em-dash),这是模型默认文风的一处微妙调整。
🔗 [推文 / Tweet](https://x.com/zarazhangrui/status/2060962160872919043)

### [[人物_Peter_Steinberger]]:让 agent 跑得更久是一种技能 #ai/agents

[[人物_Peter_Steinberger]] ([[产品_OpenClaw]], [[公司_OpenAI]]) reported a step-change in how long his agents can run unattended: with [[模型_GPT_5.5]] plus tools like /goal, autoreview, and crabbox, his prompts moved from 30 to 60 minute tasks to often 4 to 10 hour tasks, with much higher confidence the result is ready. His blunt takeaway: "Yielding agents is a skill." He also shared a practical [[产品_Codex]] trick: telling it there is a bug (even when it first says all good) makes it loop and loop until it actually finds issues.
🔗 [Yielding agents](https://x.com/steipete/status/2060678430031597696) · [Codex bug trick](https://x.com/steipete/status/2060672154727825718) · [autoreview / crabbox](https://x.com/steipete/status/2060691552486175041)

[[人物_Peter_Steinberger]]([[产品_OpenClaw]]、[[公司_OpenAI]])分享了一个量级上的变化:有了 [[模型_GPT_5.5]] 加上 /goal、autoreview、crabbox 这些工具,他的任务从原来的 30 到 60 分钟,变成了常常 4 到 10 小时,而且对「结果已就绪」的信心高了很多。他的总结很直接:让 agent「沉住气跑下去」本身就是一种技能。他还分享了一个实用的 [[产品_Codex]] 技巧:哪怕它一开始说「没问题」,你只要告诉它「这里有个 bug」,它就会反复检查,直到真的揪出问题。
🔗 [Yielding agents](https://x.com/steipete/status/2060678430031597696) · [Codex 技巧](https://x.com/steipete/status/2060672154727825718) · [autoreview / crabbox](https://x.com/steipete/status/2060691552486175041)

### [[人物_Dan_Shipper]]:380 亿 token 与 56 小时的最长任务 #ai/agents

[[公司_Every]] CEO [[人物_Dan_Shipper]] shared his [[产品_Codex]] usage stats as a snapshot of heavy agentic coding: 38 billion tokens, a 56-hour longest single task, and a 41-day current streak.
🔗 [推文 / Tweet](https://x.com/danshipper/status/2060771279280513362)

[[公司_Every]] CEO [[人物_Dan_Shipper]] 晒出自己的 [[产品_Codex]] 使用数据,作为重度 agentic 编程的一个切面:380 亿 token、单个最长任务 56 小时、当前连续使用 41 天。
🔗 [推文 / Tweet](https://x.com/danshipper/status/2060771279280513362)

> [!info] 本期略过 / Skipped this issue
> 以下 builder 近期发文偏个人或本地政治,无 AI builder 实质内容,故未收录:[[人物_Garry_Tan]](旧金山选举与城市政策)、[[人物_Nikunj_Kothari]](个人随感)、[[人物_Aditya_Agarwal]](关于养育子女)。
> Skipped (no substantive AI-builder content, posts were personal or local-politics): [[人物_Garry_Tan]], [[人物_Nikunj_Kothari]], [[人物_Aditya_Agarwal]].

## 官方博客 Official Blogs

### Claude Blog:[[产品_Claude_Managed_Agents]] 新增 dreaming、outcomes 与多 agent 编排 #ai/agents

[[公司_Anthropic]] (Claude Blog) shipped three upgrades to [[产品_Claude_Managed_Agents]] aimed at letting agents handle complex work with far less steering. The headline is **dreaming**, a research preview: a scheduled process reviews an agent's past sessions and memory stores, extracts patterns (recurring mistakes, workflows agents converge on, preferences shared across a team), and curates memory so agents improve between sessions. **Outcomes** lets you write a rubric of what "good" looks like; a separate grader runs in its own context window, so it is not swayed by the agent's reasoning, scores the output, and sends it back for another pass until it clears the bar. The numbers: outcomes lifted task success by up to 10 points over a standard prompting loop, with +8.4% on docx and +10.1% on pptx generation in internal benchmarks. **Multiagent orchestration** lets a lead agent split a job and delegate to specialists, each with its own model, prompt, and tools, working in parallel on a shared filesystem. Early adopters: [[公司_Harvey]] saw completion rates rise about 6x with dreaming; [[公司_Netflix]]'s platform team uses orchestration to surface issues recurring across thousands of apps; [[产品_Spiral]] by [[公司_Every]] runs a lead agent on [[模型_Claude_Haiku]] that delegates drafting to [[模型_Claude_Opus]] subagents with outcomes enforcing quality; and [[公司_Wisedocs]] cut review time by 50%.

> [!quote] When there is too much work for a single agent to do well, multiagent orchestration lets a lead agent break the job into pieces and delegate each one to a specialist with its own model, prompt, and tools.

🔗 [原文 / Article](https://claude.com/blog/new-in-claude-managed-agents)

[[公司_Anthropic]](Claude Blog)为 [[产品_Claude_Managed_Agents]] 带来了三项升级,目标是让 agent 在几乎不需要人工引导的情况下处理复杂任务。头条是 **dreaming(做梦)**,目前是 research preview:一个定时进程会回顾 agent 过去的会话和记忆库,提炼其中的模式(反复犯的错、agent 们趋同的工作流、团队共享的偏好),并整理记忆,让 agent 在不同会话之间持续自我改进。**outcomes** 则让你写一份「什么叫好」的评分标准(rubric);一个独立的 grader 在自己的 context window 里运行,因此不会被 agent 的推理带偏,它给输出打分并退回重做,直到达标为止。数据上:outcomes 相比标准 prompting 循环把任务成功率最多提升了 10 个百分点,内部 benchmark 中 docx 生成 +8.4%、pptx +10.1%。**多 agent 编排** 让一个 lead agent 拆分任务,分派给各有自己模型、prompt 和工具的专才 agent,在共享文件系统上并行工作。早期用户:[[公司_Harvey]] 用 dreaming 后完成率提升约 6 倍;[[公司_Netflix]] 平台团队用编排找出在数千个应用中反复出现的问题;[[公司_Every]] 旗下的 [[产品_Spiral]] 用跑在 [[模型_Claude_Haiku]] 上的 lead agent 把起草工作分派给 [[模型_Claude_Opus]] 子 agent,并用 outcomes 保证质量;[[公司_Wisedocs]] 则把审阅时间缩短了 50%。

> [!quote] 当一个 agent 的活儿多到一个人干不好时,多 agent 编排让 lead agent 把任务拆块,分派给各有自己模型、prompt 和工具的专才。

🔗 [原文 / Article](https://claude.com/blog/new-in-claude-managed-agents)

## 播客 Podcasts

### Unsupervised Learning Ep 87:[[人物_Oriol_Vinyals]] 谈世界模型、RL 的下一个领域与持续学习 #ai/rl

**The Takeaway:** What stands between today's strikingly capable models and the AGI researchers actually want is not raw intelligence but the ability to learn from experience, and the most promising path there looks less like retraining weights and more like letting a model write to its own file system.

[[人物_Oriol_Vinyals]], co-lead of [[产品_Gemini]] at [[公司_Google]] alongside [[人物_Noam_Shazeer]] and [[人物_Jeff_Dean]], thinks the field has quietly crossed a threshold. "In some way AGI is here," he says, just "not in the way I want to see it." The gap he keeps returning to is [[概念_Continual_Learning]]. Rather than baking new knowledge into weights (impractical when you serve one model to millions, since per-user weights are painful to host), he is most bullish on a nonparametric, file-system style of [[概念_Memory]]: agents writing their thoughts into files and directories and retrieving them later, roughly what the industry now calls "skills." He frames it as paradigm shifting, on the order of the reasoning-model shift of a year and a half ago, and notes the weights themselves have not yet caught up.

A second contrarian thread is the [[概念_Bitter_Lesson]] applied to agent scaffolding. The elaborate multi-agent, sub-agent, delegation systems people hand-code today are, he argues, just code that a capable enough model could write on the fly: "you could imagine not having just a system that is very general, but actually maybe no system, and just the model being able to write those depending on what it's being asked to do." On where [[概念_RL]] goes next, the thing that changed his mind this year is how well training on narrow, high-difficulty domains like math and coding generalizes to unrelated reasoning. The limiter is verifiability, but he takes hope from the asymmetry that judging a solution is easier than producing one, which points toward models grading themselves. His favorite test of real intelligence is delightfully old-school: hand a model the instruction manual for a game like Civilization and see whether it can both follow the rules and get better as it plays. And on [[公司_Google]] selling compute to [[公司_Anthropic]], he frames it as strategic reinvestment of a scarce asset rather than hoarding.

> [!quote] You could imagine not having just a system that is very general, but actually maybe no system, and just the model being able to write those depending on what it's being asked to do.

🔗 [原视频 / Watch](https://www.youtube.com/watch?v=NQczevdpxq0)

**核心要点:** 横在「今日已惊人强大的模型」与「研究者真正想要的 AGI」之间的,不是原始智力,而是「从经验中学习」的能力;而通往那里的最佳路径,看上去不像重训权重,更像让模型往自己的文件系统里写东西。

[[人物_Oriol_Vinyals]] 是 [[公司_Google]] [[产品_Gemini]] 的联合负责人(与 [[人物_Noam_Shazeer]]、[[人物_Jeff_Dean]] 一起),他认为这个领域已经悄悄跨过了一道门槛。「从某种意义上说,AGI 已经来了,」他说,只是「不是以我想看到的方式」。他反复回到的缺口是 [[概念_Continual_Learning]](持续学习)。比起把新知识烤进权重(当你要给数百万人服务同一个模型时这并不现实,因为按用户保存不同权重很难伺候),他更看好一种非参数、文件系统式的 [[概念_Memory]]:让 agent 把想法写进文件和目录、之后再检索,这大致就是业界现在所说的「skills」。他认为这是范式级的转变,堪比一年半前推理模型带来的转变,并指出权重本身还没跟上这种行为。

第二条反共识的线索,是把 [[概念_Bitter_Lesson]](苦涩的教训)套用到 agent 的脚手架上。他认为,人们今天手写的那些复杂的多 agent、子 agent、委派系统,本质上只是代码,而一个足够强的模型迟早能即时写出来:「你可以想象,不是有一个非常通用的系统,而是干脆没有系统,模型根据被要求做的事情自己把这些写出来。」谈到 [[概念_RL]] 的下一个领域,今年改变他看法的,是在数学、代码这类狭窄高难度领域上训练,竟能很好地泛化到不相关的推理上。瓶颈在于可验证性,但他从「判断一个解比给出一个解更容易」这一不对称性中看到希望,这指向让模型给自己打分。他最喜欢的真智能测试相当复古:把一款游戏(比如 Civilization)的说明书丢给模型,看它能否既看懂规则、又在玩的过程中越玩越好。至于 [[公司_Google]] 把算力卖给 [[公司_Anthropic]],他把这解读为对稀缺资产的战略性再投资,而非囤积。

> [!quote] 你可以想象,不是有一个非常通用的系统,而是干脆没有系统,而是模型根据它被要求做的事情,自己把这些写出来。

🔗 [原视频 / Watch](https://www.youtube.com/watch?v=NQczevdpxq0)

---

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

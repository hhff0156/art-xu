---
date: 2026-05-24
type: ai-digest
sources:
  - podcast
  - x
  - blog
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-23T23:08:22.909Z
placeholder_links: true
---
# AI Builders Digest, May 24, 2026

> [!tldr] Today's signal
> [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]]预判 security engineer 的招聘潮;[[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]]开火 Geoffrey Moore 的 chasm 框架并开源 [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]];[[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]]给出 transformer 学习边界的判断,并发布 [[产品_Kakuna]] skills;[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 同时上线 [[概念_Dreaming|dreaming]] / [[概念_Outcomes|outcomes]] / [[概念_Multiagent_Orchestration|multiagent]];[[人物_Oriol_Vinyals]] 解释 [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] 为什么坚持押注 world model。

## X / Twitter

### [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] ([[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO)

[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] argues that AI's ability to surface security issues faster will trigger a hiring boom for security engineers, not replace them. As the cost of finding vulnerabilities drops, the new bottleneck becomes triage and fixes, which still demand human judgment. He frames it as another instance of [[概念_Jevons_Paradox]]: making something cheaper to produce expands its total demand.

https://x.com/levie/status/2058006473620463985

[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] 认为,AI 让安全问题更容易被发现,反而会催生一波 security engineer 招聘潮,而不是把这群人取代掉。当找 bug 的成本下降,瓶颈就转移到 triage 和修复上,而这部分仍然需要人类判断力。他用 [[概念_Jevons_Paradox]] 来解释:某件事成本越低,总体需求反而会越大。

https://x.com/levie/status/2058006473620463985

#ai/security #ai/products

### [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] ([[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] President & CEO)

[[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] takes a contrarian read on Geoffrey Moore's "crossing the chasm." He argues the framework assumes buyers are comparing you to an existing solution they're comfortable with, and breaks down when the bar is zero, i.e. when the alternative is literally "we die." In that case even pragmatist buyers will tolerate gaps because anything beats nothing. He also open-sourced [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]] under MIT license as his "personal AI" gift, and shipped a v0.40 update that adds a voice [[概念_Agent]] built on [[模型_Gemini_Live]] with full brain access and tool use.

> [!info] Links
> Moore framework: https://x.com/garrytan/status/2058043367704195271
> [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]] v0.40 voice: https://x.com/garrytan/status/2058053659527913566
> [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]] MIT release: https://x.com/garrytan/status/2058053854026191170

[[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] 给经典的 "crossing the chasm" 框架泼了一盆冷水。他指出 Moore 的框架默认买家手里有一套已经习惯的现成方案、在拿你做对比,但当门槛是零、唯一备选就是 "等死" 的时候,这套框架就不成立了。这种场景下,即便 pragmatist 买家也会容忍产品的缺口,因为有总比没有强。他还把自己的个人 AI [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]] 以 MIT license 开源,并发布 v0.40 版本,基于 [[模型_Gemini_Live]] 加入了语音 [[概念_Agent]],拥有完整的 brain access 和 tool use 能力。

> [!info] 链接
> Moore 框架: https://x.com/garrytan/status/2058043367704195271
> [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]] v0.40 语音: https://x.com/garrytan/status/2058053659527913566
> [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]] MIT 开源: https://x.com/garrytan/status/2058053854026191170

#ai/agents #ai/gtm

### [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] (Latent Space, [[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]])

[[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] co-signs a framework about what transformers learn well today and where they hit limits. Referencing earlier work with Ankit on adversarial [[概念_World_Models]], he argues that throwing more parameters at a "demonstrably inefficient paradigm" will be outclassed by a simpler algorithmic solution closer to the Kolmogorov-limit generator of reality. Separately, he introduced [[产品_Kakuna]], a skills system you /plan with and then let /goal for a day, which comes back with the same functionality, the boring work done, and an audit of its own output. His framing: instead of a "dark factory," build a "mullet factory" with lovable user-facing features in front and timeless production engineering in the back.

> [!info] Links
> Transformer limits: https://x.com/swyx/status/2058073815301972368
> [[产品_Kakuna]]: https://x.com/swyx/status/2057876022553690327

[[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] 转发支持了一个关于 transformer 学习能力边界的框架。他援引自己和 Ankit 关于 adversarial [[概念_World_Models]] 的早期讨论,认为继续往一个 "已被证明效率低下的范式" 砸更多参数,最终会被一个更接近 Kolmogorov 极限的简洁算法解超越。他还介绍了一套叫 [[产品_Kakuna]] 的 skills:先用 /plan 制定,再让 /goal 自己干一天,它会带回相同功能、把无聊脏活全部干完,以及一份对自身工作的 audit。他的比喻是,不要去做 "dark factory",而要做 "mullet factory":前台是用户喜爱的独特功能,后台是经得起时间考验的生产工程。

> [!info] 链接
> Transformer 边界: https://x.com/swyx/status/2058073815301972368
> [[产品_Kakuna]]: https://x.com/swyx/status/2057876022553690327

#ai/research #ai/agents

### [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]] ([[公司_Roblox]] Product)

[[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]] is digging into how the best solo founders and engineers use [[概念_Agent]]s to 10x their output, asking them about their AI stack, how they build end-to-end, and how they juggle multiple agents at once. Separately he shared an employee playbook for AI-driven layoffs, leading with two of six tactics: read the signals when leadership starts framing things around "flatter orgs" or "restructuring for the agentic era," and learn [[产品_Codex]] or [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] as the best training grounds for working with agents. If your company won't let you use them, he says, use them anyway.

> [!info] Links
> Solo-founder series: https://x.com/petergyang/status/2057989910125310459
> Layoffs playbook: https://x.com/petergyang/status/2057830781352034322

[[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]] 正在研究顶级 solo 创业者和工程师如何用 [[概念_Agent]] 把产出提升 10 倍,具体问题包括他们的 AI 技术栈、端到端怎么搭、以及如何并行管理多个 agent。另外,他还分享了一份面向员工的 AI 裁员应对指南,前两条建议是:看清信号,当 leadership 开始反复提 "扁平化组织" 或 "为 agentic era 重组",你就该有数了;以及学习 [[产品_Codex]] 或 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]],它们是练习与 agent 协作的最佳训练场。即便公司不让你用,他建议你也要自己用起来。

> [!info] 链接
> Solo-founder 系列: https://x.com/petergyang/status/2057989910125310459
> 裁员应对指南: https://x.com/petergyang/status/2057830781352034322

#ai/careers #ai/agents

### [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] ([[公司_OpenClaw]] founder)

[[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] cheered [[公司_GitHub]] for natively shipping a "10 PRs per person" cap, noting his team had been enforcing the same limit with bots until now. Read between the lines: a native cap is increasingly necessary because AI-generated PRs can otherwise drown a review queue.

https://x.com/steipete/status/2057946259709628781

[[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] 为 [[公司_GitHub]] 原生上线 "每人 10 个 PR" 的限制叫好,提到他们团队此前一直靠 bot 自己实现同样的限制。言下之意是:在 AI 生成 PR 越来越泛滥的当下,这种原生限制几乎是必须的,否则 review 队列会被冲垮。

https://x.com/steipete/status/2057946259709628781

#ai/devtools

## Official Blogs

### [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]], Claude Blog

**New in Claude Managed Agents: [[概念_Dreaming|dreaming]], [[概念_Outcomes|outcomes]], and [[概念_Multiagent_Orchestration|multiagent orchestration]]** (published May 06, 2026)

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] shipped three updates to [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]]. The headline release is **[[概念_Dreaming|dreaming]]**, a research preview where a scheduled process reviews past sessions and memory stores, extracts patterns, and curates memory so agents self-improve between runs, surfacing recurring mistakes, converged workflows, and team-wide preferences that a single agent can't see on its own. Second is **[[概念_Outcomes|outcomes]]**: you write a rubric describing what success looks like, and a separate grader (with its own context window so it isn't tainted by the agent's reasoning) evaluates each output and pinpoints what to change. In internal benchmarks, outcomes improved task success by up to 10 points over a standard prompting loop, with +8.4% on docx and +10.1% on pptx generation. Third is **[[概念_Multiagent_Orchestration|multiagent orchestration]]**: a lead agent breaks a job into pieces and fans subagents out across a shared filesystem, checking back mid-workflow because every event and agent memory is persistent, with full traces visible in the Claude Console. Early users include [[公司_Harvey]] (~6x completion rates with dreaming on long-form legal drafting), [[公司_Netflix]]'s platform team (parallel build-log analysis across thousands of apps), Spiral by Every (lead agent on [[模型_Claude_Haiku]] delegating drafts to subagents on [[模型_Claude_Opus]], gated by outcomes against their editorial rubric), and Wisedocs (50% faster document reviews with outcomes-graded QA).

> [!quote] Anthropic
> Together, memory and dreaming form a robust memory system for self-improving agents. Memory lets each agent capture what it learns as it works. Dreaming refines that memory between sessions, pulling shared learnings across agents and keeping it up-to-date.

https://claude.com/blog/new-in-claude-managed-agents

**Claude Managed Agents 上新:[[概念_Dreaming|dreaming]]、[[概念_Outcomes|outcomes]]、[[概念_Multiagent_Orchestration|multiagent orchestration]]**(发布于 2026 年 5 月 6 日)

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 一次性给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 发了三个更新。最受关注的是 **[[概念_Dreaming|dreaming]]** research preview:一个定时任务会回顾过去的 session 和 memory store,提取模式并整理记忆,让 agent 在两次运行之间自我改进,从而暴露单个 agent 自己看不到的反复犯错、共识工作流以及团队层面的偏好。第二个是 **[[概念_Outcomes|outcomes]]**:你写一份描述 "什么算成功" 的 rubric,由一个独立的 grader(拥有自己的 context window,不会被 agent 自己的推理污染)来打分并指出该改什么。Anthropic 内部 benchmark 显示,outcomes 让任务成功率最多提升 10 个百分点,其中 docx 生成 +8.4%、pptx +10.1%。第三个是 **[[概念_Multiagent_Orchestration|multiagent orchestration]]**:lead agent 把任务拆给若干 subagent,大家共享同一个文件系统并行执行,因为所有 event 和 agent 记忆都持久化,lead 可以在工作流中途回头查看进度,Claude Console 里能看到完整 trace。早期用户包括 [[公司_Harvey]](dreaming 让长篇法律起草任务的完成率提升约 6 倍)、[[公司_Netflix]] 平台团队(跨数千应用并行分析构建日志)、Spiral by Every(lead 跑在 [[模型_Claude_Haiku]] 上,把起草任务分发给跑 [[模型_Claude_Opus]] 的 subagent,再用 outcomes 按编辑 rubric 把关)、以及 Wisedocs(outcomes 评分让文档 review 速度提升 50%)。

> [!quote] Anthropic
> Memory 和 dreaming 一起构成了一套面向自我改进 agent 的记忆系统。Memory 让每个 agent 在工作中沉淀所学,dreaming 则在 session 之间打磨这份记忆,把多个 agent 的共同 learning 汇总并持续更新。

https://claude.com/blog/new-in-claude-managed-agents

#ai/agents #ai/anthropic #ai/products #ai/dreaming #ai/outcomes #ai/multiagent

## Podcasts

### Unsupervised Learning, Ep 87: Gemini Co-Lead on World Models, RL's Next Domains & Continual Learning

> [!tldr] The Takeaway
> The "GPT moment" for video and images hasn't arrived yet, and [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] is betting on [[概念_World_Models]] partly as insurance, not because anyone is convinced the bet pays.

[[人物_Oriol_Vinyals]] co-leads [[模型_Gemini]] alongside [[人物_Noam_Shazeer]] and [[人物_Jeff_Dean]], and has been one of the architects of deep learning's last decade. Recorded a day after Google I/O, he draws a sharp distinction between two paths today's labs are pursuing: the coding / self-improvement angle (the model rewrites the model) and the world-models angle (the model being rewritten is multimodal and grounded in vision). [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] has been investing in the second since before Gemini even existed, training jointly across language, vision and video, but Vinyals concedes the "GPT moment" for video and images is not yet here.

His most striking framing is hedged confidence rather than conviction:

> [!quote] Oriol Vinyals
> Do we need world models? If we make it work, definitely we'll need it. If we don't, maybe it's okay. But it's good to have the bets as well placed rightfully.

On velocity, he notes that [[模型_Gemini]] Flash is now outperforming the Pro of only a few months ago, and that keeps happening, a reminder that "frontier" is a floor that keeps rising rather than a static ceiling. On [[3-资源 Resources/AI Digest wiki/公司/公司_Google]]'s structural advantage, Vinyals argues the company is unique because the rest of the org is fully bought into the LLM era, so the Gemini team can push more research risk knowing distribution will follow. The vertical integration with TPU compounds this: he recounts being in a room around 2013 to 2014 with [[人物_Jeff_Hinton]], [[人物_Jeff_Dean]] and [[人物_Ilya_Sutskever]] deciding what servers should look like, with the realization that you can predict where research is going and shape [[概念_Capex|capex]] years ahead.

Asked about selling compute to [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]], he frames it as portfolio thinking rather than abandoning conviction: compute that creates revenue today gets reinvested into longer-horizon research. His parting line to builders: use the models for anything you do, even if you think there is no remote connection to AI.

https://www.youtube.com/watch?v=NQczevdpxq0

> [!tldr] 核心要点
> 视频和图像领域的 "GPT moment" 还没真正到来,[[3-资源 Resources/AI Digest wiki/公司/公司_Google]] 押注 [[概念_World_Models]] 多少带 "对冲" 性质,而不是因为谁笃定这条路一定赢。

[[人物_Oriol_Vinyals]] 与 [[人物_Noam_Shazeer]]、[[人物_Jeff_Dean]] 一起共同领导 [[模型_Gemini]],是过去十年深度学习诸多突破的塑造者之一。在 Google I/O 刚结束一天后录制的这次对话里,他给出了一个清晰的区分:当前各家 lab 在走两条路线,一条是 coding / self-improvement 路线(模型改写模型),另一条是 world model 路线(被改写的那个模型是多模态、带视觉理解的)。[[3-资源 Resources/AI Digest wiki/公司/公司_Google]] 早在 Gemini 立项之前就在重投后者,把语言、视觉和视频混合训练,但 Vinyals 也承认,视频和图像的 "GPT moment" 还没真正到来。

他最有意思的态度,是带保留的自信,而不是斩钉截铁的笃定:

> [!quote] Oriol Vinyals
> 我们需要 world model 吗?如果它能 work,那肯定需要;如果不 work,也许也 OK。但把赌注下在该下的地方,本来就是好事。

谈到模型进步速度,他提到现在的 [[模型_Gemini]] Flash 已经超过几个月前的 Pro,而且这种现象在持续发生。"前沿" 不是静态的天花板,而是一直在抬升的地板。谈到 [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] 的结构性优势,他认为最大的不同是公司其他部分已经完全 buy in LLM 时代,所以 Gemini 团队可以承担更高的研究风险,因为知道分发渠道会跟上。和 TPU 硬件的纵向整合放大了这一点:他回忆 2013 到 2014 年左右和 [[人物_Jeff_Hinton]]、[[人物_Jeff_Dean]]、[[人物_Ilya_Sutskever]] 一起在房间里决定服务器配置,意识到你能预测研究方向,就能反过来影响多年后的 [[概念_Capex|capex]] 走向。

被问到把算力卖给 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]],他用组合思维解释,而不是 "不再看好" 的让步:今天能产生现金流的算力,可以反哺更长周期的研究。给 builder 的临别赠言:就去用模型,哪怕你的事情看起来跟 AI 八竿子打不着。

https://www.youtube.com/watch?v=NQczevdpxq0

#ai/research #ai/gemini #ai/world-models #ai/capex

---

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

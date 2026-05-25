---
date: 2026-05-20
type: ai-digest
sources:
  - podcast
  - x
  - blog
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-20T12:59:39.856Z
---
---
date: 2026-05-20
type: ai-digest
sources:
  - podcast
  - x
  - blog
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-20T12:41:00.139Z
---
# AI Builders Digest — 2026-05-20

> [!tldr] Today's headlines / 今日要点
> Andrej Karpathy joins Anthropic. Sam Altman opens $2M token grants to every current YC batch startup and rolls out 1–3 year compute commits. Google ships Gemini 3.5 Flash with double-digit benchmark jumps and launches a personal agent called Gemini Spark. Anthropic GA's self-hosted sandboxes and MCP tunnels for Managed Agents. Enterprise AI token spend emerges as the new boardroom pain point.
>
> Karpathy 加入 Anthropic;Sam Altman 给 YC 当期所有公司送 200 万美元 token 额度,同时推出 1–3 年算力承诺;Google 发布 Gemini 3.5 Flash,在 agentic 基准上有大幅提升,同时推出个人 agent Gemini Spark;Anthropic 的 Managed Agents 正式支持自托管 sandbox 和 MCP tunnels;企业里 token 花费正在成为 CIO 们最头疼的新问题。

#ai/labs #ai/agents #ai/products

---

## X / Twitter

### [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] joins Anthropic
[原推 / Tweet](https://x.com/karpathy/status/2056753169888334312)

Andrej Karpathy, formerly Director of AI at Tesla and a founding member of OpenAI, announced he's joining Anthropic to get back to hands-on R&D. He frames the next few years at the LLM frontier as "especially formative" and adds that he still cares deeply about education and plans to resume that work in time.

> [!quote] Karpathy
> "I've joined Anthropic. I think the next few years at the frontier of LLMs will be especially formative. I am very excited to join the team here and get back to R&D."

Andrej Karpathy(前 Tesla AI 总监、OpenAI 创始成员之一)宣布加入 Anthropic,回到一线 R&D。他把接下来几年身处 LLM 前沿形容为"格外关键的几年",同时也强调自己仍然非常看重教育方向,会在合适的时候继续做下去。

> [!quote] Karpathy
> "我加入了 Anthropic。我认为接下来几年身处 LLM 前沿格外关键。我非常期待回到 R&D。"

#ai/talent

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Sam_Altman]] — Capacity commits and YC token grants
Tweets: [tokens for commits](https://x.com/sama/status/2056827105401614656) · [allocation note](https://x.com/sama/status/2056834734915977382) · [$2M YC grant](https://x.com/sama/status/2056933166875857290)

OpenAI CEO Sam Altman says customers are increasingly asking for capacity certainty, and OpenAI is now offering discounted tokens for 1–3 year commits. In parallel, OpenAI is putting $2M of tokens into every startup in the current YC batch — a deliberate bet on "tokenmaxxing" early-stage companies — while reserving enough capacity for ChatGPT and Codex. His framing: as models get better, "the world will be capacity-constrained for some time."

> [!quote] Altman
> "i am excited to see what will happen with tokenmaxxing startups, both for how they work internally and the products they can build."

OpenAI CEO Sam Altman 表示,越来越多客户在追问 token 容量的确定性,OpenAI 因此推出按 1–3 年承诺给予 token 折扣的方案。与此同时,OpenAI 向 YC 当期每家创业公司投放 200 万美元的 token 额度,押注那些"tokenmaxxing"风格的早期公司,同时保留 ChatGPT、Codex 等核心产品的算力。他的判断是:模型还在变强,"在相当一段时间里全世界都会处于算力紧张状态"。

> [!quote] Altman
> "我很期待看到 tokenmaxxing 风格的创业公司,无论是他们自己内部怎么运转,还是他们能做出什么样的产品。"

#ai/business #ai/compute

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] — Token cost is the new enterprise pain point
Tweets: [CIO dinner notes](https://x.com/levie/status/2056965292753146019) · [Gemini 3.5 Flash on Box eval](https://x.com/levie/status/2056804573449474527)

Box CEO Aaron Levie reports from a dinner with Fortune 500 CIOs that "token costs will become a dominant topic in enterprises going forward" — and crucially, nobody feels they have a working answer yet. Companies are mixing strategies: routing workloads to cheaper or stronger models, tiering agent access by user role, setting per-team spend caps, requiring use-case justifications, or just leaving access wide open. Separately, on Box's internal "Complex Work Eval", Gemini 3.5 Flash beats Gemini 3 Flash by 12 points on hard knowledge-worker tasks, with the biggest jumps in healthcare (+22pp) and life sciences (+20pp).

> [!quote] Levie
> "A mix of strategies are being employed, but basically no one feels like they have the right solution."

Box CEO Aaron Levie 在一场 Fortune 500 CIO 晚宴后总结:"未来 token 成本会成为企业里最重要的议题",而且目前几乎没有 CIO 觉得自己找到了正解。企业普遍混用多种策略:把不同负载路由到不同模型、按用户角色分级开放 agent、给团队设花费上限、要求按 use case 申请预算,或者干脆全公司放开。另外,在 Box 内部的"复杂工作评测"里,Gemini 3.5 Flash 相比 Gemini 3 Flash 在复杂知识工作上整体提升 12 个百分点,医疗(+22pp)和生命科学(+20pp)的跃升最明显。

> [!quote] Levie
> "大家都在尝试各种组合,但说实话,没人觉得自己手里这套方案就是对的。"

#ai/enterprise #ai/cost

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Josh_Woodward]] — Gemini Spark, Google's personal AI agent
[原推 / Tweet](https://x.com/joshwoodward/status/2056873495116845485) · [accent reply](https://x.com/joshwoodward/status/2056830338110996909) · [thanks reply](https://x.com/joshwoodward/status/2056838729667649571)

Google Labs / Gemini VP Josh Woodward introduced Gemini Spark, a "24/7 personal AI agent" pitched as proactively managing tasks and helping users navigate their digital life "under your direction." It's rolling out to trusted testers this week and as a beta for US Google AI Ultra subscribers the following week. Replies hint at more accents and voices on the roadmap.

Google Labs / Gemini 部门 VP Josh Woodward 发布了 Gemini Spark,定位是"24/7 的个人 AI agent",可以在用户授意下主动管理任务、帮助处理日常数字生活。本周先发给 trusted testers,下周向美国的 Google AI Ultra 订阅用户开放 Beta。从回复看,未来还会加入更多口音和声音选项。

#ai/agents #ai/google

---

### [[3-资源 Resources/AI Digest wiki/公司/公司_Google_Labs]] — Project Genie expansion + Computational Discovery
Tweets: [Project Genie update](https://x.com/GoogleLabs/status/2056872996988756228) · [Flow anniversary](https://x.com/GoogleLabs/status/2056813720257663354) · [Computational Discovery](https://x.com/GoogleLabs/status/2056812957775142985)

Google Labs shipped a big Project Genie update: users can now generate worlds grounded in real Google Maps Street View locations (US only), keep a library of past creations, and share worlds externally — Ultra subscribers can even remix what others share. Project Genie is rolling out globally to eligible Google AI Ultra subscribers (18+). Separately, Google Labs unveiled Computational Discovery, an agentic research engine powered by AlphaEvolve and the Empirical Research Agent (ERA) that generates and evaluates thousands of code variations to accelerate finding new models and algorithms.

Google Labs 给 Project Genie 推了一次大更新:用户现在可以从真实的 Google Maps 街景位置(暂限美国)出发生成世界,管理自己已生成世界的 Library,并把世界分享出去 —— Ultra 订阅用户还可以 remix 别人分享的世界。Project Genie 正在全球向符合条件的 Google AI Ultra 订阅用户(18+)开放。同时,Google Labs 还发布了 Computational Discovery,一个由 AlphaEvolve 和 Empirical Research Agent(ERA)驱动的 agentic 研究引擎,可以批量生成和评估上千种代码变体,用来加速发现新模型与新算法。

#ai/products #ai/research

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Matt_Turck]] — Gemini 3.5 Flash benchmark take
[原推 / Tweet](https://x.com/mattturck/status/2056834038946775343)

FirstMark VC and MAD podcast host Matt Turck calls Gemini 3.5 Flash a "genuinely impressive release", pointing to 83.6% MMMU-Pro on multimodal, 76.2% on Terminal-Bench and 56.5% on Toolathon for agentic coding, and 57.9% on Finance Agent 2 ("we are cooked"), plus leading SWE-Bench and OSWorld scores. He notes it's still benchmarks and not cheap (~$9/M output), but the takeaway is the three frontier labs are now genuinely racing.

FirstMark 的 VC、MAD 播客主持人 Matt Turck 把 Gemini 3.5 Flash 形容为"真正让人印象深刻的发布":MMMU-Pro 多模态 83.6%、Terminal-Bench 76.2% 与 Toolathon 56.5% 的 agentic coding 成绩、Finance Agent 2 拿到 57.9%("我们这些做金融的真的没活路了"),以及 SWE-Bench、OSWorld 等基准上的领先。他也承认这些都还只是 benchmark,且价格不便宜(每百万 output token 约 9 美元),但结论是:三家头部 lab 现在是真的在卷。

#ai/benchmarks

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Guillermo_Rauch]] — Vercel's new CDN pricing + Claude Managed Agents integration
Tweets: [smoothed CDN pricing](https://x.com/rauchg/status/2056802789477740713) · [Claude Managed Agents + Vercel Sandbox](https://x.com/rauchg/status/2056735989830471977) · [rerun.io stack](https://x.com/rauchg/status/2056734559048536070)

Vercel CEO Guillermo Rauch announced a CDN pricing model designed to "smooth over" traffic spikes and viral events — predictable pricing without slow routes, degraded PoPs, or priority bandwidth tiers. Separately, Vercel Sandbox is now an integration target for Anthropic's Claude Managed Agents, letting agents execute tools inside a Vercel-managed VM environment.

Vercel CEO Guillermo Rauch 推出了一种新的 CDN 计费模型,目标是"抹平"流量尖峰和病毒式爆款带来的账单冲击 —— 不通过降级路由、降级 PoP 或分级带宽,而是给客户提供一个可预测的价格。同时,Vercel Sandbox 现在已成为 Anthropic Claude Managed Agents 的官方集成之一,agent 可以在 Vercel 托管的 VM 沙箱里跑工具调用。

#ai/infra

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] — "We've entered the diffusion era"
[原推 / Tweet](https://x.com/nikunj/status/2056865808832397344)

FPV Ventures partner Nikunj Kothari argues that even the AI-pilled crowd hasn't priced in the shift from assistant → coworker → autonomous worker. He's basing this on three things: labs investing heavily in long-horizon RL environment data, harnesses (he names "/goal" and Droid Missions) supporting longer and longer tasks, and models getting much better at recursively correcting their own mistakes. The framing he prefers: AI has entered "the diffusion era" — not diffusion models, but a 10–20 year phase of AI being diffused into everything, "the last mile of the last mile."

> [!quote] Kothari
> "Yes, 'autonomy' truly doesn't work yet, but the harnesses and the model capabilities are going to get us there within this area for a large faction of jobs."

FPV Ventures 合伙人 Nikunj Kothari 认为,哪怕是湾区里最相信 AI 的人群,也还远远没有 price in 这件事:AI 正在从 assistant → coworker → 自主 worker 演化。他给出三个判断依据:lab 们都在重金收集长程任务的 RL 数据;harness 比如 "/goal"、Droid Missions 支持的任务时长越来越长;模型越来越擅长递归地纠错。他更喜欢这样定义这个时代 —— AI 进入了 "diffusion era",不是 diffusion model,而是接下来 10–20 年 AI 渗透到一切工作中的阶段,他称之为"最后一公里的最后一公里"。

> [!quote] Kothari
> "没错,所谓 '自主' 现在还不真的 work,但凭借 harness 和模型本身的能力提升,在这个领域里大部分工种迟早都会到那一天。"

#ai/agents #ai/thesis

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] — Tokenmaxxing + WinFS revisited as GBrain
Tweets: [tokenmaxxing](https://x.com/garrytan/status/2056931642967798226) · [WinFS / GBrain](https://x.com/garrytan/status/2056967665001082919) · [Rick Rubin pod](https://x.com/garrytan/status/2056976600294650266)

Y Combinator president and CEO Garry Tan noted that one of his most personal historical bets — Microsoft's failed WinFS effort, which he worked on in 2003–2005 — is suddenly buildable in the LLM era, which he's now pursuing as a project called GBrain. He also confirmed "tokenmaxxing" as the new orientation for YC-era startups, riffing on Sam Altman's $2M token grant.

YC 总裁兼 CEO Garry Tan 说,他个人历史里最有情结的一个项目 —— 微软 2003–2005 年那个失败的 WinFS —— 在 LLM 时代终于有可能做出来了,他现在正以 GBrain 这个项目去推进。他也确认了 "tokenmaxxing" 是当下 YC 时代创业公司的新姿势,这是对 Sam Altman 那 200 万美元 token 资助的呼应。

#ai/yc

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Ryo_Lu]] — Composer 2.5 as a Cursor all-rounder
Tweets: [Composer 2.5 workflow](https://x.com/ryolu_/status/2056892527626817935) · [Cursor in Jira](https://x.com/ryolu_/status/2056878599333102053)

Cursor design lead Ryo Lu shared his actual daily-driver setup: Composer 2.5 for planning, building, iteration, and debugging — calling it a great all-rounder, especially for UI work paired with Cursor's Design Mode. He also flagged that Cursor is now embedded inside Jira, letting teams turn backlog items into actual code work without leaving Jira.

Cursor 设计负责人 Ryo Lu 分享了他实际在用的工作流:从 planning、构建、迭代到 debug 都用 Composer 2.5,尤其在 UI 工作上配合 Cursor 的 Design Mode 体验很顺。他也透露 Cursor 现在已经嵌入 Jira,团队可以直接在 Jira 里把 backlog 转成真正的代码工作,不用跳出来。

#ai/devtools

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] — A 4-step AI SDLC
[原推 / Tweet](https://x.com/swyx/status/2056877529991205072) · [contextual got windsurfed](https://x.com/swyx/status/2056999228405346812) · [RSI is here](https://x.com/swyx/status/2056790544731484358)

Latent Space's Swyx (also at Cognition, AI Engineer, Temporal) wrote down his concrete recipe for an AI-driven SDLC: (1) keep ~50 tests in place with explicit instructions to add more, including computer-vision-based visual spot checks across mobile/desktop/iPad/ultrawide; (2) plan a refactor that isolates hot paths, adds proper logging and error boundaries; (3) explicitly allow breaking backward compatibility and map all remaining work before grinding through a slice, with periodic commit/deploy/test pauses; (4) periodically spot-check the deployed app and "/steer" bugs as they show up.

Latent Space 的 Swyx(同时也在 Cognition、AI Engineer、Temporal)写出了他这套 AI 驱动 SDLC 的具体配方:1)预先放好大约 50 个测试,并明确指示 agent 继续加测试,包括用 computer vision 在 mobile/desktop/iPad/ultrawide 上做视觉 spot check;2)做一轮规划,把 hot path 切成独立文件,加上规范的 logging 和 error boundary;3)明确允许打破向后兼容,先把剩余工作整体梳理清楚,再一片片推进,中间定时停下来 commit、部署和测试;4)定期对线上功能做 spot check,出现 bug 就用 /steer 现场纠偏。

#ai/devworkflow

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]] — Builder muscle vs influencer reflex
Tweets: [builder vs influencer](https://x.com/petergyang/status/2056953057066598805) · [Gemini lead quotes](https://x.com/petergyang/status/2056927645657641378) · [pre-meeting ask](https://x.com/petergyang/status/2056910185650856446)

Roblox PM and Creator Economy writer Peter Yang reflected after Google IO that he's worried about being just an "influencer with a selfie cam" and wants to keep his "builder muscle" from atrophying — share learnings and mistakes from actually shipping, not just commentary. He also surfaced striking quotes from a Google product lead he sat down with: "Just try a lot and build to learn"; "You need to do 3–4 iterations to find what takes off"; and "We only have a 90 day roadmap and maybe if we are lucky it's 120 days. I don't know if we'll ever go back to 1 year roadmaps. I haven't been working on one of those in 5 years."

> [!quote] A Google product lead, via Peter Yang
> "We only have a 90 day roadmap and maybe if we are lucky it's 120 days."

Roblox PM、创作者经济写作者 Peter Yang 在 Google IO 之后反思:他不想做一个"举着自拍杆的 influencer",他想保住自己作为"builder"的肌肉 —— 分享真实做产品过程中的经验和踩过的坑,而不是只做评论。他还引用了他与 Google 一位产品负责人对话时的几个金句:"多试,在做中学"、"通常需要 3–4 次迭代才能发现什么真的会起飞"、"我们的 roadmap 只有 90 天,运气好的话 120 天。我不知道我们还会不会回到一年期的 roadmap,我已经 5 年没做过那种东西了。"

> [!quote] Google 产品负责人(via Peter Yang)
> "我们的 roadmap 只有 90 天,运气好的话 120 天。"

#ai/products

---

### [[3-资源 Resources/AI Digest wiki/产品/产品_Claude]] — The Problem Solvers featuring Scott Wu
Tweets: [series intro](https://x.com/claudeai/status/2056805730359931007) · [Scott Wu episode](https://x.com/claudeai/status/2056805728774402428) · [self-hosted sandboxes + MCP tunnels](https://x.com/claudeai/status/2056645493493575681)

Anthropic kicked off a new series called The Problem Solvers, featuring founders building hard things on Claude. The first episode features Scott Wu, who runs Cognition — the team behind Devin, an AI software engineer built on Claude — with the stated goal of making engineering 10x faster. Anthropic also pointed users to today's release of self-hosted sandboxes on the Claude Platform plus a research-preview request form for MCP tunnels.

Anthropic 推出了新系列 The Problem Solvers,聚焦那些在 Claude 上做难题的创始人。第一集的主角是 Scott Wu —— Cognition 的负责人、Devin 的团队负责人(Devin 是构建在 Claude 之上的 AI 软件工程师),目标是把工程效率提升 10 倍。Anthropic 同时也提示,Claude Platform 上的 self-hosted sandboxes 今天起开放,MCP tunnels 进入 research preview,可以申请试用。

#ai/agents

---

## Official blogs / 官方博客

### Anthropic Engineering — Scaling Managed Agents: Decoupling the brain from the hands
By Lance Martin, Gabe Cemaj, Michael Cohen · [原文 / Article](https://www.anthropic.com/engineering/managed-agents)

Anthropic's engineering team explains the architectural rewrite behind Claude Managed Agents: they moved from a single container that held the "brain" (Claude + harness), the "hands" (sandbox), and the "session" (event log) together — to three decoupled interfaces. The harness now calls the sandbox like any other tool (`execute(name, input) → string`), session state lives in a durable log outside the harness (`getSession(id)`, `emitEvent(id, event)`), and credentials are kept in a vault that Claude's generated code can never reach. Concrete payoff: p50 time-to-first-token dropped ~60% and p95 dropped over 90%, because sessions no longer wait for a container to be provisioned before inference starts. The piece frames the design as an OS-style virtualization play — "designing a system for programs as yet unthought of" — so future harnesses, sandboxes, and even Pokémon emulators can be swapped in without redesigning the whole stack.

> [!quote] Anthropic Engineering
> "The harness doesn't know whether the sandbox is a container, a phone, or a Pokémon emulator."

Anthropic 工程团队详细解释了 Claude Managed Agents 背后的架构重写:他们把原本耦合在一个 container 里的"大脑"(Claude + harness)、"手"(sandbox)、"会话"(事件日志)拆成了三个独立接口。现在 harness 像调用普通工具一样调用 sandbox(`execute(name, input) → string`),会话日志存在 harness 之外的持久存储里(`getSession(id)`、`emitEvent(id, event)`),凭据则被放进一个 Claude 生成代码永远访问不到的 vault。直接的收益是:p50 的 time-to-first-token 降了大约 60%,p95 降了超过 90%,因为 session 不再需要等待 container 起好才能开始 inference。文章把这套设计类比成操作系统级别的虚拟化 —— "为还未出现的程序设计系统" —— 这样未来不管是新的 harness、新的 sandbox,甚至是 Pokémon 模拟器都能挂上去,不用动整条 stack。

> [!quote] Anthropic Engineering
> "harness 并不在意 sandbox 是一个 container、一台手机,还是一个 Pokémon 模拟器。"

#ai/anthropic #ai/agents

---

### Claude Blog — New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels
Published May 19, 2026 · [原文 / Article](https://claude.com/blog/claude-managed-agents-updates)

Anthropic announced two things on the product side of Managed Agents. First, self-hosted sandboxes (public beta): the agent loop stays on Anthropic's infrastructure, but tool execution moves into your own infra or a managed provider — Cloudflare, Daytona, Modal, or Vercel — so sensitive files, packages, and services never leave your perimeter, and you set the CPU/memory/runtime image. Second, MCP tunnels (research preview): a lightweight gateway you deploy makes a single outbound connection, letting agents reach internal databases, private APIs, knowledge bases, and ticketing systems with no inbound firewall rules and no public endpoints. Customer call-outs include Amplitude's Design Agent on Cloudflare, Clay's Sculptor on Daytona, and Rogo's finance analyst agent on Vercel.

Anthropic 在 Managed Agents 的产品侧宣布了两件事。第一,self-hosted sandboxes 进入 public beta:agent loop 仍然跑在 Anthropic 这边,但工具执行被搬到客户自己的基础设施,或者 Cloudflare、Daytona、Modal、Vercel 这些托管 sandbox 提供商上 —— 也就是说敏感文件、依赖、服务都不会离开企业内网,而且 CPU、内存、运行时镜像也都由企业自己控制。第二,MCP tunnels 进入 research preview:客户部署一个轻量级网关,它只发起一条 outbound 连接,agent 就可以访问内部数据库、私有 API、知识库、工单系统,无需开放 inbound 防火墙规则,也无需暴露任何公网端点。文章里点名的客户案例包括 Amplitude 的 Design Agent(基于 Cloudflare)、Clay 的 Sculptor(基于 Daytona)、Rogo 的金融分析师 agent(基于 Vercel)。

#ai/anthropic #ai/enterprise

---

## Podcasts / 播客

### Training Data — Rebuilding IT From the Ground Up for the AI Age: Serval's Jake Stauch
[原视频 / Video](https://www.youtube.com/watch?v=j7ypvRUFY7M)

> [!tldr] The Takeaway
> If you're an application-layer AI startup, your moat is not raw capability — it's the boundaries you build around the model so an enterprise feels safe letting it run wild.

Serval founder and CEO Jake Stauch is rebuilding ServiceNow from scratch for the AI era. His pitch is that ServiceNow got the primitives right — workflows on top of databases — but those workflows used to take weeks of dedicated developers to build; Serval lets you describe the workflow in natural language and the system generates both the code and the data pipelines. The contrarian view he's most committed to: most application-layer companies will look like wrappers if they try to chase model capability, so the actual product is the boundaries — permissions, approvals, scoped API integrations, audits, logs. Serval splits its agents into two: an admin agent that defines tools and skills, and a helpdesk agent that "can run wild" but can only use what admins have published. He's also bullish on radically smaller teams ("fewer, better, fewer, better"), willing to kill departments by default — Serval doesn't have SDRs or solutions engineers — and on staying flexible enough to rename or rewrite parts of the product every few months. The cost angle is also unusual: because workflows are generated once into TypeScript and then re-run, Serval isn't reselling tokens at runtime, which keeps unit economics healthier than most AI companies.

> [!quote] Jake Stauch
> "I think you have to be happy when the new models come out — how do we make sure whatever we're building is actually not made obsolete by whatever the labs and hyperscalers come out with, but actually is made better?"

Serval 创始人兼 CEO Jake Stauch 正在从零重写 ServiceNow,只不过是 AI 时代版本的。他认为 ServiceNow 当初的核心抽象是对的 —— 在数据库之上构建 workflow —— 但传统做法需要专门的开发者花几周时间手搓;Serval 让你用自然语言描述 workflow,系统直接生成代码,同时也生成抓取数据的管线。他最坚持的反共识观点是:应用层公司如果一味追逐模型能力,最终都会看起来像"套壳",所以真正的产品其实是边界 —— 权限、审批、可控范围的 API 集成、审计、日志。Serval 把 agent 拆成两套:管理员 agent 负责定义工具和技能,helpdesk agent "可以放开手脚",但只能用管理员发布过的能力。他同时坚信团队要尽量小 —— 反复念叨"fewer, better, fewer, better" —— 任何部门都先假设"也许根本不需要这个角色",Serval 既没有 SDR,也没有 SE。他还预期产品每隔几个月就要重命名或者重写一部分,以保留这种灵活性。成本上 Serval 模型也比较独特:workflow 一次性生成 TypeScript 然后反复执行,不需要每次都消耗大量 token,所以单位经济比许多 AI 公司更健康。

> [!quote] Jake Stauch
> "新模型出来时你必须是开心的 —— 你怎么保证自己做的东西不会被 lab 和 hyperscaler 的新发布废掉,反而被它们变得更好?"

#ai/podcast #ai/enterprise #ai/agents

---

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

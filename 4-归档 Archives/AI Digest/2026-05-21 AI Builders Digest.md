---
date: 2026-05-21
type: ai-digest
sources:
  - podcast
  - x
  - blog
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-20T23:10:55.643Z
---
# AI Builders Digest — 2026-05-21

> [!tldr] 今日要点 / Today's takeaway
> [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] 官宣加入 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]];[[3-资源 Resources/AI Digest wiki/模型/模型_Gemini_3.5_Flash]] 在多个企业基准上对上一代有 10pp+ 跃升;[[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] 给 YC 在营批次每家创业公司送 $2M 的 token;[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 把 Claude Managed Agents 拆成 brain/hands/session 三层,并开放自托管 sandbox 与 MCP tunnels。Token 成本、autonomy vs control,正在成为企业 AI 落地的两条主线。

## X / Twitter

### [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] 加入 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]

[[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]](前 Tesla AI Director、[[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] 创始团队成员)宣布加入 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]。他把这次跳槽定位成回到 LLM 前沿做 R&D 的窗口期,称未来几年会"格外关键"(*"the next few years at the frontier of LLMs will be especially formative"*);同时表示他对教育依然投入,之后会在合适的时候把这部分工作捡回来。来源:[原推文](https://x.com/karpathy/status/2056753169888334312)。

[[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]] (former Tesla AI director, [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] founding team) announced he has joined [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]. He framed it as wanting to be at the LLM frontier during what he called *"especially formative"* years for R&D, and said he remains committed to his education work and plans to resume it later. Source: [tweet](https://x.com/karpathy/status/2056753169888334312). #ai/labs

### [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] 的 AI SDLC 四步法

[[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Latent_Space]] 主理人 [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] 写了他目前在用的"AI SDLC"四步流程:(1) 先铺 ~50 个测试,并指示 agent 持续往里加,包括用 computer vision 在 mobile/desktop/iPad/ultrawide 各种分辨率下对 e2e UI 做视觉抽检;(2) `/plan` 把热路径拆成更小的文件,顺手补上日志、错误边界,问"还有什么该为可维护性/性能/AI 编辑重构的";(3) 带着 plan 跑全程,允许打破向后兼容,但要分段 commit/部署/测试,中间不能停;(4) 上线后人工抽检功能,边跑边 `/steer` 修 bug。来源:[原推文](https://x.com/swyx/status/2056877529991205072)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Latent_Space]] host [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx]] laid out his current "AI SDLC" in four steps: (1) seed ~50 tests with standing instructions for the agent to grow the set, including computer-vision spot-checks of e2e UI at mobile/desktop/iPad/ultrawide; (2) `/plan` to split hot paths into smaller files and add logging plus error boundaries, asking "what else should we refactor for maintainability/performance/AI editing?"; (3) execute the plan end-to-end, allow breaking backwards compatibility, but stop periodically to commit/deploy/test without ending the run; (4) keep spot-checking deployed functionality and `/steer` bugs live. Source: [tweet](https://x.com/swyx/status/2056877529991205072). #ai/agents #ai/coding

### [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] VP [[3-资源 Resources/AI Digest wiki/人物/人物_Josh_Woodward]] 发布 [[3-资源 Resources/AI Digest wiki/产品/产品_Gemini_Spark]]

[[3-资源 Resources/AI Digest wiki/公司/公司_Google]] VP [[3-资源 Resources/AI Digest wiki/人物/人物_Josh_Woodward]](Labs / [[3-资源 Resources/AI Digest wiki/产品/产品_Gemini_App]] / Google AI Studio)发布了 [[3-资源 Resources/AI Digest wiki/产品/产品_Gemini_Spark]],定位是"24/7 主动管理任务的个人 AI agent",强调一切都在用户授权范围内行动。本周先给信任测试者,下周对美国 Google AI Ultra 订阅用户开 Beta。来源:[原推文](https://x.com/joshwoodward/status/2056873495116845485)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Google]] VP [[3-资源 Resources/AI Digest wiki/人物/人物_Josh_Woodward]] (Labs / [[3-资源 Resources/AI Digest wiki/产品/产品_Gemini_App]] / Google AI Studio) introduced [[3-资源 Resources/AI Digest wiki/产品/产品_Gemini_Spark]], pitched as a "24/7 personal AI agent designed to proactively manage tasks" entirely under user direction. It rolls to trusted testers this week, with a Beta opening next week for US Google AI Ultra subscribers. Source: [tweet](https://x.com/joshwoodward/status/2056873495116845485). #ai/products

### [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]] 谈 builder 与 90 天 roadmap

Roblox 产品经理、AI 教程作者 [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]] 从 Google IO 回来后写了两条反思。一条是他拒绝变成"只会自拍发推的网红",要继续把自己定位成 builder,把学到的经验和踩过的坑都分享出来——*"cannot let the builder muscle atrophy"*。另一条是他从一位他很欣赏的产品人那里摘了四句话,刚好捕捉到现在产品周期被压扁到什么程度:*"Just try a lot and build to learn"*、*"You need to do 3-4 iterations to find what takes off and what doesn't"*、*"We only have a 90 day roadmap and maybe if we are lucky it's 120 days"*、*"I don't know if we'll ever go back to 1 year roadmaps. I haven't been working on one of those in 5 years."* 来源:[反思](https://x.com/petergyang/status/2056953057066598805) · [四句引用](https://x.com/petergyang/status/2056927645657641378)。

Roblox PM and AI-tutorial writer [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]] returned from Google IO with two takes. First, he refused to become "an influencer wielding a selfie cam" and recommitted to being a builder who ships and shares mistakes — *"cannot let the builder muscle atrophy."* Second, he quoted four lines from a builder he admires that capture how compressed product horizons have become: *"Just try a lot and build to learn,"* *"You need 3-4 iterations to find what takes off and what doesn't,"* *"We only have a 90 day roadmap and maybe if we are lucky it's 120 days,"* and *"I haven't been working on one-year roadmaps in five years."* Sources: [reflection](https://x.com/petergyang/status/2056953057066598805) · [four quotes](https://x.com/petergyang/status/2056927645657641378). #ai/products

### [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] Labs:[[3-资源 Resources/AI Digest wiki/产品/产品_Project_Genie]] 更新 + [[3-资源 Resources/AI Digest wiki/产品/产品_AlphaEvolve]] ERA

Google Labs 给 [[3-资源 Resources/AI Digest wiki/产品/产品_Project_Genie]] 推了一波更新:Street View Grounding(从美国地图上任意一个 pin 开始生成世界,可以选"沙漠"或"海洋"等风格)、Library(管理和 remix 历史创作)、外部分享(任何人可看预览,Ultra 订阅者可探索和 remix);现已逐步开放给所有符合条件的 Google AI Ultra 全球订阅用户(18+)。另一边,他们发布了 Computational Discovery,由 [[3-资源 Resources/AI Digest wiki/产品/产品_AlphaEvolve]] + 新的 Empirical Research Agent (ERA) 驱动——这是一个"代理式研究引擎",可以生成并评估上千种代码变体,大幅压缩发现先进模型和算法的时间。来源:[Genie 更新](https://x.com/GoogleLabs/status/2056872996988756228) · [Computational Discovery](https://x.com/GoogleLabs/status/2056812957775142985)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Google]] Labs shipped a batch of updates to [[3-资源 Resources/AI Digest wiki/产品/产品_Project_Genie]]: Street View Grounding (start a generated world from any Google Maps pin in the US, pick a style like "Desert Sands" or "Ocean World"), a Library to organize and remix past creations, and external sharing (anyone can watch a preview, Ultra subscribers can explore and remix). It's now rolling globally to all eligible Google AI Ultra subscribers (18+). Separately, they announced Computational Discovery, powered by [[3-资源 Resources/AI Digest wiki/产品/产品_AlphaEvolve]] and a new Empirical Research Agent (ERA) — an agentic research engine that generates and evaluates thousands of code variations to accelerate discovery of advanced models and algorithms. Sources: [Genie](https://x.com/GoogleLabs/status/2056872996988756228) · [Computational Discovery](https://x.com/GoogleLabs/status/2056812957775142985). #ai/products #ai/research

### [[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Guillermo_Rauch]]:CDN 平滑定价 + Managed Agents 集成

[[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Guillermo_Rauch]] 宣布上线一种新的 CDN 定价模型,可以"smooth over"流量尖峰和病毒式事件,定位是*"predictability without slow routes, degraded PoPs, or priority bandwidth tiers"*——也就是不靠把你降级、不靠绕路、不靠搞分级带宽来扛突发。同时他还高亮了本周落地的 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] × [[3-资源 Resources/AI Digest wiki/产品/产品_Vercel_Sandbox]] 集成。来源:[CDN 定价](https://x.com/rauchg/status/2056802789477740713) · [Managed Agents 集成](https://x.com/rauchg/status/2056735989830471977)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Guillermo_Rauch]] announced a new CDN pricing model that "smooths over" traffic spikes and viral events, framed as *"predictability without slow routes, degraded PoPs, or priority bandwidth tiers."* He also highlighted the new [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] × [[3-资源 Resources/AI Digest wiki/产品/产品_Vercel_Sandbox]] integration that landed this week. Sources: [CDN pricing](https://x.com/rauchg/status/2056802789477740713) · [Managed Agents x Sandbox](https://x.com/rauchg/status/2056735989830471977). #ai/infra

### [[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]]:Token 成本是 CIO 桌上的头号话题

[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] 写了两条很扎实的东西。第一条:他刚和一群 Fortune 500 CIO 吃完饭,*"token costs"* 是全晚最激烈的话题,*"basically no one feels like they have the right solution"*——目前大家在混着用几种打法:把不同 workload 路由到不同模型、按用户类型决定能用更好/更差的 agent、按团队设支出上限、让团队按 use-case 自证 ROI、也有人完全放开。第二条:[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] 用自家 Complex Work Eval(银行、咨询、公共部门、医疗等场景下的复杂文档任务)评测 [[3-资源 Resources/AI Digest wiki/模型/模型_Gemini_3.5_Flash]],对 [[3-资源 Resources/AI Digest wiki/模型/模型_Gemini_3_Flash]] 平均跃升 12pp,公共部门 +17pp(59% → 76%)、医疗 +22pp(51% → 73%)、生命科学 +20pp(47% → 67%)、金融 +8pp(73% → 81%)。Gemini 3.5 Flash 即将在 Box AI Studio 和 Box API 提供;Box MCP Server 也会很快接入 Gemini app。来源:[Token 成本](https://x.com/levie/status/2056965292753146019) · [Gemini 3.5 Flash 评测](https://x.com/levie/status/2056804573449474527)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] posted two substantive items. First, after a dinner with Fortune 500 CIOs he said *"token costs"* was the most heated topic of the night, with *"basically no one feels like they have the right solution"* — companies are mixing strategies: routing workloads to different models, gating better-or-worse agents by user type, setting team spend caps, making teams justify usage by use-case, and some just letting users go unfettered. Second, Box's own Complex Work Eval on [[3-资源 Resources/AI Digest wiki/模型/模型_Gemini_3.5_Flash]] shows a 12pp average jump over [[3-资源 Resources/AI Digest wiki/模型/模型_Gemini_3_Flash]] on complex document tasks, including +17pp in public sector (59% → 76%), +22pp in healthcare (51% → 73%), +20pp in life sciences (47% → 67%), and +8pp in financial services (73% → 81%). Gemini 3.5 Flash is coming to Box AI Studio and the Box API; the Box MCP Server will be available in the Gemini app soon. Sources: [token costs](https://x.com/levie/status/2056965292753146019) · [Gemini 3.5 Flash eval](https://x.com/levie/status/2056804573449474527). #ai/enterprise #ai/models

### [[3-资源 Resources/AI Digest wiki/公司/公司_Cursor]] 设计师 [[3-资源 Resources/AI Digest wiki/人物/人物_Ryo_Lu]]:[[3-资源 Resources/AI Digest wiki/模型/模型_Composer_2.5]] 全流程通吃

[[3-资源 Resources/AI Digest wiki/公司/公司_Cursor]] 设计师 [[3-资源 Resources/AI Digest wiki/人物/人物_Ryo_Lu]] 说他现在 planning、building/iteration、debugging 都直接用 [[3-资源 Resources/AI Digest wiki/模型/模型_Composer_2.5]],把它当成 all-rounder,尤其和 Cursor 的 Design Mode 配合做 UI 工作时手感很顺。另外他还提到 Cursor 在 Jira 里的集成已经可以把 backlog 直接变成实际工程产出。来源:[Composer 2.5 用法](https://x.com/ryolu_/status/2056892527626817935) · [Cursor in Jira](https://x.com/ryolu_/status/2056878599333102053)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Cursor]] designer [[3-资源 Resources/AI Digest wiki/人物/人物_Ryo_Lu]] said he now uses [[3-资源 Resources/AI Digest wiki/模型/模型_Composer_2.5]] across his entire flow — planning, building/iteration, and debugging — calling it a great all-rounder, especially for UI work paired with Cursor's Design Mode. He also flagged Cursor's new Jira integration that turns backlog tickets into shipped work. Sources: [Composer 2.5 usage](https://x.com/ryolu_/status/2056892527626817935) · [Cursor in Jira](https://x.com/ryolu_/status/2056878599333102053). #ai/coding #ai/products

### [[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]]:WinFS 终于成真了,叫 [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]]

[[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] 调侃自己 2003-2005 在 [[3-资源 Resources/AI Digest wiki/公司/公司_Microsoft]] 时正赶上 [[3-资源 Resources/AI Digest wiki/产品/产品_WinFS]] 项目——一个想做"语义化文件系统"的努力,后来无疾而终。他说:"有了 LLM,WinFS 现在可以做出来了,叫做 [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]]"。他还顺手发了"[[3-资源 Resources/AI Digest wiki/概念/概念_Tokenmaxxing]] confirmed",以及一条提到自己和 Rick Rubin、Slipknot 的 Clown 同期上一个播客,主张*"code can be art too"*。来源:[WinFS → GBrain](https://x.com/garrytan/status/2056967665001082919) · [Tokenmaxxing](https://x.com/garrytan/status/2056931642967798226) · [Rick Rubin](https://x.com/garrytan/status/2056976600294650266)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] joked that he worked at [[3-资源 Resources/AI Digest wiki/公司/公司_Microsoft]] from 2003–2005 trying to make [[3-资源 Resources/AI Digest wiki/产品/产品_WinFS]] work, and now, with LLMs, "WinFS can happen now, and it's called [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]]." He also posted "[[3-资源 Resources/AI Digest wiki/概念/概念_Tokenmaxxing]] confirmed," and shared he was on a podcast with Rick Rubin right after Clown from Slipknot, arguing *"code can be art too."* Sources: [WinFS → GBrain](https://x.com/garrytan/status/2056967665001082919) · [Tokenmaxxing](https://x.com/garrytan/status/2056931642967798226) · [Rick Rubin pod](https://x.com/garrytan/status/2056976600294650266). #ai/products

### [[3-资源 Resources/AI Digest wiki/公司/公司_FirstMark_Capital]] [[3-资源 Resources/AI Digest wiki/人物/人物_Matt_Turck]]:[[3-资源 Resources/AI Digest wiki/模型/模型_Gemini_3.5_Flash]] 真香

[[3-资源 Resources/AI Digest wiki/公司/公司_FirstMark_Capital]] VC、MAD Podcast 主理人 [[3-资源 Resources/AI Digest wiki/人物/人物_Matt_Turck]] 称 [[3-资源 Resources/AI Digest wiki/模型/模型_Gemini_3.5_Flash]] 是一次*"genuinely impressive"*发布:多模态 MMMU-Pro 83.6%、agentic coding 在 Terminal-Bench 上 76.2%、真实任务 Toolathon 56.5%、Finance Agent 2 拿到 57.9%(他直接来了句*"we are cooked"*),并且在 SWE-Bench、OSWorld 等基准上领先。他也提醒大家这是 benchmark,且不便宜(约 $9/M output tokens)。他的总评:*"Google is cookin' — we are all so spoiled to have the 3 labs compete."* 来源:[原推文](https://x.com/mattturck/status/2056834038946775343)。

[[3-资源 Resources/AI Digest wiki/公司/公司_FirstMark_Capital]] VC and MAD Podcast host [[3-资源 Resources/AI Digest wiki/人物/人物_Matt_Turck]] called [[3-资源 Resources/AI Digest wiki/模型/模型_Gemini_3.5_Flash]] *"genuinely impressive"*: 83.6% on MMMU-Pro for multimodal, 76.2% on Terminal-Bench for agentic coding, 56.5% on Toolathon for real-world tasks, and 57.9% on Finance Agent 2 (his reaction: *"we are cooked"*), with leading scores on SWE-Bench and OSWorld too. He flagged it's "just benchmarks" and not cheap (~$9/M output tokens). His verdict: *"Google is cookin' — we are all so spoiled to have the 3 labs compete."* Source: [tweet](https://x.com/mattturck/status/2056834038946775343). #ai/models

### [[3-资源 Resources/AI Digest wiki/公司/公司_FPV_Ventures]] [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]]:从 assistant 到自主 worker 的"diffusion 时代"

[[3-资源 Resources/AI Digest wiki/公司/公司_FPV_Ventures]] 合伙人 [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] 写了条结构挺完整的观察:他认为哪怕在 Bay Area 这种"AI-pilled"的圈子里,大多数人都还没真正定价 *assistant → coworker → autonomous worker* 这条曲线。他承认"autonomy 现在还跑不通",但举了三个加速因子:(a) 各 lab 在拼命收集 long-horizon RL 环境里的任务数据;(b) 各类 model harness(比如他点名的 `/goal`、Droid Missions)能撑越来越长的任务;(c) 模型对自己错误的递归纠正能力。他把这个阶段叫做 AI 的*"diffusion era"*(不是 diffusion model 那种),也就是要把模型扩散进所有工作流——他称之为"the last mile of the last mile",大概会跑十到二十年。来源:[原推文](https://x.com/nikunj/status/2056865808832397344)。

[[3-资源 Resources/AI Digest wiki/公司/公司_FPV_Ventures]] partner [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] argued that even the AI-pilled Bay Area crowd has under-priced the shift *assistant → coworker → autonomous worker*. He acknowledged "autonomy truly doesn't work yet" but pointed to three accelerants: (a) labs collecting long-horizon task data in RL environments, (b) model harnesses (he named `/goal` and Droid Missions) enabling longer agent runs, and (c) models' improving recursive self-correction. He framed this as AI's *"diffusion era"* (not diffusion models) — models need to diffuse into everything they do, which he calls "the last mile of the last mile" over the next 10–20 years. Source: [tweet](https://x.com/nikunj/status/2056865808832397344). #ai/agents

### [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Sam_Altman]]:给 YC 在营批次每家 $2M 的 token

[[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Sam_Altman]] 发了一组三连推。核心新闻:OpenAI 给目前 [[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] 在营批次每一家创业公司直接投 $2M 的 token,明确目标就是支持*"[[3-资源 Resources/AI Digest wiki/概念/概念_Tokenmaxxing]] startups"*——既看它们怎么内部消化 token,也看它们能用 token 堆出什么产品。再往前一条解释了背景:客户越来越多要求 capacity 上的"确定性",*"as models get better, we expect that the world will be capacity-constrained for some time"*,所以 OpenAI 推出 1–3 年的 token 承诺型折扣,双向锁产能。这个 YC 计划会持续到当前额度用完(他特意说会保留足够容量给 ChatGPT、Codex 等),未来还会再开放。来源:[YC $2M tokens](https://x.com/sama/status/2056933166875857290) · [1-3 年承诺](https://x.com/sama/status/2056827105401614656) · [配额说明](https://x.com/sama/status/2056834734915977382)。

[[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Sam_Altman]] dropped a three-tweet thread. Headline: OpenAI is investing $2M in tokens into every startup in the current [[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] batch — explicitly to fuel *"[[3-资源 Resources/AI Digest wiki/概念/概念_Tokenmaxxing]] startups,"* both in how they work internally and what they can build. Context from earlier: customers are demanding capacity certainty, and *"as models get better, we expect that the world will be capacity-constrained for some time,"* so OpenAI is selling discounted tokens on 1–3 year commits as a planning win-win. The YC program runs until the current allocation sells out (he stressed they'll leave enough capacity for ChatGPT, Codex, etc.) and will be offered again in the future. Sources: [YC $2M](https://x.com/sama/status/2056933166875857290) · [1-3 year commits](https://x.com/sama/status/2056827105401614656) · [allocation note](https://x.com/sama/status/2056834734915977382). #ai/enterprise

### [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 的 Claude 账号:Problem Solvers 系列 + 自托管 sandbox

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 官方 Claude 账号上线了新系列 *The Problem Solvers*,专门拍那些在用 Claude 解决硬问题的创业者。第一集是 [[3-资源 Resources/AI Digest wiki/人物/人物_Scott_Wu]],他在 [[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]] 做 [[3-资源 Resources/AI Digest wiki/产品/产品_Devin]](一个基于 Claude 的 AI 软件工程师),目标是把工程团队的开发速度提升 10 倍。同时该账号还推了 Claude Platform 上 self-hosted sandbox 公测和 [[3-资源 Resources/AI Digest wiki/产品/产品_MCP_Tunnels]] 内测申请入口。来源:[The Problem Solvers 系列](https://x.com/claudeai/status/2056805730359931007) · [Scott Wu / Devin 专题](https://x.com/claudeai/status/2056805728774402428) · [self-hosted sandboxes + MCP tunnels](https://x.com/claudeai/status/2056645493493575681)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]'s Claude account launched a new series called *The Problem Solvers* featuring founders tackling hard problems with Claude. The first episode is [[3-资源 Resources/AI Digest wiki/人物/人物_Scott_Wu]] of [[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]], the team behind [[3-资源 Resources/AI Digest wiki/产品/产品_Devin]] (an AI software engineer built on Claude), whose goal is to make building software 10× faster for every engineering team. The account also pointed people to self-hosted sandboxes (now public beta) and access requests for [[3-资源 Resources/AI Digest wiki/产品/产品_MCP_Tunnels]] on the Claude Platform. Sources: [Problem Solvers series](https://x.com/claudeai/status/2056805730359931007) · [Scott Wu / Devin episode](https://x.com/claudeai/status/2056805728774402428) · [self-hosted sandboxes + MCP tunnels](https://x.com/claudeai/status/2056645493493575681). #ai/agents

## Official Blogs

### Anthropic Engineering:Scaling Managed Agents — 把"大脑"和"双手"解耦

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] Engineering 发了一篇关于 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 架构演进的长文,核心观点是把 agent 拆成三个互相独立的接口:**session**(append-only 的事件日志)、**harness**(调用 Claude、把工具调用路由到对应基础设施的循环)、**sandbox**(Claude 跑代码、改文件的执行环境)。一开始他们把三者塞在同一个容器里,结果出现了经典的"pets vs cattle"问题——容器变成需要手工照料的"宠物":挂了 session 就丢了、卡了只能 SSH 进去 debug,但容器里又混着用户数据,实际无从调试。

> [!quote]
> "harnesses encode assumptions about what Claude can't do on its own. However, those assumptions need to be frequently questioned because they can go stale as models improve."

他们举了一个具体例子:之前为了应对 [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Sonnet_4.5]] 的*"context anxiety"*(快碰到 context 上限时会草草收尾),在 harness 里加了 context reset,但同样的 harness 跑 [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.5]] 时这个问题已经不存在,reset 变成了 dead weight。重构后,harness 把容器当成普通工具调,挂了就当 tool error 抛给 Claude;harness 自己也无状态,挂掉重启用 `wake(sessionId)` + `getSession(id)` 接回事件流。安全侧的核心动作是把 credentials 从 sandbox 里挪出去:git 用 repo 的 access token 在初始化时 clone,然后把 token 从环境里清掉;自定义工具走 MCP 加保险库存储 OAuth token,让 Claude 永远碰不到原始凭证。来源:[Anthropic Engineering](https://www.anthropic.com/engineering/managed-agents)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] Engineering published a deep dive on the [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] architecture, arguing that an agent should be virtualized into three interfaces: **session** (the append-only log of events), **harness** (the loop that calls Claude and routes tool calls), and **sandbox** (where Claude runs code and edits files). Their first design put all three in one container — which became a classic "pets vs cattle" problem: a crashed container lost the session, a stuck container had to be hand-nursed, and because user data lived alongside the harness they essentially couldn't debug it.

> [!quote]
> "harnesses encode assumptions about what Claude can't do on its own. However, those assumptions need to be frequently questioned because they can go stale as models improve."

They give a concrete example: a context-reset they had added to handle [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Sonnet_4.5]]'s *"context anxiety"* (wrapping up prematurely as context filled) became dead weight on [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.5]] where the behavior had vanished. The refactor: the harness now calls the container like any other tool (`execute(name, input) → string`); a dead container is caught as a tool-call error and handed back to Claude; the harness itself is cattle too — on crash, `wake(sessionId)` + `getSession(id)` resumes from the event log. On security, credentials were moved out of the sandbox: Git access tokens are used at init to clone, then removed; custom tools use MCP with OAuth tokens in a vault, so Claude never holds raw credentials. Source: [Anthropic Engineering](https://www.anthropic.com/engineering/managed-agents). #ai/agents #ai/infra

### Claude Blog:Managed Agents 新增自托管 sandbox 与 [[3-资源 Resources/AI Digest wiki/产品/产品_MCP_Tunnels]]

配套博客宣布从今天起,[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 可以跑在用户自己掌控的 sandbox 里,并连接到企业私网的 MCP 服务器。orchestration、context 管理、错误恢复留在 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 这边,工具执行下沉到企业自己的边界内——文件、仓库、网络策略都不出网。Sandbox 支持的托管方包括 [[3-资源 Resources/AI Digest wiki/公司/公司_Cloudflare]](microVM + 轻量 isolates,零信任注入 secrets,可控 egress)、[[3-资源 Resources/AI Digest wiki/公司/公司_Daytona]](长时运行、可暂停可恢复的完整可组合计算机)、[[3-资源 Resources/AI Digest wiki/公司/公司_Modal]](亚秒级冷启动、支持百万级并发 sandbox、按需 CPU/GPU)、[[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]]([[3-资源 Resources/AI Digest wiki/产品/产品_Vercel_Sandbox]] 在网络边界注入凭证,从不进入 sandbox)。客户案例点名 Amplitude(Design Agent,基于 Cloudflare)、Clay 的 Sculptor(GTM agent,基于 Daytona)、Rogo(金融分析 agent,基于 Vercel Sandbox)。MCP tunnels 让 agent 通过单一出站连接接到企业内网 MCP server,不开任何入站端口、端到端加密,可在 Managed Agents 和 Messages API 中使用,目前在 research preview 阶段。来源:[Claude Blog](https://claude.com/blog/claude-managed-agents-updates)。

The companion Claude blog announces that starting today, [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] can run in a sandbox the customer controls and connect to private MCP servers. Orchestration, context management, and error recovery stay on [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]'s side; tool execution moves into the customer's perimeter — files, repos, network policies, and audit logging stay in place. Supported sandbox providers include [[3-资源 Resources/AI Digest wiki/公司/公司_Cloudflare]] (microVMs + lighter isolates, zero-trust secret injection, controllable egress), [[3-资源 Resources/AI Digest wiki/公司/公司_Daytona]] (long-running stateful "composable computers," pausable/resumable with full state preserved), [[3-资源 Resources/AI Digest wiki/公司/公司_Modal]] (sub-second startup on any image, scales to hundreds of thousands of concurrent sandboxes, on-demand CPU/GPU), and [[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]] ([[3-资源 Resources/AI Digest wiki/产品/产品_Vercel_Sandbox]] injects credentials at the network boundary so they never enter the sandbox). Named customer builds: Amplitude's Design Agent (Cloudflare), Clay's Sculptor GTM-engineering agent (Daytona), and Rogo's institutional-finance analyst agent (Vercel). [[3-资源 Resources/AI Digest wiki/产品/产品_MCP_Tunnels]] lets agents reach internal MCP servers via a single outbound connection — no inbound firewall rules, no public endpoints, traffic encrypted end to end; available in Managed Agents and the Messages API, currently in research preview. Source: [Claude Blog](https://claude.com/blog/claude-managed-agents-updates). #ai/agents #ai/enterprise

## Podcasts

### [[3-资源 Resources/AI Digest wiki/人物/人物_Jake_Stauch]] on Training Data:重建 AI 时代的 IT

> [!tldr] The Takeaway
> 应用层公司在 AI 时代的护城河,不是更聪明的模型,而是"边界"——权限、审批、审计、API scope——让大模型可以在企业环境里放开手脚,同时让 IT 安心。

[[3-资源 Resources/AI Digest wiki/公司/公司_Serval]] 创始人兼 CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Jake_Stauch]] 上了红杉的 Training Data 播客。Serval 想做的是"AI 原生 ServiceNow":把"workflow on top of database"这个老抽象保留下来,但 workflow 和数据更新都用 AI 生成,自然语言描述完之后系统当场吐出可运行代码,从"几周到几个月"压到"几乎为零"。他对应用层 vs 基础模型这场旷日持久的辩论有自己一套答案:

> [!quote]
> "The product is the boundaries. The product is the controls. The product is actually what limits the capabilities of the model."

所以 Serval 的架构是两个 agent:一个 admin agent 帮 IT 把工具/技能/审批配置出来,另一个 helpdesk agent 给终端用户用,但后者只能调用前者授权过的工具。他的反主流观点也很具体——*"There's this big gap emerging between who wants autonomy and who wants control of these agents."* 员工想要完全自主的 cloud agent,公司不想要,这条裂痕跟当年 iPhone 撞 BlackBerry 时的 Shadow IT 一模一样。他对小公司怎么活在巨头脚下的回答同样不绕弯:*"Anthropic has added more ARR than ServiceNow has in the past twenty years"*——巨头有限的注意力本来就不会瞄准 ITSM,startup 用专注和客户洞察就能赢。组织层面他主张"fewer, better":没有 SE、没有 SDR、所有产品方向都"假设这个岗位不需要存在",AI 拿"first right of refusal";产品要做的也不再是用二十年的软件,*"I'm going build software that hopefully will last six months, and then I might have to rebuild it."* 来源:[YouTube](https://www.youtube.com/watch?v=j7ypvRUFY7M)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Serval]] founder/CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Jake_Stauch]] appeared on Sequoia's Training Data podcast. Serval is building "AI-native ServiceNow" — keeping the old "workflows on top of databases" abstraction but letting AI generate both the workflows and the data updates from natural-language descriptions, collapsing setup from weeks-to-months to near-zero. On the long-running application-layer-vs-foundation-models debate, his answer is sharp:

> [!quote]
> "The product is the boundaries. The product is the controls. The product is actually what limits the capabilities of the model."

That belief drives a two-agent architecture: an admin agent helps IT configure tools/skills/approvals; an end-user helpdesk agent can only call the tools the admin signed off on. His contrarian take is precise — *"There's this big gap emerging between who wants autonomy and who wants control of these agents."* Employees want fully autonomous cloud agents; the organization doesn't, and the resulting tension echoes the iPhone-vs-BlackBerry Shadow IT moment. On surviving alongside the labs, he was blunt: *"Anthropic has added more ARR than ServiceNow has in the past twenty years"* — labs simply don't have the focus to chase ITSM, and a startup wins with concentrated customer insight. Organizationally he preaches "fewer, better": no SEs, no SDRs, every role gets a "does this even need to exist?" interrogation with AI getting the right of first refusal. And the product mindset is short-horizon: *"I'm going build software that hopefully will last six months, and then I might have to rebuild it."* Source: [YouTube](https://www.youtube.com/watch?v=j7ypvRUFY7M). #ai/enterprise #ai/agents

---

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

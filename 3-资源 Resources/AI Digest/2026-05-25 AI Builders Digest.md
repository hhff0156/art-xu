---
date: 2026-05-25
type: ai-digest
sources:
  - podcast
  - x
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-24T23:06:58.008Z
placeholder_links: true
---
AI Builders Digest — 2026-05-25

## X / Twitter

### [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] (Box CEO) on tasks vs. jobs

[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] pushes back on the popular framing that AI agents will eliminate jobs, arguing the industry keeps confusing *tasks* with *jobs*. His view: once you automate one task inside a job, the job almost always expands to cover more of those tasks, higher-quality versions of them, or adjacent work that hasn't been automated yet, so the role ends up more valuable to a wider audience. He sees this playing out in coding, legal, sales and marketing, where small businesses can suddenly take on enterprise-scale software projects and will hire to do so. #ai/agents #ai/economics

https://x.com/levie/status/2058223867815227756

[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] 的 CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] 反驳了"AI agent 会让 job 消失"这种主流叙事,他认为大家一直在把 task 和 job 混为一谈。他的观点是:当 AI 自动化掉一个 job 里的某个 task,这个 job 几乎总会扩张去覆盖更多 task,把现有 task 做得更高质量,或者去做那些还没被自动化的相邻工作,因此岗位反而会对更多受众变得更有价值。他认为这套逻辑会同时发生在 coding、法务、销售、市场:小公司终于可以承接以前只有大公司才能做的大型软件项目,也会因此招人去做。

https://x.com/levie/status/2058223867815227756

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Guillermo_Rauch]] (Vercel CEO) on Codex catching Claude Code

[[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Guillermo_Rauch]] processed 1,400 replies to his "what have you built with AI" thread and reports a notable shift. By his count of agent mentions, [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] is closing the gap with [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]: "[[产品_Codex]]" now gets more mentions than "[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]" as the agent of choice. By raw *model* mentions, however, Anthropic still leads. The result is a useful snapshot of which agents builders actually reach for in 2026, distinct from which underlying model those agents end up calling. #ai/agents #ai/coding

https://x.com/rauchg/status/2058353051073970416

[[3-资源 Resources/AI Digest wiki/公司/公司_Vercel]] 的 CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Guillermo_Rauch]] 把自己那条"晒一晒你用 AI 做的东西"帖子下的 1,400 条回复全部跑了一遍,得到一个明显的变化。从 agent 提及次数看,[[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] 正在追赶 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]:作为首选 agent 的 "[[产品_Codex]]" 已经超过了 "[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]"。但只数 *model* 提及量的话,Anthropic 仍然领先。这是一份有用的快照,反映 2026 年 builder 实际选择哪种 agent,而这跟他们最终调用的底层 model 是两回事。

https://x.com/rauchg/status/2058353051073970416

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] (YC CEO) on GBrain evals and personal fine-tuning

[[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] dropped a new eval set for [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]], claiming SOTA results on reranking and embedding across cost, speed and retrieval success. By his numbers, GBrain beats [[产品_MemPalace]] by 1% on LongMemEval and beats standard Vector [[概念_RAG]] by 38%. Separately, he reported fine-tuning his own [[模型_Qwen3.5-397B]] in a couple of hours on [[公司_Thinking_Machines]]' platform, and is bullish that fast, usable multimodal fine-tuning is the unlock for "mind-blowing personal AI". #ai/rag #ai/fine-tuning

https://x.com/garrytan/status/2058448209027141709
https://x.com/garrytan/status/2058378310254793013

[[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] 的 CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] 发布了 [[3-资源 Resources/AI Digest wiki/产品/产品_GBrain]] 的新 eval,声称在 reranking 和 embedding 上做到了 SOTA,综合考虑成本、速度和召回。按他给的数字:在 LongMemEval 上 GBrain 比 [[产品_MemPalace]] 高 1%,比标准 Vector [[概念_RAG]] 高 38%。另外他在 [[公司_Thinking_Machines]] 的平台上花了几个小时,fine-tune 出了自己的 [[模型_Qwen3.5-397B]],并认为"足够快、足够好用的多模态 fine-tuning"才是真正让"惊艳级个人 AI"能跑起来的关键。

https://x.com/garrytan/status/2058448209027141709
https://x.com/garrytan/status/2058378310254793013

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] on Codex as a long-running refactor partner

[[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] shipped a personal GitHub dashboard that surfaces your repos, open issues and PRs, last released version, and commits since that release in a single view. A small but telling signal of how quickly solo developers are now shipping "I always wanted this" tools. He also shared a concrete workflow tip: tell [[产品_Codex]] to maintain a scratch-log while it works on bigger refactors, recording decisions, tradeoffs and review fixes, so afterwards you can audit what the agent actually did and where your original spec was under-specified. #ai/agents #ai/coding

https://x.com/steipete/status/2058381186884411473
https://x.com/steipete/status/2058308112134635528

[[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Steinberger]] 上线了一个自己写的 GitHub 仪表盘,一个视图就能看到自己的 repo、未关闭的 issue 和 PR、上次 release 的版本号,以及距离上次 release 之后又有多少 commit。这种"我一直想要一个这样的工具"被独立开发者随手做出来,本身就反映了当下 builder 的节奏。他还分享了一个具体技巧:让 [[产品_Codex]] 在做较大 refactor 时维护一份 scratch-log,把它的决策、取舍以及对 review 的修复都写下来,事后就可以回过头审查 agent 究竟做了什么,以及自己最初的需求又在哪些地方没说清楚。

https://x.com/steipete/status/2058381186884411473
https://x.com/steipete/status/2058308112134635528

---

### [[人物_Thariq]] (Anthropic, Claude Code) on the "please save me money" prompt

[[人物_Thariq]], who works on [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] at [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]], shared a small but practical workflow he keeps rediscovering: literally pointing an agent at a legacy codebase and running a "please save me money" prompt actually works. His own example was a set of leftover services for an old startup he never had time to audit for cost. Exactly the kind of janitorial cleanup that gets postponed indefinitely until an agent makes it cheap enough to actually do. #ai/agents #ai/coding

https://x.com/trq212/status/2058380417716125966
https://x.com/trq212/status/2058377974882210096

[[人物_Thariq]] 在 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 做 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]。他分享了一个朴素但很实用的工作流:把 agent 直接对准一份遗留代码,跑一句 "please save me money" 的 prompt,真的会有效果。他自己的例子是早期创业留下来的一堆 service,一直没时间做成本审计。正是这种平时一拖再拖的"清洁工"工作,被 agent 做便宜之后才真正有人去做。

https://x.com/trq212/status/2058380417716125966
https://x.com/trq212/status/2058377974882210096

---

### [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] (FPV Ventures) on narratives beating the slop

[[3-资源 Resources/AI Digest wiki/公司/公司_FPV_Ventures]] partner [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] resurfaced a piece he wrote almost a year ago, arguing that B2B companies are finally waking up to how much narrative and "vibes" matter as a differentiator. His framing: in a market drowning in AI-generated slop, taste and story are what let a B2B product stand out, and the companies that don't invest there lose another year of compounding distribution. #ai/products #ai/branding

https://x.com/nikunj/status/2058203594672021769

[[3-资源 Resources/AI Digest wiki/公司/公司_FPV_Ventures]] 的合伙人 [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] 翻出了一年前写的一篇文章,核心观点是:B2B 公司终于开始意识到 narrative 和 "vibes" 对差异化的重要性。他的判断是,在一个被 AI 生成内容(slop)淹没的市场里,品味和叙事才是 B2B 产品脱颖而出的关键;不在这上面投入的公司,会再损失一年复利式的渠道积累。

https://x.com/nikunj/status/2058203594672021769

---

### [[人物_Aditya_Agarwal]] (South Park Commons) on the six-month gap

[[公司_South_Park_Commons]] general partner [[人物_Aditya_Agarwal]] zooms out on the pace of change. Six months ago, in November 2025, the dominant way to use AI was still "mostly just chat with LLMs and be so happy about it." By May 2026, his claim is that LLMs have now produced more code than humans have written over all of recorded time. Whether or not the exact number holds up under scrutiny, the framing captures how compressed the chat-to-agent transition has been. #ai/agents #ai/economics

https://x.com/adityaag/status/2058233900464238801

[[公司_South_Park_Commons]] 的 GP [[人物_Aditya_Agarwal]] 拉远视角谈节奏变化。六个月前,也就是 2025 年 11 月,主流的 AI 用法还是"主要就是跟 LLM 聊天,然后觉得这就已经很神奇了"。而到了 2026 年 5 月,他的说法是 LLM 产出的代码量已经超过了人类历史上写过的所有代码总和。具体数字是否经得起推敲不是重点,重要的是这个表述直观体现了从 "chat" 到 "agent" 这次转型有多短。

https://x.com/adityaag/status/2058233900464238801

---

## Podcasts

### [[人物_Andrew_Feldman]] on No Priors: The Story Behind [[公司_Cerebras]]' $63B IPO ([原视频](https://www.youtube.com/watch?v=jeop9wfb9jU))

> [!tldr] The Takeaway
> The payoff curve for a contrarian hardware bet is brutally non-linear: [[公司_Cerebras]] spent a decade selling tens of "blisteringly fast" wafer-scale chips that nobody cared about, and then in roughly eighteen months turned that same product into a deal "north of $20 billion" with [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]], an [[公司_AWS]] data-center partnership, and a public-market valuation around $60B once inference speed actually mattered.

[[人物_Andrew_Feldman]], cofounder and CEO of [[公司_Cerebras]], built a chip the size of a dinner plate: 46,000 square millimeters of wafer-scale silicon, while everyone else was shipping "postage stamp"-sized GPUs. The bet, made back when AI was still about telling cats from chairs, was that a fundamentally new workload would require a fundamentally new architecture, not a derivative of [[公司_NVIDIA]]'s. Cerebras was 15 to 20x faster than GPUs from the start, but for the first three generations almost nobody bought it: roughly a dozen units in gen one, around 300 in gen two, tens of thousands today.

What changed wasn't the chip; it was the world catching up. Once people started using AI every day in real work in 2025, slow inference became as commercially dead as dial-up internet. "How big is the market for slow search? It's zero." That demand inflection turned a years-long sovereign partnership with [[公司_G42]] into the bridge that got Cerebras across the classic hardware chasm. A term sheet with [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] was signed the night before Thanksgiving, and a master agreement was in place four and a half weeks later for a deal north of $20 billion.

Feldman is unsentimental about why most large companies eventually stall:

> [!quote]
> "We would much rather fail in pursuit of the extraordinary than succeed in the ordinary."

He is equally direct about AI inside his own 800-person company. Monthly token spend for engineering went from under $1k to roughly $25–30k in about eight months, but the gain is not evenly distributed. A small subset of engineers have rewired their work around "governing eight or ten agents seven by 24," including a dedicated QA agent and explicit handling of where coding models go wrong, and have gone from 10x to 100x. Everyone else, himself included, is "limping along," trying to map agents onto the actual shape of CEO, CFO and marketing work.

Looking forward, Feldman thinks the speed unlock matters precisely because it does not make existing business models incrementally better. "Netflix used to deliver DVDs… and when the Internet got fast, they became a movie studio." Fast AI replaces the obvious things first (coding, design, SaaS tools), but the real productivity jump comes from reorganizing work around it. #ai/infrastructure #ai/inference #ai/hardware

https://www.youtube.com/watch?v=jeop9wfb9jU

[[人物_Andrew_Feldman]] 是 [[公司_Cerebras]] 的联合创始人兼 CEO。在所有人都在做"邮票大小"GPU 的时候,他选择做一块"晚餐盘大小"的芯片:46,000 平方毫米的晶圆级硅片。他在 AI 还在区分"猫和椅子"的年代就下注:一个根本不同的工作负载需要一个根本不同的架构,而不是对 [[公司_NVIDIA]] 架构做小修小补。Cerebras 从一开始就比 GPU 快 15 到 20 倍,但前三代几乎没人买:第一代大约 12 台,第二代 300 台左右,如今才进入数万台量级。

发生变化的不是芯片,而是世界终于追了上来。2025 年大家开始把 AI 真正用在每天的工作里,"slow inference" 就跟拨号上网一样,在商业上死掉了。"slow search 的市场有多大?是零。"这一波需求拐点之前,Cerebras 跟主权基金 [[公司_G42]] 那段长达数年的合作,正好成了它跨过经典硬件"鸿沟"的桥。和 [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] 的 term sheet 在感恩节前一晚签下,四周半之后就敲定了金额超过 200 亿美元的 master agreement。

谈到大公司为什么走着走着就停了,Feldman 不留情面:

> [!quote]
> "We would much rather fail in pursuit of the extraordinary than succeed in the ordinary."(我们宁愿在追求非凡的路上失败,也不愿在平庸里成功。)

他对自家 800 人公司里的 AI 使用也讲得很直白。工程团队的月度 token 花费,在大约八个月里从不到 1,000 美元涨到 25,000 到 30,000 美元左右,但收益分布并不均匀。一小部分工程师已经把工作方式改成"同时 governing 八到十个 agent,7 × 24 不停",其中包括一个专门的 QA agent,并显式处理 coding model 容易出错的地方,这些人从 10x 直接跳到了 100x。剩下的人,包括他自己在内,还在 "limping along",试着把 agent 套到 CEO、CFO、市场这些岗位的真实形态上。

往前看,Feldman 认为速度真正重要的地方,正是因为它不是把现有商业模式做得"稍微好一点"。"Netflix 以前是寄 DVD 的……等到互联网变快,它就变成了一家电影公司。"Fast AI 先替代那些显而易见的部分(coding、design、SaaS 工具),但真正的生产力跃迁,要等到工作方式围绕它被重新组织之后才会到来。

https://www.youtube.com/watch?v=jeop9wfb9jU

---

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

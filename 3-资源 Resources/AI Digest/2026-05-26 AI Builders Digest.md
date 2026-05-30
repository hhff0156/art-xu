---
date: 2026-05-26
type: ai-digest
sources:
  - podcast
  - x
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-25T23:08:08.594Z
placeholder_links: true
---
# AI Builders Digest — 2026-05-26

> [!info] 今日观察
> 今天的主线是「CEO 与 AI 的距离感」:[[人物_Aaron_Levie]] 和 [[人物_Madhu_Guru]] 几乎在同一天指出,高管离 last-mile 工作太远 → 看到 happy-path demo 就以为搞定 → 发布粗暴 AI mandate → 两年没进展。与此同时,[[人物_Yann_LeCun]] 在 Unsupervised Learning 长访谈中再次正面挑战 LLM 范式,宣布 [[公司_AMI_Labs]] 和 [[产品_Tapestry]] 双线作战。

## X / Twitter

### [[人物_Aaron_Levie]] on CEO AI Psychosis ([原推](https://x.com/levie/status/2058582370253701432)) #ai/agents #ai/enterprise

[[公司_Box]] CEO [[人物_Aaron_Levie]] argues CEOs are uniquely prone to "AI psychosis" because they sit too far from the last-mile work that actually generates value with AI. When executives play with AI personally, they see the happy-path demo (a prototype app, a generated contract) and miss the 10–20 downstream steps required to make agents sustainable in production — reviewing generated code before it ships, verifying contract terms before they go to counterparties, wiring in past data. His prescription: CEOs should use AI *a ton* so they come out with appreciation for both the upside and the real work involved.

> [!quote]
> "CEOs are uniquely prone to AI psychosis because they're sufficiently distant from the last mile of work that still has to happen to generate most value with AI."

[[公司_Box]] CEO [[人物_Aaron_Levie]] 提出 CEO 群体特别容易陷入「AI 幻觉」(AI psychosis),原因是他们离真正产生价值的「最后一公里」工作太远。当高管自己玩 AI 时,看到的是顺风顺水的 demo(一个原型 app、一份生成出来的合同),却忽略了让 agent 在生产环境真正跑通所需的后续十几二十步——上线前 review 生成的代码、把合同条款逐条核对再发给对方、把过往的合同数据接入新流程。他给出的处方:CEO 应该「大量」使用 AI,亲身体会上限和落地代价两件事。

> [!quote]
> "CEO 之所以特别容易出现 AI 幻觉,是因为他们离真正产生价值的最后一公里工作太远。"

---

### [[人物_Madhu_Guru]] on Performative AI Mandates ([原推](https://x.com/realmadhuguru/status/2058591611245011157)) #ai/enterprise

[[公司_Google]] Gemini / Veo / Nano Banana product lead [[人物_Madhu_Guru]] makes a parallel point: CEOs feel AI FOMO but have practiced arms-length leadership for years, so they lack the muscle to get hands-on. They issue sweeping, imprecise AI mandates; employees respond with performative low-effort demos to satisfy the coarse goals; two years pass with no real progress while a hands-on startup eats their lunch.

[[公司_Google]] Gemini / Veo / Nano Banana 的产品负责人 [[人物_Madhu_Guru]] 给出一个并行的判断:CEO 感受到 AI FOMO,但多年的 arms-length 领导风格让他们缺乏亲自上手的能力。结果就是发一堆笼统模糊的 AI mandate,员工为了满足这些粗糙目标交付一些表演性质的低质 demo,两年过去毫无实质进展,而一家亲自动手的 startup 已经在颠覆他们。

---

### [[人物_Thariq]] on Distilling Legacy Codebases ([thread part 1](https://x.com/trq212/status/2058576195000660319) · [part 2](https://x.com/trq212/status/2058576196481200223)) #ai/codegen

[[公司_Anthropic]] [[产品_Claude_Code]] engineer [[人物_Thariq]] takes a contrarian read on the recent Bun rewrite story: the real value isn't the rewrite itself, it's that legacy codebases will become extremely valuable substrates for *distilling* code into new forms — every game cross-platform, all legacy software on the web, no more COBOL. He concedes today's models aren't quite there yet (Bun is unusually verifiable, with strong test coverage), but he expects they'll get there.

[[公司_Anthropic]] [[产品_Claude_Code]] 工程师 [[人物_Thariq]] 对最近的 Bun 重写事件给出一个反共识解读:真正的价值不在重写本身,而在于老代码库未来会成为极有价值的素材,用来把代码「蒸馏」成新形态——让每款游戏都跨平台、把所有遗留软件搬到 web、彻底淘汰 COBOL。他承认现在的模型还做不到这一点(Bun 之所以能成,是因为它特别容易验证、测试覆盖率极高),但他认为模型迟早能做到。

---

### [[人物_Peter_Yang]] on Solo-Founder + AI Agent Workflow ([原推](https://x.com/petergyang/status/2058555226479866312)) #ai/agents #ai/products

[[公司_Roblox]] product lead [[人物_Peter_Yang]] shares a new podcast with Ryan Carson, who raised a $2M seed round and is deliberately not hiring for a while. Carson uses [[产品_OpenClaw]] as an AI chief of staff (email triage, meeting booking, sales outreach) and [[产品_Codex]] + [[产品_Devin]] as an AI engineering team to ship features while he sleeps. His mental model: treat the agent like a real employee — give it an email address, calendar access, GitHub account — and invest heavily upfront in [[概念_Skills]] and documentation, because that's what unlocks the work of 10 people. He also recommends paying a designer upfront to set up the brand and design system, then letting AI generate on-brand assets from there.

> [!quote]
> "We used to say build the MVP. Now you should build the system that builds the MVP first."

[[公司_Roblox]] 产品负责人 [[人物_Peter_Yang]] 发布新一期 podcast,嘉宾是 Ryan Carson——他融了 $2M seed 后刻意暂不招人。Carson 用 [[产品_OpenClaw]] 作为 AI chief of staff(处理邮件、安排会议、做销售外联),并用 [[产品_Codex]] + [[产品_Devin]] 作为 AI 工程团队在他睡觉时持续交付功能。他的核心心智模型:把 agent 当成真正的员工来对待——给它独立邮箱、日历、GitHub 账号——并把大量时间花在前期搭建 [[概念_Skills]] 和文档上,因为这才是解锁「一个人干十个人活」的关键。他还建议:前期花钱请一位设计师搭好品牌和 design system,之后就可以让 AI 持续生成符合品牌调性的素材。

> [!quote]
> "以前我们说 'build the MVP'。现在你应该先 build 那个能 build MVP 的系统。"

---

### [[人物_Nikunj_Kothari]] on Reverse-Engineering APIs with [[产品_Claude_Code]] ([原推](https://x.com/nikunj/status/2058783316753686558)) #ai/agents #ai/codegen

[[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] shares a workflow he's been hooked on: point [[产品_Claude_Code]] at `browser_harness` (by [[产品_Browser_Use]]) or vanilla Playwright, sniff network requests while clicking through a target site, and let Claude reverse-engineer the underlying API structure, auth (usually cookie-based), and rate limits. He uses this for side projects, monitoring, and intelligence gathering. His forward-looking take: as agents proliferate, every website will need a headless mode, agents will need a way to pay sites programmatically, and the ecosystem will need a `tools.txt` convention (analogous to `llms.txt`) so agents can discover available tools.

[[公司_FPV_Ventures]] 合伙人 [[人物_Nikunj_Kothari]] 分享了一个他最近沉迷的工作流:让 [[产品_Claude_Code]] 调用 `browser_harness`([[产品_Browser_Use]] 出品)或原生 Playwright,在他点击网页时抓取 network 请求,然后让 Claude 反向解析出底层 API 的结构、鉴权方式(通常是 cookie)和限频规则。他用这套做 side project、监控站点、收集情报。他的前瞻判断:随着 agent 普及,每个网站都需要 headless 模式,agent 需要能 programmatically 向网站付费,生态也会需要一个类似 `llms.txt` 的 `tools.txt` 约定,让 agent 自行发现可用工具。

---

### [[人物_Matt_Turck]] highlights [[公司_OpenAI]]'s [[人物_Yann_Dubois]] on AGI ([原推](https://x.com/mattturck/status/2058659995311358332)) #ai/agi #ai/harness

[[公司_FirstMark_Capital]] VC and MAD Podcast host [[人物_Matt_Turck]] surfaces a bold claim from [[公司_OpenAI]]'s [[人物_Yann_Dubois]]: if today's models were frozen and effort instead went into harness design (and ideally into training models *with* a great harness in mind), people "would really feel the AGI in every single domain." It's a pointed counter to the narrative that AGI requires fundamentally new model capabilities — in this view, the bottleneck is harness design and tool integration, not raw model intelligence.

[[公司_FirstMark_Capital]] VC、MAD Podcast 主持人 [[人物_Matt_Turck]] 转出 [[公司_OpenAI]] 的 [[人物_Yann_Dubois]] 一个大胆判断:如果今天的模型被冻结,把精力转去做一套优秀的 harness(并理想地以这套 harness 为前提去训练模型),人们「会在每一个领域都真切感受到 AGI」。这是对「AGI 必须靠新一代模型能力」叙事的正面反击——在他的视角里,真正的瓶颈是 harness 设计和工具集成,而不是模型本身的智能。

---

### [[人物_Zara_Zhang]] on Manager → IC, and [[公司_OpenAI]] Going Open ([原推 1](https://x.com/zarazhangrui/status/2058640897236140034) · [原推 2](https://x.com/zarazhangrui/status/2058604604422815832)) #ai/careers

Builder [[人物_Zara_Zhang]] reports an engineering manager friend who voluntarily transitioned back to IC and has never been happier — she can finally build with her hands again. A small data point in a larger pattern: as AI raises the leverage of individual builders, the management track is losing some of its pull. Separately, she notes [[公司_OpenAI]] becoming more open, having recently realized that [[产品_Codex]] is now open source.

Builder [[人物_Zara_Zhang]] 提到一位朋友是 engineering manager,最近主动转回 IC,反而前所未有地开心——她终于又可以亲手写东西了。这是一个微小却有代表性的信号:当 AI 抬高了个人 builder 的杠杆,管理通道的吸引力正在变弱。另外她也观察到 [[公司_OpenAI]] 正在变得更开放,她最近才发现 [[产品_Codex]] 现在已经开源。

---

### [[人物_Guillermo_Rauch]] on Brand ([原推](https://x.com/rauchg/status/2058750970998505505)) #brand

[[公司_Vercel]] CEO [[人物_Guillermo_Rauch]] reduces brand strategy to one line:

> [!quote]
> "How do you build a great brand? Build a great product."

[[公司_Vercel]] CEO [[人物_Guillermo_Rauch]] 用一句话讲清品牌策略:

> [!quote]
> "怎么打造一个伟大的品牌?去打造一款伟大的产品。"

## Podcasts

### [[人物_Yann_LeCun]] on Leaving [[公司_Meta]], Breaking the LLM Paradigm, & Why [[人物_Geoffrey_Hinton]] Is Wrong ([[产品_Unsupervised_Learning]] Ep 86 — [Redpoint AI 频道](https://www.youtube.com/@RedpointAI)) #ai/world-models #ai/research

> [!info]
> 注:本期 feed 仅提供了 [[产品_Unsupervised_Learning]] 的频道链接,未附带具体集数 URL。可在频道内搜索「Ep 86 Yann LeCun」定位本期。

**The Takeaway:** LLMs are not a path to human-level intelligence — they can't predict the consequences of their actions, they can't plan in abstract thought space, and the only domains they excel at (math, code) are exactly the domains where language *is* the substrate of reasoning. Everything else needs world models.

[[人物_Yann_LeCun]], Turing Award winner and former Chief AI Scientist at [[公司_Meta]], is launching his next bet: [[公司_AMI_Labs]] (Advanced Machine Intelligence), built around the [[概念_JEPA]] (Joint Embedding Predictive Architecture) he pioneered at [[公司_Meta]] FAIR. He's explicit that "there's nothing wrong with LLMs" for what they do — they're just not a path to human or even animal-level intelligence, because they can't model the high-dimensional, continuous, messy real world. His proposed test: a zero-shot agentic system solving a novel task it was never trained for. Until a model can predict consequences and plan via search in *abstract* thought space (not token space), it'll keep needing more training data per use case and will never be reliable enough to be safely agentic. On his split with [[人物_Geoffrey_Hinton]] and [[人物_Yoshua_Bengio]]: "I didn't change my mind. They changed their mind" — in 2023, when GPT-4 launched. Timeline for "world models becoming obvious": early 2027.

LeCun is also bullish on open source: today's [[公司_OpenAI]] and [[公司_Anthropic]] are tomorrow's Sun Microsystems and HP-UX, destined to be wiped out by the AI equivalent of Linux. He's pushing [[产品_Tapestry]] — a federated foundation-model platform where countries and communities contribute *parameter vectors* (not data) into a global consensus model that anyone can then fine-tune for their language, culture, value system, or political reality. The motivation is sovereignty: most countries that are neither the US nor China don't want their citizens' information diet brainwashed by a model trained in California or Shenzhen.

> [!quote]
> "LLMs are intrinsically unsafe. I don't think they can be made reliable... you can't stop them from hallucinating. And if they are agentic, you cannot guarantee they're not going to take an action that they didn't predict the outcome of."

**核心要点:** LLM 不是通往人类智能的路径——它们无法预测自己行为的后果,无法在抽象思维空间中规划,而它们唯一擅长的领域(数学、代码)恰恰是那些「语言本身就是推理基底」的领域。其他一切都需要 world model。

[[人物_Yann_LeCun]],图灵奖得主、前 [[公司_Meta]] 首席 AI 科学家,正在启动他的下一个押注:[[公司_AMI_Labs]](Advanced Machine Intelligence),围绕他在 [[公司_Meta]] FAIR 时期主导的 [[概念_JEPA]](Joint Embedding Predictive Architecture)架构来做。他明确说「LLM 本身没问题」,作为生产力工具非常好——只是它们不会通向人类甚至动物级别的智能,因为它们无法建模高维、连续、混乱的真实世界。他给出的判定标准:一个 zero-shot 的 agentic 系统,在没被专门训练过的全新任务上能否完成。除非模型能预测自己行动的后果,并能在抽象思维空间(不是 token 空间)中通过 search 来 plan,否则它们就只能靠为每个新场景堆训练数据,永远做不到 agent 真正所需的可靠性。被问到与 [[人物_Geoffrey_Hinton]]、[[人物_Yoshua_Bengio]] 的观点分歧,他的回应是:「不是我变了,是他们变了」——发生在 2023 年 GPT-4 发布之时。他给「world model 成为共识」的时间表:2027 年初。

LeCun 也极度看好开源:今天的 [[公司_OpenAI]] 和 [[公司_Anthropic]],就是明天的 Sun Microsystems 和 HP-UX——注定会被一个 AI 版本的 Linux 扫掉。他正在推 [[产品_Tapestry]]——一个联邦式基础模型平台,各国和社区贡献的不是数据,而是「参数向量」,汇成一个全球共识模型,任何人都可以为自己的语言、文化、价值体系、政治现实去 fine-tune。背后的核心动机是「主权」:大多数既不属于美国也不属于中国的国家,不希望本国公民的信息来源被一个加州或深圳训练出来的模型「洗脑」。

> [!quote]
> "LLM 本质上不安全。我不认为它们能被做成可靠的系统……你阻止不了它们幻觉。而如果它们是 agentic 的,你无法保证它们不会执行一个连自己都没预测过后果的动作。"

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

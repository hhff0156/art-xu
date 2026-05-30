---
date: 2026-05-25
type: ai-content-item
source_type: podcast
people:
  - 人物_Andrew_Feldman
companies:
  - 公司_Cerebras
  - 公司_OpenAI
  - 公司_AWS
  - 公司_NVIDIA
  - 公司_G42
products: []
models: []
concepts: []
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-24T23:06:58.008Z
placeholder_links: true
---
# [[人物_Andrew_Feldman]] on No Priors: The Story Behind [[公司_Cerebras]]' $63B IPO ([原视频](https://www.youtube.com/watch?v=jeop9wfb9jU))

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

## 来源

- 收录于今日 digest: [[2026-05-25 AI Builders Digest]]

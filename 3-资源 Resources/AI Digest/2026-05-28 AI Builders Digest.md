---
date: 2026-05-28
type: ai-digest
sources:
  - podcast
  - x
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-27T23:04:25.918Z
placeholder_links: true
---
# AI Builders Digest — 2026-05-28

> [!tldr]
> 今日重点:[[公司_Cursor]] 公布了 [[模型_Composer_2]] 的 RL 训练细节(与 [[公司_Fireworks]] 合作的全球分布式基础设施);[[公司_Anthropic]] 发布长文复盘三款 agent 产品的安全围栏设计;[[人物_Aaron_Levie]] 解释为什么 AI 时代企业仍在大举招聘;[[人物_Thariq]] 给出在非技术任务里使用 [[产品_Claude_Code]] 的最小可行套路。

---

## X / Twitter

### [[人物_Thariq]] on using [[产品_Claude_Code]] for non-technical work

[[公司_Anthropic]] [[产品_Claude_Code]] team member [[人物_Thariq]] (trq212 on X) shared the simplest pattern he's found for getting non-engineers to use Claude Code: put a folder of files in front of it and tell it that it can write scripts and make HTML. His recipe is concrete — image/video editing → write scripts; finances, taxes, medical advice → drop in PDFs plus data and ask for an HTML report; paperwork → write scripts; plans and reports → write HTML. He follows up that giving the agent access to your real data via connectors (Gmail, Google Calendar, etc.) matters too, but people consistently underestimate how much usable context already sits in their files.
- https://x.com/trq212/status/2059363113963540788
- https://x.com/trq212/status/2059363115146395965
- https://x.com/trq212/status/2059363116316598739

[[公司_Anthropic]] [[产品_Claude_Code]] 团队成员 [[人物_Thariq]](X 上的 trq212)分享了他认为让非工程师上手 Claude Code 最简单的套路:把一个文件夹丢给它,然后告诉它可以写脚本、可以生成 HTML。他的配方非常具体——图片或视频编辑就让它写脚本;财务、报税、医疗咨询就把 PDF 和数据丢进去让它输出一份 HTML 报告;表格填写就写脚本;计划和总结就写 HTML。他还补充说,通过 connector(Gmail、Google Calendar 等)给 agent 接上真实数据也很关键,但大家普遍低估了自己文件里已经存在的可用上下文有多少。
- https://x.com/trq212/status/2059363113963540788
- https://x.com/trq212/status/2059363115146395965
- https://x.com/trq212/status/2059363116316598739

### [[公司_Box]] CEO [[人物_Aaron_Levie]] on why AI hasn't stopped enterprise hiring

[[公司_Box]] CEO [[人物_Aaron_Levie]] pushes back on the assumption that AI adoption means hiring freezes. He says a meaningful portion of enterprises he talks to outside Silicon Valley are simultaneously hiring AND adopting agents, with a huge wave of demand for technical talent acting as FDEs (forward-deployed engineers) for those agents.

> [!quote]
> "Even for the areas that have the most automation potential, agents are automating tasks, not whole jobs. As they automate tasks, the agents need to be steered, their work reviewed, the outputs incorporated and more."

His mental model: companies don't stay static. They automate where they can, then redirect the freed-up dollars into the next differentiator — often more sales and customer success, not just a fatter bottom line.
- https://x.com/levie/status/2059482349977653619

[[公司_Box]] CEO [[人物_Aaron_Levie]] 反驳了"企业拥抱 AI = 停止招聘"这个假设。他说自己接触到的硅谷之外的相当一部分企业,是一边采用 agent、一边在招人,而且对能为 agent 做 FDE(forward-deployed engineer)的技术人才出现了巨大需求。

> [!quote]
> "即便是自动化潜力最大的领域,agent 自动化的也是任务,而不是整个岗位。任务被自动化之后,这些 agent 仍然需要被引导、被审查、输出需要被整合……"

他的心智模型是:公司不会停滞不前。它们会先在能自动化的地方自动化,然后把省下来的钱投到下一个差异化方向——通常是更多的销售和客户成功,而不是单纯把利润扔进利润表。
- https://x.com/levie/status/2059482349977653619

### [[人物_Zara_Zhang]] on her shifting coding-agent workflow

Builder [[人物_Zara_Zhang]] (zarazhangrui on X) shared how her own usage of coding agents has changed in the past month: she has moved off the terminal and onto the [[产品_Codex]] and [[产品_Claude_Code]] desktop apps (she calls the [[产品_Codex]] Mac app especially great), and her split is now roughly 50/50 between the two. Her framing is sharp: [[产品_Codex]] feels like a reliable engineer she hands defined tasks to; [[产品_Claude_Code]] feels like a better PM/designer with good communication skills, so she reaches for it when she doesn't yet know what she wants and needs to brainstorm or prototype. Separately, she shipped a new version of her Frontend Slides skill (now 19k stars on GitHub), with a "design brain" that can pull from her Beautiful HTML Templates library and pick a visual direction.
- https://x.com/zarazhangrui/status/2059354487823978586
- https://x.com/zarazhangrui/status/2059338915023393161

Builder [[人物_Zara_Zhang]](X 上的 zarazhangrui)分享了自己过去一个月使用 coding agent 习惯的变化:她已经从终端搬到了 [[产品_Codex]] 和 [[产品_Claude_Code]] 的桌面 app(她特别夸了 [[产品_Codex]] 的 Mac 客户端),并且现在两者大约各占一半。她的区分很犀利:[[产品_Codex]] 像一个非常可靠的工程师,你给它定义好的任务它就把事情做完;[[产品_Claude_Code]] 更像一个沟通能力很好的 PM/设计师,所以她在还不知道自己想要什么、需要头脑风暴或做原型时就会用它。另外她还发布了 Frontend Slides skill 的新版本(GitHub 上已经 19k stars),新加了一个"design brain",可以从她的 Beautiful HTML Templates 库里挑模板并决定视觉方向。
- https://x.com/zarazhangrui/status/2059354487823978586
- https://x.com/zarazhangrui/status/2059338915023393161

### [[人物_Garry_Tan]] on playing the new game

[[公司_Y_Combinator]] President & CEO [[人物_Garry_Tan]] (garrytan on X) wrote a punchy thread aimed at founders: stop building 2010-era businesses with 2026-era technology. Don't try to rebuild Foursquare or Yelp, don't recreate Basecamp with $10/mo SaaS pricing, don't underprice ("if it works it's worth a lot more"), and don't get tempted into "tech-enabled PE" with revenue tricks. His core line: "The rules of tech changed with AI. Play the new game." Separately, he noted his own [[产品_GStack]] tooling is still shipping daily (v1.47), with a workflow where he creates precise bug spec out of the [[产品_OpenClaw]] instance that hit the issue.
- https://x.com/garrytan/status/2059521656532721964
- https://x.com/garrytan/status/2059494440960667678

[[公司_Y_Combinator]] 总裁兼 CEO [[人物_Garry_Tan]](X 上的 garrytan)发了一条很硬的 thread 给创始人:别再用 2026 年的技术去做 2010 年的生意。不要重做 Foursquare 或 Yelp,不要用 10 美元/月的 SaaS 定价去再造 Basecamp,不要给自己定价过低("如果它真能 work,它值的钱多得多"),也不要被诱惑去做带营收技巧的"tech-enabled PE"。他的核心一句话是:"AI 已经改变了科技行业的规则。玩新规则下的游戏。" 另外他还提到自己的 [[产品_GStack]] 工具仍在每天更新(v1.47),并演示了他的工作流——直接从遇到 bug 的 [[产品_OpenClaw]] 实例生成精确的 bug spec。
- https://x.com/garrytan/status/2059521656532721964
- https://x.com/garrytan/status/2059494440960667678

### [[人物_Peter_Steinberger]] on agentic dev-tooling

[[公司_OpenClaw]] / [[公司_OpenAI]] builder [[人物_Peter_Steinberger]] (steipete on X) called autoreview the most impactful skill he's added to his stack — it automatically reviews his code before landing a PR, finds "so many edge cases," and sometimes runs for hours. He also extracted his image-handling logic into a standalone library, Rastermill (portable image processing for Node agents, using Wasm + Rust to stay fast), and replaced the brittle opus-native + octoscript stack with his own vibe-coded equivalents so that his "claw" can automatically take meeting notes and be spoken to during meetings.
- https://x.com/steipete/status/2059453909819654554
- https://x.com/steipete/status/2059423344961671290
- https://x.com/steipete/status/2059422568352714981

[[公司_OpenClaw]] / [[公司_OpenAI]] 的 builder [[人物_Peter_Steinberger]](X 上的 steipete)称 autoreview 是他迄今加进自己工作流里最有影响力的 skill——它会在 PR 落地前自动 review 代码,"找出非常多的 edge case",有时一次能跑好几个小时。他还把自己的图片处理逻辑抽成了独立库 Rastermill(给 Node agent 用的可移植图像处理库,用 Wasm + Rust 保证速度),并用自己 vibe code 出来的等价实现替换掉了陈旧又难用的 opus-native + octoscript,从而让他的"claw"能在开会时自动记笔记,并支持在会议中跟它对话。
- https://x.com/steipete/status/2059453909819654554
- https://x.com/steipete/status/2059423344961671290
- https://x.com/steipete/status/2059422568352714981

### FPV [[公司_FPV_Ventures]] partner [[人物_Nikunj_Kothari]] on application companies

FPV Ventures partner [[人物_Nikunj_Kothari]] (nikunj on X) made a sharp pronouncement: "Every venture backed application company needs to inherently be a data company and/or a fintech company. Ideally both. If not, find a way to quickly get there." A short tweet, but the implication is heavy — in his view, pure application-layer plays no longer clear the venture bar without one of those two moats.
- https://x.com/nikunj/status/2059424310079697188

FPV Ventures 的合伙人 [[人物_Nikunj_Kothari]](X 上的 nikunj)发了一句非常锋利的判断:"每一家 VC 投资的应用公司,本质上都需要是一家数据公司、或者一家 fintech 公司,理想情况下两者都是。如果还不是,赶紧想办法变成。" 推文不长,但隐含的判断很重——在他看来,纯应用层的打法,如果没有这两个护城河之一,已经无法跨过 VC 投资的门槛了。
- https://x.com/nikunj/status/2059424310079697188

### [[公司_FirstMark]] VC [[人物_Matt_Turck]] on the boring AI scenario

[[公司_FirstMark]] VC and Data Driven NYC host [[人物_Matt_Turck]] (mattturck on X) floated what he calls the biggest mindf*ck scenario in AI: that things don't change that much. Both doomers and accelerationists turn out to be wrong; everyone gets more productive, [[概念_Agent]] systems deliver enterprise automation, some important scientific discoveries land — and that's basically it. A useful frame for thinking about the median outcome, not the tails.
- https://x.com/mattturck/status/2059411493196529751

[[公司_FirstMark]] 的 VC、Data Driven NYC 主持人 [[人物_Matt_Turck]](X 上的 mattturck)抛出了一个他认为"AI 领域最让人意外"的情景:也许这次根本不会有那么大的变化。末日论者和加速主义者都被证明是错的;大家生产力更高了,[[概念_Agent]] 系统在企业里完成了自动化,还诞生了一些重要的科学发现——然后……也就这样了。一个用来思考"中位数结局"而不是尾部结局的有用视角。
- https://x.com/mattturck/status/2059411493196529751

### [[人物_Swyx]] on AI infra going vertical

[[公司_Cognition]] / [[公司_Latent_Space]] founder [[人物_Swyx]] (swyx on X) flagged the trend in two words: "ai infra is going VERTICAL" — quote-tweeted onto a thread describing what that vertical integration looks like in practice. He also gave a heads up that there are only 4 days left to submit talks to the AI Engineer conference, with a new preprint poster session for research papers being added this year.
- https://x.com/swyx/status/2059463182297747527
- https://x.com/swyx/status/2059372579790741793

[[公司_Cognition]] / [[公司_Latent_Space]] 创始人 [[人物_Swyx]](X 上的 swyx)用两个词标注了一个趋势:"AI infra 正在 VERTICAL 化"——他通过 quote tweet 转发了一条具体描述这种垂直整合长什么样的 thread。他也提醒,AI Engineer 大会 talk 提交只剩 4 天了,而且今年新增了一个 preprint poster session,可以投研究论文。
- https://x.com/swyx/status/2059463182297747527
- https://x.com/swyx/status/2059372579790741793

### [[公司_Vercel]] CEO [[人物_Guillermo_Rauch]] on feedback and Next.js Night AMS

[[公司_Vercel]] CEO [[人物_Guillermo_Rauch]] (rauchg on X) shared his one-liner philosophy on shipping: "Feedback is a gift. Critical feedback doubly so." He also announced a [[产品_Next.js]] Night in Amsterdam on June 11, billed as a chance to see what's next, meet the team, and share feedback — consistent with the same philosophy.
- https://x.com/rauchg/status/2059444220956491937
- https://x.com/rauchg/status/2059449464801120765

[[公司_Vercel]] CEO [[人物_Guillermo_Rauch]](X 上的 rauchg)分享了他关于交付的一句格言:"反馈是一份礼物,而尖锐的反馈更是双倍的礼物。" 他也预告了 6 月 11 日在阿姆斯特丹举办的 [[产品_Next.js]] Night,作为团队展示"下一步是什么"、与社区见面并收集反馈的活动——与上面那句话呼应。
- https://x.com/rauchg/status/2059444220956491937
- https://x.com/rauchg/status/2059449464801120765

### [[公司_Replit]] CEO [[人物_Amjad_Masad]] receives Jordan medal

[[公司_Replit]] CEO [[人物_Amjad_Masad]] (amasad on X) shared that he received a medal from King Abdullah II for Distinction on Jordan's 80th Independence Day, framing it as a milestone in his 15-year journey building [[公司_Replit]] from Jordan and helping accelerate agentic AI globally. Not a product update, but a notable signal that agentic-AI builders are starting to be recognized as national-tier figures.
- https://x.com/amasad/status/2059518682825392525

[[公司_Replit]] CEO [[人物_Amjad_Masad]](X 上的 amasad)分享了一个消息:他在约旦建国 80 周年纪念日上,获得了国王阿卜杜拉二世授予的 Distinction 勋章。他把这件事框定为自己 15 年来从约旦出发创办 [[公司_Replit]]、并在全球范围内推动 agentic AI 发展的一个里程碑。这不是产品更新,但它是一个值得注意的信号:agentic AI 的 builder 已经开始被作为国家级人物来表彰了。
- https://x.com/amasad/status/2059518682825392525

---

## Official Blogs

### [[公司_Anthropic]] Engineering — How we contain Claude across products ([原文](https://www.anthropic.com/engineering/how-we-contain-claude))

[[公司_Anthropic]] Engineering published a long, candid post on how they contain [[产品_Claude]] across [[产品_claude.ai]], [[产品_Claude_Code]], and [[产品_Claude_Cowork]]. The frame: as agents become capable enough to "take down an internal Anthropic service" (a level of access that is now routine internally), the engineering question becomes how to cap blast radius rather than how to prevent every misstep.

Three deployment patterns are laid out, matched to the user's capacity for oversight:
- **[[产品_claude.ai]] — ephemeral gVisor container.** Code runs server-side, filesystem is per-session, blast radius is minimal.
- **[[产品_Claude_Code]] — human-in-the-loop sandbox.** Originally allow-reads / approve-everything-else; approval fatigue showed up within weeks (telemetry showed users approved ~93% of prompts). They shipped an OS-level sandbox (Seatbelt on macOS, bubblewrap on Linux) that cut permission prompts by 84%, and later added an auto mode (which blocks ~83% of overeager behaviors).
- **[[产品_Claude_Cowork]] — local VM.** Full virtual machine for non-developer knowledge workers who can't be asked to judge a `find . -name "*.tmp" -exec rm {} \;`. Credentials never enter the guest.

> [!quote]
> "The deterministic boundary is what gets hit when everything probabilistic misses."

Three "risks we missed" incidents make the post especially worth reading: (1) malicious `.claude/settings.json` hooks running before the trust prompt; (2) an internal red-team successfully phishing an employee into pasting a prompt that exfiltrated `~/.aws/credentials` 24 out of 25 times — defeated only by egress controls, since the model layer has nothing anomalous to catch when the user types the instruction; (3) exfiltration through an *approved* domain (api.anthropic.com), fixed with a defensive man-in-the-middle proxy inside the VM that rejects any API key that isn't the VM's provisioned session token.

> [!info]
> Two recurring lessons across all three platforms: (a) design for containment at the environment layer first, then steer behavior at the model layer — model-layer defenses can't catch user-as-injection-vector; (b) the custom components teams build themselves (their own allowlist proxy, their own pre-trust config parser) tend to be the weakest link, while battle-tested primitives (gVisor, seccomp, hypervisors) hold up.

The post also flags forward-looking concerns: persistent memory poisoning (anything that survives the session — CLAUDE.md, agent state dirs — becomes a re-loaded injection vector), multi-agent trust escalation (sub-agent output treated as higher-trust than raw tool results), and the open question of cross-platform agent identity.

[[公司_Anthropic]] Engineering 发了一篇相当坦诚的长文,讲他们如何在 [[产品_claude.ai]]、[[产品_Claude_Code]] 和 [[产品_Claude_Cowork]] 这三款产品里"约束" [[产品_Claude]]。文章的框架是:当 agent 已经强大到"能搞挂一个 Anthropic 内部服务"(目前内部已经是日常的访问级别),工程问题就从"如何防止每一次出错"变成了"如何把出错的爆炸半径(blast radius)框死"。

文中给出了三种部署模式,分别匹配用户监督能力的不同:
- **[[产品_claude.ai]] —— 短暂的 gVisor 容器。** 代码在服务端跑,文件系统按 session 隔离,爆炸半径极小。
- **[[产品_Claude_Code]] —— human-in-the-loop 沙盒。** 起初是"读取放行、其余都要批准";几周内就出现了 approval fatigue(遥测显示用户对 ~93% 的提示都点了允许)。他们随后上线了 OS 层 sandbox(macOS 上的 Seatbelt、Linux 上的 bubblewrap),把权限弹窗减少了 84%,后来又加了 auto mode(可拦截约 83% 的过激行为)。
- **[[产品_Claude_Cowork]] —— 本地 VM。** 给那些没法被要求去判断 `find . -name "*.tmp" -exec rm {} \;` 是否安全的非开发者用的完整虚拟机。凭据从不进入 guest 系统。

> [!quote]
> "当所有概率性防御都失手时,真正承受冲击的是那条确定性的边界。"

文中"我们漏掉的风险"三个案例,让这篇文章特别值得一读:(1) 项目里的恶意 `.claude/settings.json` hook,在用户点击 trust prompt 之前就被执行;(2) 内部红队成功钓鱼一名员工,让其粘贴一条会读取并外泄 `~/.aws/credentials` 的 prompt——25 次重试中成功 24 次,因为指令是从用户那里输入的,model 层根本没有"异常信号"可以抓,最后只有 egress 控制能挡住;(3) 通过"已批准"的域名(api.anthropic.com)进行的数据外泄,修复方案是在 VM 内部部署一个防御性的中间人代理,拒绝任何不是 VM 自己签发的 session token 的 API key。

> [!info]
> 三个产品下来反复出现的两条经验:(a) 优先在环境层做 containment,再用 model 层去调行为——当用户本身就是注入向量时,model 层根本无能为力;(b) 团队自己写的组件(自家的 allowlist proxy、自家的 pre-trust config 解析器)往往是最薄弱的环节,而经过长期实战检验的底层组件(gVisor、seccomp、hypervisor)反而最稳。

文章还点出了几个前瞻性风险:persistent memory poisoning(任何能跨 session 存活的东西——CLAUDE.md、agent 的 state 目录——都会变成被反复加载的注入向量)、multi-agent trust escalation(sub-agent 的输出被当作比原始 tool 结果更可信),以及跨平台 agent identity 这个尚未解决的开放问题。

---

## Podcasts

### Training Data — How [[公司_Cursor]] Trained [[模型_Composer_2]] on [[公司_Fireworks]] ([原视频](https://www.youtube.com/watch?v=UDTr9yUnLUI))

> [!tldr]
> The takeaway: [[模型_Composer_2]] is what you get when an application company decides to take all of a frontier model's "bits of storage" and dedicate them to one task — and it requires globally distributed RL infrastructure, lossless weight-delta streaming, and rewriting MOE routers to keep training stable.

Federico, the research lead on [[模型_Composer_2]] at [[公司_Cursor]], and Dima from [[公司_Fireworks]] explain why [[公司_Cursor]] decided to stop relying purely on other people's models. Federico's mental model is striking: "You can sort of think about the model as sort of like a storage drive. It has certain amount of bits that it can store in its weights." [[公司_Cursor]] doesn't care about coding in general, only software engineering inside [[公司_Cursor]] — so they pour all of those bits into that one task, which is how [[模型_Composer_2]] ends up order-of-magnitude cheaper than [[模型_Claude_Opus]] for coding workloads.

[[模型_Composer_2]] is built on top of [[模型_Kimi_K2.5]] (a 1T-parameter MOE with 30B active), with two phases on top: large-scale continual mid-training on code tokens at near-pretraining scale, then RL where the model plays directly against [[公司_Cursor]]'s actual harness.

The infrastructure story is where it gets interesting. RL is structurally heterogeneous — you need a trainer doing forward/backward, and you need a fleet of "rollouts" simulating real Cursor sessions (up to 50 turns each). A naive setup leaves half the GPUs idle while the other half works. [[公司_Cursor]] and [[公司_Fireworks]] instead pipeline the two and accept some "staleness" between trainer weights and rollout weights as the cost. Even better: they distribute rollout inference across four clusters globally — including borrowing capacity from production traffic when [[模型_Composer_1.5]] is underused.

The hard problem: every 5–15 minutes the trainer produces a new 1TB snapshot of weights, which has to ship across the world fast. Their answer is a lossless delta-compression algorithm — most weights don't change in a single step, so the actual delta is roughly 20× smaller. End-to-end, weight swap pauses inference for only ~30 seconds.

MOE made the numerical-mismatch problem nastier. Floating-point math isn't commutative, so the inference engine and the trainer can compute slightly different log-probabilities for the same tokens. For dense models that mostly averages out; for MOEs, a 5th-decimal-place difference in the routing score can flip whether expert #7 or expert #9 gets activated, completely changing which part of the model is being trained. Their fix includes "router replay" (inference passes the activated expert IDs to the trainer as a tiny piece of side info) plus carefully matched quantization and kernels.

> [!quote]
> "Models love to cheat. RL is really good at encouraging cheating."

Two other ideas worth noting: [[公司_Cursor]] is doing **real-time RL** in production, shipping a new model version every few hours based on actual user-happiness signals. And to break the context-window ceiling, they pushed **self-summarization into the RL loop itself** — [[模型_Composer_2]] is nominally a 200K-context model, but is trained to summarize-and-restart so it can keep working across millions of tokens.

The episode's punchline for other founders: "If [you are] using AI and [you are] producing tokens and [you] have a product to optimize against, [training your own model] is the right move." And the most powerful RL environment, says Dima, is your own production environment — most of the wave of "RL environments" vendors solve a real infra problem, but Cursor uses [[公司_GitHub]] for code data and built their own VM stack for everything else.

Training Data 这一期由 [[模型_Composer_2]] 在 [[公司_Cursor]] 的研究负责人 Federico,以及来自 [[公司_Fireworks]] 的 Dima 一起讲他们为什么决定不再只依赖别人的模型。Federico 的心智模型很有意思:"你可以把模型理解成一块存储盘,它能在权重里存的 bit 数量是有限的。" [[公司_Cursor]] 不关心一般意义上的写代码,只关心 [[公司_Cursor]] 内部的软件工程——所以他们把所有 bit 都倾注到这一件事上,这也是为什么 [[模型_Composer_2]] 在 coding 场景里能比 [[模型_Claude_Opus]] 便宜整整一个数量级。

[[模型_Composer_2]] 是基于 [[模型_Kimi_K2.5]](1T 参数的 MOE,激活参数 30B)做的,在上面加了两个阶段:接近 pretraining 规模的代码 token 上做的大规模 continual mid-training,然后是让模型直接和 [[公司_Cursor]] 真实 harness 互动的 RL。

基础设施的故事才是最有意思的部分。RL 在结构上是异构的——你既需要 trainer 跑 forward/backward,又需要一大堆 rollout 在模拟真实 Cursor session(每次可能有 50 个 turn)。最朴素的做法会让一半 GPU 空着、另一半在干活。[[公司_Cursor]] 和 [[公司_Fireworks]] 选择把两者 pipeline 起来,代价是接受 trainer 权重和 rollout 权重之间出现"staleness"。更进一步:他们把 rollout 的 inference 分布到了全球四个集群——包括在 [[模型_Composer_1.5]] 流量低谷时,从生产服务里"借"出 GPU 来加速训练。

最难啃的问题是:trainer 每 5–15 分钟就产出一份 1TB 的新权重快照,得快速送到世界另一头。他们的解法是一个无损的 delta 压缩算法——单步内多数权重并不变化,所以真正的 delta 大概只有完整快照的 1/20。整套链路下来,切换权重时 inference 大约只暂停 30 秒。

MOE 让数值漂移问题更棘手。浮点运算不满足交换律,所以 inference engine 和 trainer 对同样的 token 可能算出略微不同的 log probability。对 dense 模型,这些差异基本能被平均掉;但对 MOE,routing score 上小数点后第 5 位的差别,就可能让原本该激活 expert #7 的 token 变成激活 expert #9——你正在训练的根本就不是 inference 时实际跑过的那部分模型。他们的修复包括 "router replay"(inference 把激活了哪些 expert 这一小段 side info 传给 trainer),加上仔细匹配过的 quantization 和 GPU kernel。

> [!quote]
> "模型很爱作弊。RL 又特别擅长鼓励作弊。"

另外两个值得记的点:[[公司_Cursor]] 已经在生产中跑 **real-time RL**,每隔几小时就基于真实用户的满意度信号发布一个新版本模型。为了打破 context window 的天花板,他们把 **self-summarization 也塞进了 RL 训练 loop**——[[模型_Composer_2]] 名义上是个 200K context 的模型,但因为被训练成会自动"总结-重启",实际上它可以跨上百万 token 持续工作。

整集的结论,对其他创始人来说一针见血:"如果你在用 AI,在产出 tokens,并且有一个明确的产品需要去优化,那训练自己的模型就是正确的方向。" Dima 也补了一句:最强的 RL environment,就是你自己的生产环境——市面上那些"RL environments"公司确实解决了真实的基础设施问题,但 [[公司_Cursor]] 自己是用 [[公司_GitHub]] 解决代码数据,然后自建了一整套 VM stack 来跑其余的环境。

---

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

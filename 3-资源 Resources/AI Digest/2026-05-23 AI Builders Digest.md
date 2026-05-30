---
date: 2026-05-23
type: ai-digest
sources:
  - podcast
  - x
tags:
  - ai-digest
  - follow-builders
language: bilingual
generated_at: 2026-05-23T03:07:06.997Z
placeholder_links: true
---
# AI Builders Digest, 2026-05-23

> [!info] 今日导读
> 三条主线：[[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] 抛出"token 单价不会收敛、只会分层"的反共识；[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 发布 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] auto mode，给 `--dangerously-skip-permissions` 用户一条更安全的中间路线；[[人物_Yann_Dubois]] 在 MAD Podcast 上系统讲了为什么 2026 年的 AI 突然"感觉变天"，以及 [[概念_Continual_Learning]] 为什么还没被攻克。

## X / Twitter

### [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] on enterprise AI cost stratification

> [!tldr] AI token 单价不会收敛，反而会越分越开
> [[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] 长贴论点：从去年开始 AI 已经从"便宜小窗口的 chat 工具"复利演化成"贵一个数量级、能跑长时任务的 [[概念_Agent]]"。

[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] argues the leap from cheap chat tools to high-context agents has compounded faster than most realized, and the dollars now flowing into frontier use cases (coding, sciences, finance, consulting) are "much more real." His contrarian take: the common assumption that token costs would converge on a single low price is wrong. Stratification is widening, with frontier work running on order-of-magnitude pricier models and downstream tasks peeling off to cheaper ones. For enterprise adoption that means new finance teams, programs, and technology dedicated just to price-optimizing each task. The labs and platforms that help customers route the right model to the right job, he says, will win.

https://x.com/levie/status/2057663408376516703

[[3-资源 Resources/AI Digest wiki/公司/公司_Box]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Aaron_Levie]] 的判断是：过去大家以为 token 单价会向某个统一的低价收敛，事实正相反，分层只会越来越宽。前沿任务（coding、科研、金融、咨询）会一直用比通用 model 贵一个数量级的 frontier model，而对成本敏感的任务则会下沉到更便宜的小 model。对企业落地来说，这意味着要专门组建"新的财务团队、采购流程和技术方案"，只为给每个任务挑性价比最高的 model。他认为最终赢家是那些能帮客户做"任务级模型路由"的 labs 和平台。

https://x.com/levie/status/2057663408376516703

### [[3-资源 Resources/AI Digest wiki/人物/人物_Sam_Altman]] ships new [[产品_Codex]]

[[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Sam_Altman]] announced that a new [[产品_Codex]] ships today, and separately opened a thread asking users what problem they most hope AI will solve next: "maybe we can help!" Light on detail in the tweets themselves, but the drop landed the same day that other builders on X (including [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]]) flagged Codex automation as noticeably more capable.

https://x.com/sama/status/2057559714788258003
https://x.com/sama/status/2057614780727480741

[[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Sam_Altman]] 宣布新版 [[产品_Codex]] 今天发布，同时另起一帖征集："你最希望 AI 帮你解决什么问题？也许我们能搞定。" 推文本身信息量不多，但同一天 X 上不少 builder（包括 [[3-资源 Resources/AI Digest wiki/人物/人物_Peter_Yang]]）都在反馈 Codex 的 automation 能力肉眼可见地变强了。

https://x.com/sama/status/2057559714788258003
https://x.com/sama/status/2057614780727480741

### [[人物_Amjad_Masad]] on self-serve and creator monetization at [[公司_Replit]]

[[公司_Replit]] CEO [[人物_Amjad_Masad]] highlighted two product moves: a new policy that "you shouldn't be forced to talk to us to buy the product," and a creator-side incentive where monetizing your apps on [[产品_Replit]] now earns credit rewards. Together they sketch a self-serve plus creator-economy stance, frictionless purchase for buyers, revenue share for builders, that cuts against the trend of AI tooling vendors gating everything behind enterprise sales calls.

https://x.com/amasad/status/2057504360217891018
https://x.com/amasad/status/2057616724757827826

[[公司_Replit]] CEO [[人物_Amjad_Masad]] 同时放出两个动作：一是新政策"用户不该被强迫'找销售聊一聊'才能买"；二是创作者激励，在 [[产品_Replit]] 上把你做的 app 商业化，就能拿到 credit 奖励。两件事拼起来就是一个清晰的 self-serve + creator economy 立场：买家无摩擦付费、builder 拿分成，刚好和现在 AI 工具厂商动不动就把买家挡在 enterprise sales 后面的趋势反着走。

https://x.com/amasad/status/2057504360217891018
https://x.com/amasad/status/2057616724757827826

### [[3-资源 Resources/AI Digest wiki/人物/人物_Zara_Zhang]] open-sources [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] Lark/Feishu Bridge

Builder [[3-资源 Resources/AI Digest wiki/人物/人物_Zara_Zhang]] launched the [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] Lark/Feishu Bridge, an open-source tool that lets you talk to [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] inside [[产品_Feishu]] like a colleague. You can run CC sessions from your phone via chat, manage multiple sessions as separate group chats (one chat equals one session, instead of a mess of terminal tabs), have [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] read your work context (chats, docs, meeting transcripts) and write Lark Docs back, @-mention it in comments to get a reply, and receive interactive cards with buttons. It is a concrete bet that the agent's primary surface should be your team chat tool, not a terminal.

https://x.com/zarazhangrui/status/2057710284920520906

Builder [[3-资源 Resources/AI Digest wiki/人物/人物_Zara_Zhang]] 发布了开源项目 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] Lark/Feishu Bridge，把 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 接进了 [[产品_Feishu]]，让你像跟同事聊天一样使用它：手机上通过飞书聊天直接调用 CC、用群聊管理多个 session（一个群=一个 session，告别一堆乱糟糟的终端 tab）、让 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 读取所有飞书工作上下文（聊天、文档、会议纪要）并直接回写飞书文档、在评论里 @ 它就能回复、给你发带按钮的交互式卡片。这是一个明确的产品判断：agent 的主入口应该是团队聊天工具，而不是终端。

https://x.com/zarazhangrui/status/2057710284920520906

### [[人物_Aditya_Agarwal]] on early-stage hiring

[[公司_South_Park_Commons]] General Partner and Bevel Health co-founder [[人物_Aditya_Agarwal]] (ex-CTO of [[公司_Dropbox]], early engineer at [[公司_Facebook]]) posted four hard-edged rules for early-stage hiring: (1) if an engineer is weighing your pre-Series-B startup against a BigCo or BigLab, stop talking to them immediately, they are not ready; (2) if they will not take roughly a 70% cash paycut versus BigCo, stop, they will end up unhappy and stressed; (3) you learn the most about a candidate during the negotiation and close, do not be afraid to walk away on new information; (4) startups have zero work-life balance, if you will not put in the hours you are in the wrong headspace.

https://x.com/adityaag/status/2057502381038846306

[[公司_South_Park_Commons]] GP、Bevel Health 联合创始人 [[人物_Aditya_Agarwal]]（前 [[公司_Dropbox]] CTO，[[公司_Facebook]] 早期工程师）给出了四条早期招聘的硬规则：(1) 一个工程师如果在你这家 pre-Series-B 和 BigCo/BigLab 之间纠结，立刻停止跟他聊，他还没准备好；(2) 如果他不愿意接受相对 BigCo 砍掉约 70% 的现金薪资，停下来，他迟早会不爽；(3) 谈薪和 close 阶段你能学到最多关于候选人的信息，遇到新信息别怕直接 walk away；(4) startup 没有任何 work-life balance，不愿意肝就别来。

https://x.com/adityaag/status/2057502381038846306

### [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] on the 1000x founder and SF safety

[[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] President and CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] taped a podcast with [[人物_Diana_Hu]] and [[人物_Anjney_Midha]] on how one engineer becomes a 1000x founder, his pitch for the new shape of AI-era founding teams. Separately he argued that San Francisco is safer thanks to Flock Safety and that public safety is a choice every city makes, a politically pointed take that drew the usual SF debate.

https://x.com/garrytan/status/2057701084031004928
https://x.com/garrytan/status/2057639198782521837

[[3-资源 Resources/AI Digest wiki/公司/公司_Y_Combinator]] President & CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Garry_Tan]] 上了一档播客，和 [[人物_Diana_Hu]]、[[人物_Anjney_Midha]] 聊"一个工程师怎么变成 1000x 的 founder"，给出他对 AI 时代创业团队新形态的看法。另外他公开表态：旧金山因为 Flock Safety 变得更安全了，"每个城市都安全"是一个可以被选择的结果。这是个相当政治化的判断，引来了熟悉的 SF 论战。

https://x.com/garrytan/status/2057701084031004928
https://x.com/garrytan/status/2057639198782521837

### [[3-资源 Resources/AI Digest wiki/人物/人物_Ryo_Lu]] on building software together at [[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]]

[[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]] designer [[3-资源 Resources/AI Digest wiki/人物/人物_Ryo_Lu]] (early [[3-资源 Resources/AI Digest wiki/产品/产品_Notion|Notion]], [[公司_Stripe]]) teased a coordinated drop: a new model, interface, SDK, and automations designed for teams to build software collaboratively rather than as solo IC sessions. The framing, "building software is more fun together," reads as Cursor pushing past the single-developer plus AI loop toward multi-player workflows.

https://x.com/ryolu_/status/2057500107235557675

[[3-资源 Resources/AI Digest wiki/产品/产品_Cursor]] 设计师 [[3-资源 Resources/AI Digest wiki/人物/人物_Ryo_Lu]]（早期 [[3-资源 Resources/AI Digest wiki/产品/产品_Notion|Notion]]、[[公司_Stripe]]）放出一组协同更新：新的 model、interface、SDK 和 automations，主打"团队一起 build"，而不是单人闭门写代码。一句"building software is more fun together"，看得出 Cursor 想把剧本从"单人开发者 + AI"往多人协作 workflow 上推一步。

https://x.com/ryolu_/status/2057500107235557675

### [[3-资源 Resources/AI Digest wiki/人物/人物_Swyx|swyx]] on the local-first stack winning

[[3-资源 Resources/AI Digest wiki/人物/人物_Swyx|swyx]] (Cognition, host of [[3-资源 Resources/AI Digest wiki/产品/产品_Latent_Space]] podcast) called it: "i think this stack has won the localfirst battle btw. maybe more chapters to this story but i think this is it if you are building fast apps fast." A strong call from someone who tracks application-layer tooling closely.

https://x.com/swyx/status/2057576893621150020

[[3-资源 Resources/AI Digest wiki/人物/人物_Swyx|swyx]]（Cognition、[[3-资源 Resources/AI Digest wiki/产品/产品_Latent_Space]] 播客主理人）下了一个定调式判断："我觉得这套 stack 已经赢下了 local-first 这场战役，也许还会有后续章节，但你要快速 build app，就是这一套了。" 从一个长期紧盯应用层工具链的人嘴里说出来，分量不小。

https://x.com/swyx/status/2057576893621150020

### [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] on ex-founders as scale-stage firepower

[[3-资源 Resources/AI Digest wiki/公司/公司_FPV_Ventures]] partner [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] argued that ex-founders are the driving force scaling today's most iconic companies, citing [[公司_Ramp]], [[公司_Mercor]], [[公司_Figma]], [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]], and [[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]]. He is using the observation to recruit for an ex-founder meetup, but the underlying claim, that the strongest hires for scale-stage companies have already shipped their own zero-to-one, matches how many of these orgs actually staff up.

https://x.com/nikunj/status/2057462304149778588

[[3-资源 Resources/AI Digest wiki/公司/公司_FPV_Ventures]] partner [[3-资源 Resources/AI Digest wiki/人物/人物_Nikunj_Kothari]] 抛出一个观点：现在最 iconic 的公司，scale 阶段的核心驱动力都是"前创业者"，他点名 [[公司_Ramp]]、[[公司_Mercor]]、[[公司_Figma]]、[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]、[[3-资源 Resources/AI Digest wiki/公司/公司_Cognition]]。他借这个观察在组同人活动，但底层逻辑很硬：scale-stage 公司最强的 hire，往往是自己亲手做过 0→1 的人，这跟这些公司实际的招聘画像也对得上。

https://x.com/nikunj/status/2057462304149778588

## Official Blogs

### [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] Engineering, [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] auto mode: a safer way to skip permissions

> [!tldr] 一个介于手动审批和 `--dangerously-skip-permissions` 之间的中间档
> [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 推出新权限层 auto mode，把每一次动作的审批交给一个 model-based 分类器，目标用户是目前在裸跑 `--dangerously-skip-permissions` 的人。

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] introduces auto mode, a new permission tier for [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] that delegates action approvals to a model-based classifier instead of either prompting every time or skipping all checks. The design uses two layers. At the input layer, a prompt-injection probe scans tool outputs (file reads, web fetches, shell output) and tags suspicious content before it enters the agent's context. At the output layer, a transcript classifier running on [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Sonnet_4.6]] gates each tool call against a fixed template plus three customizable slots: a trust boundary that defines "inside vs external" infrastructure, ~20 default block rules (irreversible destruction, exfiltration, persistence install, shared-infra changes), and narrow allow exceptions. The classifier runs in two stages: a fast single-token yes/no filter, then chain-of-thought reasoning only on what stage 1 flags.

The numbers are the most honest part of the post. On real Claude internal traffic (n=10,000), real curated overeager actions (n=52), and synthetic exfiltration attempts (n=1,000):

| Metric | Stage 1 alone | Full pipeline |
|---|---|---|
| False positive rate (real traffic) | 8.5% | **0.4%** |
| False negative rate (real overeager) | 6.6% | 17% |
| False negative rate (synthetic exfil) | 1.8% | 5.7% |

That 17% miss on real overeager actions is the load-bearing admission: "What it gets wrong is whether a real consent signal in the session actually covers this action ... We've tried prompt-engineering around this and haven't found a fix that doesn't cost more than it gains." The team explicitly positions auto mode as "not a drop-in replacement for careful human review on high-stakes infrastructure," it is an upgrade for users who would otherwise be running `--dangerously-skip-permissions`, not for users who carefully approve every action.

Two design choices worth flagging. First, the classifier is deliberately reasoning-blind: it sees user messages and bare tool calls but not the agent's own prose or tool outputs, so the agent cannot talk it into a bad decision and prompt-injection payloads inside tool results cannot compromise the gate. Second, denied actions return to the agent as tool results with a nudge to find a safer path, not as session-ending interruptions; 3 consecutive denials or 20 total escalates to a human (in headless `claude -p` mode the process is terminated instead).

> [!info] 怎么开始用
> Auto mode 的默认配置就保守可用，运行 `claude auto-mode defaults` 能看到完整清单；trust boundary、block rules、allow exceptions 三个 slot 都是可编辑的。

https://www.anthropic.com/engineering/claude-code-auto-mode

[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] 上线 auto mode，新的权限层级把单次操作的审批交给一个 model-based 分类器，而不是要么每一步都问你、要么全部跳过。两层防御：输入层有一个 prompt-injection probe，扫描所有工具产出（文件读取、网页抓取、shell 输出），可疑内容在进入 agent 上下文前先打上警告标签；输出层有 transcript classifier（跑在 [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Sonnet_4.6]] 上）对每一次工具调用做判定，用固定模板加三个可定制 slot：定义"内部 vs 外部"的信任边界、约 20 条默认拦截规则（不可逆删除、数据外泄、持久化安装、共享基础设施改动），以及窄口径的 allow 例外。分类器分两阶段：第一阶段是个快速的 yes/no 单 token 过滤器，只有它判定要拦的时候，才会进第二阶段做 chain-of-thought 推理。

这篇博客最值得读的是它给的真实数字（Anthropic 内部真实流量 n=10,000；手工标注的 overeager 集合 n=52；合成的数据外泄场景 n=1,000）：

| 指标 | 仅 Stage 1 | 完整 pipeline |
|---|---|---|
| 误报率（真实流量） | 8.5% | **0.4%** |
| 漏报率（真实 overeager） | 6.6% | 17% |
| 漏报率（合成数据外泄） | 1.8% | 5.7% |

真实 overeager 场景下 17% 的漏报率，是整篇文章最诚实的一句话："分类器漏掉的往往不是因为它没看出动作危险，而是它判断不准 session 里是不是真的有覆盖这个动作的用户授权 ... 我们试过 prompt engineering 来修，目前没有方案是收益大于代价的。" 团队也明确表态：auto mode "并不是高风险基础设施上替代人工 review 的方案"，它是给那些目前在裸跑 `--dangerously-skip-permissions` 的人用的升级品，而不是给那些每一步都认真审批的人。

两个设计选择值得专门提一下。一，分类器是故意"reasoning-blind"的：它只看用户消息和工具调用本身，看不到 agent 自己写的话，也看不到工具的输出，这样 agent 没机会用"理由"把分类器说服，prompt injection 也没法通过污染工具结果去突破这道闸。二，被拦下的动作会以工具结果的形式返回，附带一句"换条更安全的路"，而不是直接打断 session；连续 3 次或累计 20 次拦截才会上升到人工（在 headless `claude -p` 模式下直接终止进程）。

https://www.anthropic.com/engineering/claude-code-auto-mode

## Podcasts

### [[人物_Yann_Dubois]] on the MAD Podcast: Why AI Progress Suddenly Feels Real

> [!tldr] 能力其实是连续提升的，"感觉变天"是因为越过了某条 reliability 阈值
> [[人物_Yann_Dubois]] 是 [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] post-training frontiers 团队的 co-lead（也是当年 Stanford Alpaca 的合作者）。他把最近这波"AI 突然到处都能用了"的感觉，拆成"reliability 越线 + 研究员自我复利 + RL 从 verifiable rewards 推广到 messy real-world"三件事的叠加。

[[人物_Yann_Dubois]], who co-leads the post-training frontiers team at [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] (and was a co-author on Stanford Alpaca), argues the recent "everything just got better" wave is not really a capability jump. It is [[3-资源 Resources/AI Digest wiki/概念/概念_RL]] techniques built for verifiable rewards (math, code competitions) finally working on the messy real world. He gives three reasons today feels like a step function: (1) sometime around December 2025 models crossed a reliability threshold where you can actually trust them to do real work; (2) once that happens, researchers compound on themselves, using the models to train the next models and build the tooling; (3) the [[3-资源 Resources/AI Digest wiki/概念/概念_RL]] machinery built for verifiable-reward tasks generalizes to messy real-world tasks. As he puts it: "We moved from competitions to usefulness to users, and that's what we are feeling right now."

The most counterintuitive thread: pre-training is not, in fact, hitting a wall. He admits he himself thought so two years ago, but says larger models give you efficiency through their weights, "the model already thinks through its weights when it generates a certain token," so they need fewer thinking tokens, and they parallelize better on GPUs anyway. Reasoning generalizes by capability class, not by domain: a model good at math competitions is usually good at code competitions, but neither tells you it can handle messy underspecified real-world work, which is the actual bottleneck. He also pushes back on hallucination being mysterious; quoting John Schulman, SFT actively optimizes the model toward hallucinating (you teach it to cite papers it does not know exist), while well-tuned [[3-资源 Resources/AI Digest wiki/概念/概念_RL]] mostly avoids the trap because the model has to first sample the unknown answer for the reward to fire.

On the long-debated [[3-资源 Resources/AI Digest wiki/概念/概念_Harness]] question (will models eat the harness?), his answer is pragmatic: build narrow, vertical harnesses for the specific 80% to 85% reliability wins you need today, but expect to retune them as models improve. General, long-lived harnesses will not survive. And he is bullish on [[概念_Continual_Learning]], admitting he expected [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] to solve it within six months of [[3-资源 Resources/AI Digest wiki/产品/产品_ChatGPT]]'s launch; three years later, even single-user continual learning still is not there, and he does not fully know why.

His parting line for the startup ecosystem: "Most of the time, the bottleneck is the last mile. There will always be a lot of space left for this last mile in different verticals, and I would highly encourage people to continue working on that."

https://www.youtube.com/watch?v=DhD1zZ8w8Mw

[[人物_Yann_Dubois]] 是 [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] post-training frontiers 团队的 co-lead，也是当年 Stanford Alpaca 的合作者。他认为最近这波"AI 突然到处都能用了"的感觉，并不是 capability 真的跳了一档，而是为 verifiable rewards（数学、代码竞赛）打磨的 [[3-资源 Resources/AI Digest wiki/概念/概念_RL]] 技术，终于在真实世界的脏乱任务上跑通了。他给出三个理由解释"为什么现在感觉像 step function"：(1) 大约 2025 年 12 月前后，model 越过了一个 reliability 阈值，能让你真正放心地把活交给它；(2) 一旦越过，研究员自己就开始复利加速，用 model 训 model、用 model 帮自己造工具；(3) 原本为 verifiable rewards 设计的 [[3-资源 Resources/AI Digest wiki/概念/概念_RL]] 机器，被成功迁移到了 messy real-world 任务上。他自己的总结："我们走的路径是 from competitions to usefulness to users，现在感受到的就是这件事。"

最反直觉的一条线索：pre-training 并没有撞墙。他承认两年前自己也以为快撞墙了，但事实是更大的 model 通过权重本身就更"会想"，"模型在生成 token 的时候已经在用权重思考了"，所以它需要的 thinking token 反而少，而且大 model 在 GPU 上能并行得更好。reasoning 的泛化是按 capability class 走的，不是按 domain 走的：一个擅长数学竞赛的 model 通常也擅长代码竞赛，但这两件事都不能说明它能处理 messy、信息不全的真实世界任务，而后者才是真正的瓶颈。他也顺便驳了"hallucination 神秘说"，引用 John Schulman：SFT 其实是在主动训练模型产生 hallucination（你教它去引一篇它根本不知道存在的论文），而调好了的 [[3-资源 Resources/AI Digest wiki/概念/概念_RL]] 基本能规避这个陷阱，因为模型必须先采样到那个未知答案，奖励信号才会触发。

关于 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness]] vs. model 吞掉 harness 的老争论，他的回答很务实：如果你现在就需要把某个垂直从 80% 推到 85% reliability，就去 build 一个窄的、垂直的 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness]]，但要心里有数，model 一更新你就得重调；想做一个通用的、能长期沿用的 harness，行不通。他对 [[概念_Continual_Learning]] 非常看好，并坦白当年他以为 [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] 会在 [[3-资源 Resources/AI Digest wiki/产品/产品_ChatGPT]] 上线后六个月内解决这件事；三年过去，连"单用户的 continual learning"都还没做出来，他自己也说不出原因。

给创业生态留的一句话："大多数时候，瓶颈在 last mile。在每个垂直里，last mile 永远会有大量空间，我强烈鼓励大家继续做。"

https://www.youtube.com/watch?v=DhD1zZ8w8Mw

## Footer

Generated through the Follow Builders skill: https://github.com/zarazhangrui/follow-builders

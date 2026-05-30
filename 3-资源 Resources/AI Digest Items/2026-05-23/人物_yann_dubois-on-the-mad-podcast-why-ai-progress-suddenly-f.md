---
date: 2026-05-23
type: ai-content-item
source_type: podcast
people:
  - 人物_Yann_Dubois
companies:
  - 公司_OpenAI
products:
  - 产品_ChatGPT
models: []
concepts:
  - 概念_RL
  - 概念_Harness
  - 概念_Continual_Learning
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-23T03:07:06.997Z
placeholder_links: true
---
# [[人物_Yann_Dubois]] on the MAD Podcast: Why AI Progress Suddenly Feels Real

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

---

## 来源

- 收录于今日 digest: [[2026-05-23 AI Builders Digest]]

---
date: 2026-05-28
type: ai-content-item
source_type: podcast
people: []
companies:
  - 公司_Cursor
  - 公司_Fireworks
  - 公司_GitHub
products: []
models:
  - 模型_Composer_2
  - 模型_Claude_Opus
  - 模型_Kimi_K2.5
  - 模型_Composer_1.5
concepts: []
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-27T23:04:25.918Z
placeholder_links: true
---
# Training Data — How [[公司_Cursor]] Trained [[模型_Composer_2]] on [[公司_Fireworks]] ([原视频](https://www.youtube.com/watch?v=UDTr9yUnLUI))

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

## 来源

- 收录于今日 digest: [[2026-05-28 AI Builders Digest]]

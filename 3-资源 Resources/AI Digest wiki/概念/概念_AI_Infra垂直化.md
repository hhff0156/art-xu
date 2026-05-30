---
type: ai-entity
category: 概念
name: AI Infra 垂直化
slug: 概念_AI_Infra垂直化
aliases: [垂直整合, Vertical Integration, "AI infra going vertical", AI infra 垂直化]
status: full-content
created: 2026-05-28
last_updated: 2026-05-28
sources:
  - "[[2026-05-28 AI Builders Digest]]"
  - https://x.com/swyx/status/2059463182297747527
reference_count: 1
tags: [ai-digest, 概念, full-content]
placeholder_links: true
---

# AI Infra 垂直化

类别:**概念** · Vertical Integration of AI Infrastructure(横向分层 → 纵向全栈)

## TL;DR
[[人物_Swyx]] 用两个词标注的趋势:**"ai infra is going VERTICAL"**。意思是 AI 基础设施正从「**一层通吃所有人**」的**横向分层**(模型层 / 基建层 / 应用层各管一摊、彼此解耦),转向「**一家公司把模型 + 基建 + 应用整条 stack 全包、但只服务一个垂直场景**」的**纵向整合**。教科书案例就在同一篇 digest 里:[[公司_Cursor]] 自训 [[模型_Composer_2]] + 自建全球分布式 RL 基建,只为「在 Cursor 里写代码」这一件事,从而比通用模型 [[模型_Claude_Opus]] 在 coding 场景便宜约**一个数量级**。

## 横向 vs 纵向(心智模型)

拿「做电脑」类比最直观:

| | 横向 Horizontal | 纵向 Vertical |
|---|---|---|
| 打法 | 只做**一层**,卖给**所有人** | 做**整条 stack**,只为**一个产品/场景** |
| PC 时代 | Intel 做芯片 / 微软做 OS / Dell 做组装,各自一层卖给所有人 | Apple:自研 M 芯片 + macOS + 硬件 + App Store,全栈自包,只为苹果产品 |
| 优势 | 规模、通用 | 端到端优化、护城河、成本可压到极低 |

> [!note] 一句话
> "AI infra going vertical" = AI 世界正从「Intel/微软/Dell 各管一层」的格局,滑向「Apple 全栈自包」的格局。

## 原本以为 AI 会是横向分层的

2023–2024 的主流叙事是一个干净的分层堆栈,每家待在自己那层:

```
应用层    Cursor / Harvey / Perplexity …     ← 调 API 做产品(套壳)
中间件    LangChain / 向量库 / RL 环境供应商
基建层    GPU 云(CoreWeave)、推理(Fireworks)
模型层    OpenAI / Anthropic 出模型,卖 API 给上面所有人
```

这套逻辑里应用公司就是「套壳」:在 GPT/Claude 上包层 UI 就能卖钱。

## 垂直化 = 这个分层正在被打穿

应用公司发现**只套壳没有护城河**,于是往下打穿,把模型层、基建层也吃掉——但**只针对自己那一个窄场景**。

## 代表案例:[[公司_Cursor]] 的 [[模型_Composer_2]]

Cursor 本是**应用层**产品(代码编辑器,套在 Claude/GPT 上),做了教科书级垂直化:

| 层 | 横向时代 | 垂直化后 |
|---|---|---|
| 模型 | 调别人的 API | **自训** [[模型_Composer_2]](基于 Kimi K2.5 做 mid-training + RL) |
| 基建 | 用别人的 | **自建**全球 4 集群分布式 RL、无损权重 delta 压缩 |
| 数据/环境 | 无 | 直接拿 **Cursor 自己的生产 harness** 当 RL 环境 |

> [!quote] Federico(Composer 2 研究负责人)
> "你可以把模型理解成一块**存储盘**,能存的 bit 有限……Cursor 不关心一般意义上的写代码,只关心 Cursor 内部的软件工程,所以把**所有 bit 都倾注到这一件事上**。"

- **结果**:Composer 2 在 coding 场景比通用 [[模型_Claude_Opus]] 便宜整整一个数量级。
- **原因**:通用模型把「存储盘」浪费在你用不到的能力上(写诗、聊天、法律…);垂直模型把整块盘全砸在「在 Cursor 里写代码」一件事上。

## 其他例子(横纵对照)

**纵向(正在变多)** —— 全栈自包、专攻一域:

| 公司 | 吃下的整条 stack(只为一个场景) |
|---|---|
| Cursor | 模型 + RL 基建 + 编辑器,只为「写代码」 |
| Tesla FSD | 自研 Dojo 芯片 + 模型 + 车队数据,只为「开车」 |
| Midjourney | 自研模型 + 推理 + 产品,只为「生图」 |
| Harvey | 法律专用模型 + 数据 + 产品,只为「律所工作流」 |
| OpenAI / Anthropic | 模型层**向上**做 App、**向下**做芯片/数据中心 |

**横向(经典分层)** —— 一层通吃:AWS / CoreWeave(卖算力)、向量库 / 框架(通用中间件)、早期纯 API 卖模型。

## 为什么现在集体往 vertical 跑

1. **护城河**:套壳谁都能抄,没壁垒——同篇 digest 里 [[人物_Nikunj_Kothari]]「每家应用公司本质上都得是数据公司或 fintech 公司」、[[人物_Garry_Tan]]「别用 2026 的技术做 2010 的生意」都是同一判断。
2. **成本**:专用模型把全部容量砸在一个任务上 → Cursor 省了约 10×。
3. **质量/控制**:全栈自有才能端到端优化(如拿生产环境跑 real-time RL、每几小时发一版)。
4. **数据飞轮**:自己的生产环境 = 最强 RL 数据来源,别人拿不到。

## 团队自身案例 / 自检:IDB × 银河遗纪 工作台

**方案**:`obsidian-claudian-openclaw-Hermes` 超模态工作台 + 各专业工作台(海报 / 视频 / 概念 / 分镜 / IP 责编),**只为解决 AI 电影 / AI 广告片**。

**判定:强符合「垂直 AI 应用」(②),尚未到 Swyx 原话的「infra/模型层垂直化」(①)。**

| 组件 | stack 层 | 自有 / 租用 |
|---|---|---|
| Obsidian vault(canon / 方法论银行 / lessons) | 数据层 | ✅ 自有(护城河) |
| Claudian / OpenClaw | 编排 / agent | ✅ 自有编排;🔶 模型租 Claude |
| vault-media MCP(GPT-image-2 / Seedance / Veo) | 媒体生成基建 | 🔶 自建 glue+COS;权重租 apiyi/火山/Google |
| Hermes(score-mcp / skill 进化) | 质量 / 治理 | ✅ 自有 |
| 超模态工作台 | 对内横向基座 | ✅ 自有 |
| 各专业工作台 | 对内垂直应用 | ✅ 自有 |
| 模型权重训练 | 模型层 | ❌ 未碰 ← 与 ① 的唯一差距 |

**差一步到 ①**:已满足 Cursor 三要素——在产 token(剧本/分镜/审稿/prompt)、有量化 reward(Hermes 三模型打分)、有独占数据(canon + 方法论银行 + 成稿)。弹药齐了,只差「自训/微调一个领域模型」这一脚。

> [!tip] 「角色库专用小模型」算不算跨进 ①?
> **算——前提是真训权重**(LoRA / 微调),把角色一致性烧进模型;若只是角色卡 RAG 检索喂通用模型,仍是 ②(数据层)。一旦训权重,你就拥有别人 copy 不走的资产 → 从「可被套壳替代」质变为「有权重护城河」(= 数据公司的数据变成了权重)。下沉分档:L0 prompt/RAG(②)→ L1 LoRA(踩进①)→ L2 全量微调小模型(①)→ L3 自建训练基建 + Hermes 当 reward(Cursor 级①)。

### 可垂直下沉的候选(把租用的模型层换成自有权重)

判据:**高频产 token × 品味难用 prompt 表达 × 有独占数据 + 有 reward**——满足越多越该下沉。

| 候选 | 现状(租哪层) | 下沉成 | 现成弹药 | 优先级 |
|---|---|---|---|---|
| 审稿模型 | Hermes 三大模型按 rubric 打分 | 蒸馏 IP 专用 judge 小模型(teacher=三模型分,GT=人工 verdict) | 打分记录 + `scorer-{IP}.MEMORY.md` | ★★★ 最先摘 |
| 作家风格模型 | 超长 prompt 灌 IP 文风 | IDB / 银河遗纪 文风微调 | canon + 超canon + 成稿 | ★★★ |
| 角色库小模型 | 角色卡喂通用模型 | 视觉一致性 LoRA + 人设/台词微调(多模态) | 2000 角色 canon + 参考图 | ★★ |
| 大师专家模型 | `ip-expert-*` 加载大师 prompt | 审稿/责编/写执 各蒸一个 LoRA | 大师真实 I/O + 采纳/驳回反馈 | ★★ |
| 分镜模型 | 通用模型切镜 | 剧本→镜头 专用切分模型 | storyboard 配对 | ★ |
| 视觉风格模型 | GPT-image-2 + prompt schema | 开源扩散模型训 IP 视觉 LoRA | 海报 / 概念图成品 | ★ |

> [!warning] 这是质变台阶,先摘最干净的果子
> 微调/训模型的工程 + GPU 投入远大于现在的 prompt 编排。别一次铺开。**先用最小可行(一个 judge LoRA 或一个风格 LoRA)验证 ROI 再扩**;审稿模型 reward 信号最干净、数据最结构化、还顺手治了「LLM-judge 会漂移/被刷分」的旧痛点,最适合当第一块试验田。

## 三层护城河:IP 才是源头岩层

上半部分讲的「下沉成权重」是**怎么压缩 / 防御价值**;但**价值在哪被创造**?在 IP canon(IDB / 银河遗纪)。三层护城河嵌套,越往下越不可复制:

```
① IP canon(IDB / 银河遗纪)   原创世界观·版权·复利·观众情感   ← 最不可复制
② 方法论 / 方法论银行 / 大师    把 canon 变成产品的"配方"
③ 工作台 / 微调权重            做得更快更便宜(本页上半部分讨论的下沉)  ← 最易复制
```

「沉淀浓缩」横跨三层:沉淀 = canon 越积越厚(①);浓缩 = 往上提炼方法论(②)或往下烧成权重(③)。**两个方向都是浓缩,但本体在 ①**——微调模型只是 canon 的压缩快照,canon 是源头。

> [!important] 鹅 vs 蛋:别本末倒置
> 不可复制价值的本体 = canon 的创作连贯性 + 观众共鸣(**人造的**);AI 垂直化是放大它的杠杆,不是创造它的来源。**会下金蛋的鹅**(canon + 持续创作力)> **金蛋**(某个微调模型)。模型为 canon 服务,不是反过来。

**完整论述见 [[概念_IP护城河]]。**

## 关联实体
- [[人物_Swyx]] — 提出 "ai infra is going VERTICAL"
- [[公司_Cursor]] / [[模型_Composer_2]] — 应用公司向下打穿模型+基建的样本
- [[模型_Claude_Opus]] — 被对标的通用模型(贵一个数量级)
- [[人物_Nikunj_Kothari]] / [[人物_Garry_Tan]] — 「纯应用层没护城河」的同源论点
- 相关概念:[[3-资源 Resources/AI Digest wiki/概念/概念_MoE|概念_MoE]] · [[3-资源 Resources/AI Digest wiki/概念/概念_Continual_Learning|概念_Continual_Learning]]

## 外部链接
- Swyx 原推:https://x.com/swyx/status/2059463182297747527
- 详细工作样本(Cursor × Fireworks 训练 Composer 2 播客):https://www.youtube.com/watch?v=UDTr9yUnLUI

## 在 vault 内的出现
本页被以下笔记引用(Obsidian 反向链接面板自动维护):
- [[2026-05-28 AI Builders Digest]] — Swyx 条目 + Cursor 训练 Composer 2 播客

---

> 手动撰写 · 2026-05-28 · 源自 [[2026-05-28 AI Builders Digest]] 中 [[人物_Swyx]] 的两词观察 + Cursor/Composer 2 播客详解

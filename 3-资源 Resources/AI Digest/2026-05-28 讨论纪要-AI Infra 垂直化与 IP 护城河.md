---
date: 2026-05-28
type: discussion-notes
topic: AI Infra 垂直化 → 团队自检 → IP 护城河
participants: [marx, Claudian]
tags: [ai-digest, 讨论纪要, 垂直整合, IP护城河, 战略]
related:
  - "[[概念_AI_Infra垂直化]]"
  - "[[概念_IP护城河]]"
  - "[[2026-05-28 AI Builders Digest]]"
placeholder_links: true
---

# AI Infra 垂直化 → 团队自检 → IP 护城河

#### 2026-05-28 · marx × Claudian 讨论纪要

> 缘起:[[2026-05-28 AI Builders Digest]] 里 [[人物_Swyx]] 一条两词推文 **"ai infra is going VERTICAL"**。从"这是什么意思"一路推演到"我们的 IP 才是最不可复制的价值"。

## 缘起:一条两词推文

- [[人物_Swyx]]:**"ai infra is going VERTICAL"**
- 起点问题:VERTICAL 化到底什么意思?
- 推演路径:**概念 → 团队自检 → 往下打一层 → IP 才是源头**

## 什么是「垂直化」:横向 vs 纵向

| | 横向 Horizontal | 纵向 Vertical |
|---|---|---|
| 打法 | 只做**一层**,卖给所有人 | 做**整条 stack**,只为一个场景 |
| PC 时代 | Intel 芯片 / 微软 OS / Dell 组装 | Apple:芯片+OS+硬件+商店全栈自包 |
| 优势 | 规模、通用 | 端到端优化、护城河、成本极低 |

> 一句话:AI 世界正从「Intel/微软/Dell 各管一层」滑向「Apple 全栈自包」。

## 原本以为 AI 是横向分层的

```
应用层    Cursor / Harvey / Perplexity …   ← 调 API(套壳)
中间件    LangChain / 向量库 / RL 环境
基建层    GPU 云 / 推理服务
模型层    OpenAI / Anthropic 卖 API 给所有人
```

套壳没护城河 → 应用公司开始往下打穿。

## 两种「垂直」,差一层

- **① infra / 模型层垂直化**(Swyx 原义):自训模型 + 自建基建 —— [[公司_Cursor]] / [[模型_Composer_2]]
- **② 垂直 AI 应用**:吃下整条工作流,骑在横向模型上 —— Harvey、**你们的工作台**

## 教科书案例:Cursor 训 Composer 2

- 应用公司(代码编辑器)→ **自训模型 + 自建全球 RL 基建**
- 金句:"模型是块**存储盘**,把所有 bit 砸在一件事上"
- 结果:coding 场景比 [[模型_Claude_Opus]] **便宜一个数量级**

## 团队自检:工作台 = ② 强符合

`obsidian-claudian-openclaw-Hermes` + 各专业工作台,**只为 AI 电影 / 广告片**。

| 层 | 自有 / 租用 |
|---|---|
| vault(canon / 方法论银行 / lessons) | ✅ 自有(护城河) |
| Claudian / OpenClaw / Hermes / 工作台 | ✅ 自有编排、治理 |
| 模型权重 | ❌ 未碰 ← 与 ① 的唯一差距 |

**差一步到 ①**:已满足 Cursor 三要素——产 token + reward(Hermes 打分)+ 独占数据。

## 往下打一层:角色库小模型 = 跨进 ①?

- **算 —— 前提:真训权重(LoRA / 微调),不是角色卡 RAG**
- 分档:L0 prompt/RAG(②)→ L1 LoRA → L2 微调小模型 → L3 自建基建 + Hermes 当 reward(①)
- 质变:**数据护城河 → 权重护城河**(数据公司的数据变成了权重)

## 可垂直下沉候选(先摘审稿模型)

| 候选 | 下沉成 | 优先级 |
|---|---|---|
| 审稿模型 | 蒸馏 IP 专用 judge 小模型 | ★★★ 最先摘 |
| 作家风格模型 | IDB / 银河遗纪 文风微调 | ★★★ |
| 角色库小模型 | 视觉一致性 LoRA + 人设微调 | ★★ |
| 大师 / 分镜 / 视觉风格 | 各自专用 LoRA | ★★ / ★ |

先摘审稿:reward 最干净、数据最结构化、顺手治「judge 漂移」。

## 再往底层:三层护城河

```
① IP canon(IDB / 银河遗纪)   ← 最不可复制(价值在此创造)
② 方法论 / 方法论银行 / 大师
③ 工作台 / 微调权重           ← 最易复制(价值在此压缩/防御)
```

**「沉淀浓缩」横跨三层,但本体在 ①。**

## ① canon 为什么最硬

| 维度 | ③ 工具/权重 | ① IP canon |
|---|---|---|
| 法律 | 无保护 | **版权**,连合法 copy 都不行 |
| 复利 | 会过时 | 世界观 compounding |
| 情感 | 无忠诚 | 观众与角色绑定 |
| 数据 | canon 下游产物 | **源头** |

## 鹅 vs 蛋 + 权重固化

- **鹅**(canon + 创作力)> **蛋**(微调模型):鹅最不可复制,蛋可被新鹅再下
- 权重只**结晶过去**的 canon,**不发明 IP 的未来**——下一步永远靠人扩 canon
- 别本末倒置:模型为 canon 服务

## 收束

- **上一问**(怎么压缩 / 防御价值)→ 下沉成权重(③)
- **这一问**(价值在哪创造)→ IP canon(①)
- 行动:**死守并持续加厚 canon + 能扩 canon 的创作系统**;②③ 是撬动更大杠杆的工具
- 沉淀:[[概念_AI_Infra垂直化]] · [[概念_IP护城河]]

---

> 讨论纪要 · 2026-05-28 · 由 Claudian 整理。配套概念页见 [[概念_AI_Infra垂直化]] 与 [[概念_IP护城河]]。

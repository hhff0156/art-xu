---
type: entity
tags:
  - 模型
  - gemma
  - 开源
  - google
  - 多模态
  - 端侧
summary: Google 2026 年 4 月发布的开源模型家族，覆盖 E2B/E4B/26B-A4B/31B 四个型号，Apache 2.0 许可证
sources:
  - raw/Gemma4完全指南.pdf
updated: 2026-05-20
---

# 模型 · Gemma 4

> [!info] 基本信息
> - **发布方**：[[3-资源 Resources/LLMWiki/wiki/entities/公司_Google]]
> - **发布时间**：**2026-04-02**
> - **许可证**：**Apache 2.0**（从 Gemma License 升级）
> - **型号**：E2B / E4B / 26B-A4B / 31B
> - **架构**：Dense + MoE · 多模态 · 256K 上下文
> - **来源**：[[Gemma4完全指南]]

## 在本知识库中的定位

| 视角 | 模型 |
|---|---|
| **闭源旗舰** | [[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7]]（[[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]]）|
| **开源端侧** | **本模型**（[[3-资源 Resources/LLMWiki/wiki/entities/公司_Google]]）|

详见 [[闭源旗舰_vs_开源端侧模型]]。

## 四个型号

| 型号 | 有效参数 | 总参数 | 上下文 | 架构 | 音频 | 定位 |
|---|---|---|---|---|---|---|
| **E2B** | 2.3B | 5.1B | 128K | Dense + PLE | ✅ | **手机/嵌入式** |
| **E4B** | 4.5B | 8B | 128K | Dense + PLE | ✅ | **消费级** |
| **26B-A4B** | 3.8B 激活 | 25.2B | **256K** | **MoE**（128+1 专家）| ❌ | **笔记本** |
| **31B** | 31B | 31B | 256K | 纯 Dense | ❌ | **工作站** |

**符号说明**：
- **E** = Effective（有效参数）
- **A4B** = 每 token 激活约 4B 参数
- **MoE** = [[3-资源 Resources/AI Digest wiki/概念/概念_MoE|Mixture-of-Experts]]

## 历代演进（两年四代）

| 版本 | 时间 | 重大改变 |
|---|---|---|
| Gemma 1 | 2024-02 | 2B/7B，技术验证 |
| Gemma 2 | 2024-06 | 9B/27B，"知识密度" |
| Gemma 3 | 2025-03 | 1B/4B/12B/27B，**多模态 + 128K** |
| Gemma 3n | 2025-06 | E2B/E4B，**PLE 架构 + 音频** |
| **Gemma 4** | **2026-04** | **四型号 + 256K + MoE + Apache 2.0** |

> 这是 Google **第一次把 Gemma 从一个 benchmark 项目做成能当天落地的产品线**。
> —— [[3-资源 Resources/LLMWiki/wiki/entities/人物_花叔]]

## 关键技术

### PLE（Per-Layer Embeddings）

- E2B 和 E4B 使用
- 不同层有不同 embedding，**让小模型在不增加推理成本的前提下获得更强的表示能力**
- 这解释了为什么 E2B 有效参数 2.3B 而总参数 5.1B

### MoE（Mixture-of-Experts）

- 26B-A4B 使用
- 128 个专家 + 1 个共享专家
- 每个 token 只激活 8 个最合适的专家
- **总参 25.2B，但每次推理只用 3.8B 算量**

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_MoE]]。

### Shared KV Cache

- 部分层之间共享 KV Cache
- 是 26B-A4B 能做到 **256K 上下文**的关键技术
- 256K 上下文显存需求大，无 KV 共享则普通硬件跑不动

### 可变宽高比视觉编码

- 不强制 resize 成正方形（如 224×224）
- 避免宽屏截图被压扁、长图被裁切

## 多模态能力

| 能力 | E2B | E4B | 26B-A4B | 31B |
|---|---|---|---|---|
| 文本 | ✅ | ✅ | ✅ | ✅ |
| 图片 | ✅ | ✅ | ✅ | ✅ |
| 视频 | ✅ | ✅ | ✅ | ✅ |
| **音频** | ✅ | ✅ | ❌ | ❌ |

> 小模型支持音频，大模型不支持 —— 因为 E2B/E4B 定位**端侧设备**（手机最常见的多模态输入是拍照和语音），26B/31B 面向**开发者工作站**（代码 + 文档 + 截图）。

## 基准成绩（26B-A4B）

| 基准 | 分数 |
|---|---|
| LiveCodeBench v6 | **77.1%** |
| Codeforces ELO | **1718** |

> 和云端顶级模型比有差距，**但作为一个本地免费的代码助手，已经越过了"能用"的线。**

## 端侧表现（E2B）

| 硬件 | Prefill | 生成 | 内存 |
|---|---|---|---|
| **树莓派 5** | **133 tok/s** | **7.6 tok/s** | <1.5GB |

> 一个树莓派大小的设备，**不联网，就能做中文问答、文档分析、简单的图片理解**。
> —— [[Gemma4完全指南]] §07

## 许可证：Apache 2.0（关键节点）

之前的 Gemma License 虽然允许商用，**但有不少限制条款**：
- 模型输出不能用来训练其它模型

升级到 **Apache 2.0** 后：
- 可以被自由集成、修改、再分发
- 商业项目无障碍
- 基于 Gemma 4 做微调、蒸馏、二次开发并卖钱**完全合法**

## Day-0 Agent 集成

[[3-资源 Resources/LLMWiki/wiki/entities/公司_Google]] + Hugging Face **有意为之**，发布当天就铺好了本地 Agent 接入路径。

Hugging Face Gemma 4 发布博客明确提到：

> **We worked on making sure the new models work locally with agents like openclaw, hermes, pi, and open code.**

详见 [[Gemma4完全指南]] §06 + [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] / [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]]。

## Gemma 变体家族

| 变体 | 发布时间 | 定位 |
|---|---|---|
| CodeGemma | 2024-04 | 代码生成（基于 Gemma 1 微调） |
| PaliGemma | 2024-05 | 视觉语言模型（SigLIP + Gemma） |
| RecurrentGemma | 2024-04 | Griffin 架构替代 Transformer，实验性 |
| DataGemma | 2024-09 | 结合 Data Commons 减少幻觉 |
| ShieldGemma | 2024-07 | 安全过滤器 |

> 这些变体大多没有成为主流，但 Google 一直在用 Gemma 做各种方向的探索。

## 与 [[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7]] 的对比

详见 [[闭源旗舰_vs_开源端侧模型]]。

| | Claude Opus 4.7 | **Gemma 4 26B-A4B** |
|---|---|---|
| 类型 | **闭源 SaaS** | **开源本地** |
| 性能 | SWE-bench Verified 87.6% | LiveCodeBench v6 77.1% |
| 部署 | API only | **Ollama / llama.cpp / LM Studio** |
| 数据隐私 | 数据传到 Anthropic | **数据不离开你的设备** |
| 成本 | 按 token 付费 | **零 API 费用** |
| 多模态 | 文本输出 | **图片 + 视频 + 音频（小模型）** |

## 来自的来源

- [[Gemma4完全指南]] · 完整 8 章

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Google]] · 出品方
- [[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7]] · 闭源对比
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] · 主要接入对象
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] · 另一接入对象

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_MoE]] · 26B-A4B 的核心架构
- [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]] · 主要使用方式
- [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]] · 256K 上下文进一步弱化 RAG

## 关联比较

- [[闭源旗舰_vs_开源端侧模型]]

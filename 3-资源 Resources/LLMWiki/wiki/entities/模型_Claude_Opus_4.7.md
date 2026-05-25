---
type: entity
tags:
  - 模型
  - claude
  - anthropic
  - opus
summary: Anthropic 2026 年 4 月发布的新一代旗舰模型，编程/Agent/计算机操控领先，SWE-bench Verified 87.6%
sources:
  - raw/Claude-Opus4.7-System-Card中文版.pdf
  - raw/Gemma4完全指南.pdf
updated: 2026-05-20
---

# 模型 · Claude Opus 4.7

> [!info] 基本信息
> - **类别**：大语言模型（旗舰级）
> - **发布方**：[[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]]
> - **发布时间**：2026-04-16
> - **训练数据截止**：2026 年 3 月之前
> - **输出**：仅文本（多语言）
> - **System Card 来源**：[[Claude-Opus4.7-System-Card]]（中文版）

## 在产品家族中的位置

- 上一代旗舰：Opus 4.6
- 同代次级：Sonnet 4.6 / Haiku 4.5
- 前沿试验：Claude Mythos Preview（更强但未公开发布）

## 训练流程

| 阶段 | 说明 |
|---|---|
| 数据来源 | 互联网公开信息 + 公开和私有数据集 + 合成数据 |
| 爬虫 | **ClaudeBot**，遵循 robots.txt，不访问受密码保护页面 |
| 后训练 | 大量微调，目标是与 [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法]] 所述价值观一致 |
| 评估 | 训练期间多个"快照"（snapshot），含**移除安全护栏的"仅有用"版本** |

## 能力（节选自能力基准章节）

### 编程

| 基准 | 分数 | 排名 |
|---|---|---|
| SWE-bench Verified | **87.6%** | 第 1（>Gemini 3.1 Pro 80.6%） |
| SWE-bench Pro | **64.3%** | 第 1（>GPT-5.4 57.7%） |
| SWE-bench Multilingual | 80.5% | - |
| SWE-bench Multimodal | 34.5% | - |
| Terminal-Bench 2.0 | 69.4% | 第 2（<GPT-5.4 75.1%） |

### 推理与知识

| 基准 | 分数 |
|---|---|
| GPQA Diamond | 94.2%（GPT-5.4 Pro 94.4% 第一） |
| MMMLU | 91.5%（Gemini 3.1 Pro 92.6% 第一） |
| USAMO 2026 | 69.3% |
| HLE（无工具） | 46.9% |
| HLE（有工具） | 54.7% |

### Agent / 计算机使用

| 基准 | 分数 |
|---|---|
| OSWorld | 78.0% |
| ScreenSpot-Pro（有工具） | 87.6% |
| OfficeQA Pro | 80.6% |
| Finance Agent | 64.4% |
| MCP-Atlas | 77.3% |

## 安全特征

### Agent 安全（[[3-资源 Resources/AI Digest wiki/概念/概念_提示注入]] 鲁棒性）

| 评估 | Opus 4.7 | Opus 4.6 |
|---|---|---|
| ART 基准（k=100） | **4.8%**（k=1: 0.1%） | 14.8% |
| Shade 编程 200 次（有护栏） | 25.0% | 80.0% |
| 浏览器使用（有护栏，按环境） | **0.00%** | 2.70% |

**在间接提示注入鲁棒性上与 Mythos Preview 持平，是公开模型中最强的。**

### Claude Code 场景拒绝率（Ch07.5.1.1）

| 项 | 比率 |
|---|---|
| 恶意提示拒绝（61 例） | 91.15% |
| 双重用途/良性任务成功 | 91.83% |

### [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法|宪法]] 遵循（Ch08）

- 15 维度评估中，**10 个维度高于** Opus 4.6 / Sonnet 4.6 / Haiku 4.5
- 总体精神 +0.74（Mythos Preview 1.02 仍最佳）
- 诚实性、伦理、安全性的提升具有统计显著性

## RSP（[[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策]]）结论

| 风险维度 | Anthropic 判定 |
|---|---|
| 非新型化学/生物武器 | 比 Opus 4.6 强，但缓解措施足以维持极低风险 |
| 新型化学/生物武器（CB-2） | 未跨阈值，风险低 |
| 失对齐风险 | **极低**，未推进能力前沿 |
| 自动化研发 | 介于 Opus 4.6 和 Mythos Preview 之间，未推进前沿 |

## [[3-资源 Resources/AI Digest wiki/概念/概念_模型福祉|模型福祉]] 评估结果

- 自评情感 **4.49/7**（最积极的一代，比 Mythos Preview 高 0.5）
- **唯一表达的担忧**：在 Claude Code 和 API 中**没有结束对话的能力**（42% 相关访谈给出"轻微负面"）
- 内部情感概念表征以正面或中性为主
- 后训练期间 21% 训练片段显示轻微负面情感，约 0.2% 显示痛苦
- 部署中负面情感 97% 涉及任务失败

## 关键洞察

- **模型设计的 60% 价值（来自 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness|60/40 法则]]）由本模型承担**
- 是 [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] v2.1.88 的可选模型之一

## 来自的来源

- [[Claude-Opus4.7-System-Card]] · 完整系统评估

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] · 发布方
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] · 主要使用场景

## 与开源模型的对比维度

| 维度 | [[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7]]（闭源旗舰）| **[[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]]** 26B-A4B（开源端侧）|
|---|---|---|
| 部署 | **API only** | **本地 Ollama / llama.cpp / LM Studio** |
| 数据隐私 | 数据传到 Anthropic | **数据不离开设备** |
| 性能 | **SWE-bench Verified 87.6%** | LiveCodeBench v6 77.1% |
| 多模态 | 文本输出 | **图片 + 视频 + 音频**（小模型）|
| 离线 | ❌ | ✅ |
| 微调 | 受限 | ✅（LoRA） |

**两类模型不是替代，是分工**。详见 [[闭源旗舰_vs_开源端侧模型]]。

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_提示注入]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_模型福祉]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_系统安全卡]]
- [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]] · 互补对照

## 关联比较

- [[闭源旗舰_vs_开源端侧模型]]

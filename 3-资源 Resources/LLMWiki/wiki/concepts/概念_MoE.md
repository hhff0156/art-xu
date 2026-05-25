---
type: concept
tags:
  - 概念
  - moe
  - mixture-of-experts
  - 模型架构
  - 推理优化
summary: Mixture-of-Experts 架构，让大模型在保持总参数量的同时显著降低推理成本
sources:
  - raw/Gemma4完全指南.pdf
updated: 2026-05-20
---

# 概念 · MoE（Mixture-of-Experts）

## 定义

**MoE** 是一种模型架构，**让大模型在保持总参数量的同时显著降低推理成本**。

### 类比

> **Dense 模型像一个全能选手。** 每次接到任务，不管是写代码还是翻译，**所有参数都会被激活**，全部参与运算。
>
> **MoE 模型像一个专家团队。** 团队里有 128 个专家（加 1 个共享专家），但**每次处理一个 token，只派 8 个最合适的专家出场**。其他 120 个专家在休息。
> —— [[Gemma4完全指南]] §02

## Dense vs MoE 对比

| 维度 | Dense | **MoE** |
|---|---|---|
| 参数激活 | **全部** | **稀疏激活**（每 token 只用一部分） |
| 推理速度 | 慢（总参数 = 计算量） | **快**（激活参数 = 计算量） |
| 显存占用 | 高 | **较低**（相对同性能 Dense） |
| 模型文件 | 等于总参 | **仍然很大**（所有专家都要加载） |
| 训练 | 直接 | **更复杂** |

> MoE 的优势：**推理快、显存占用低**（相对于同性能的 Dense 模型）、适合资源受限的环境
>
> MoE 的代价：**模型文件仍然很大**（因为 128 个专家都要加载）、**训练更复杂**、某些任务上可能不如同参数量的 Dense

## [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] 26B-A4B 实例

[[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] 的 26B-A4B 是 MoE 在 2026 年的典型实例：

| 项 | 数据 |
|---|---|
| 专家总数 | **128 + 1 共享专家** |
| 每 token 激活专家 | **8 个最合适的** |
| **总参数** | 25.2B |
| **激活参数** | **3.8B**（每 token）|
| 实际推理成本 | **接近 4B Dense 模型** |
| 实际效果 | **接近 30B Dense 模型** |

> 用不到 4B 的推理成本，跑出接近 30B 模型的效果。
> —— [[Gemma4完全指南]] §02

## 在 Gemma 4 家族中的位置

| 型号 | 架构 |
|---|---|
| E2B | Dense + PLE |
| E4B | Dense + PLE |
| **26B-A4B** | **MoE** |
| 31B | 纯 Dense |

[[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] 是 Google 第一次在 Gemma 主线中采用 MoE 架构（之前都是 Dense）。

## 与本地部署的关系

详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_本地AI部署]]。

> 对本地部署来说，MoE 是个好消息。
> 因为你关心的是**推理速度和生成质量**，而不是训练成本。
> 26B-A4B 的模型文件虽然比 E4B 大，**但推理时实际计算量只比 E4B 大一点，效果却好得多**。

## 为什么 MoE 是 2026 年的主流方向

- **大模型推理成本**是核心瓶颈（模型越来越大但用户越来越多）
- **MoE 提供了"鱼和熊掌兼得"的路径**：用大模型的容量 + 小模型的推理成本
- 多家公司都在用：[[3-资源 Resources/AI Digest wiki/公司/公司_Google]]（Gemma 4 26B-A4B）、其它前沿模型也在采用类似思路

## 局限

> 某些任务上**可能不如同参数量的 Dense 模型**。
>
> 原因：每个专家只看到部分数据，全局推理能力可能受限。

**因此 Google 同时保留了纯 Dense 的 31B 型号**，用于对推理质量要求最高的场景。

## 关联实体

- [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] · 26B-A4B 使用 MoE
- [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] · MoE 在 Gemma 主线的引入方

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_本地AI部署]] · MoE 是本地大模型部署的关键

## 关联来源

- [[Gemma4完全指南]] · §02

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_MoE|AI Digest · 概念_MoE]](从 AI Digest items 自动提取的反链)

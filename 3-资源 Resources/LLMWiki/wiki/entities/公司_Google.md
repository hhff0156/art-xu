---
type: entity
tags:
  - 公司
  - google
  - ai-公司
  - 开源
summary: Gemma 系列开源模型出品方，两年四代演进，2026 年 4 月 Gemma 4 升级为 Apache 2.0
sources:
  - raw/Gemma4完全指南.pdf
updated: 2026-05-20
---

# 公司 · Google

> [!info] 在本知识库中的角色
> Google 是**开源 LLM 路线**的代表之一，与 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]]（闭源）和 [[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]]（开源后训练）形成三角对照。

## AI 主要产品

| 产品 | 状态 |
|---|---|
| **Gemini 系列** | 闭源 API（旗舰，本知识库未深入） |
| **[[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]] 系列** | **开源**（本知识库的关注点）|
| AI Edge Gallery | Android 端 Gemma 4 App |

## Gemma 开源路线（两年四代）

| 时间 | 版本 | 关键改变 |
|---|---|---|
| 2024-02 | Gemma 1 | 2B/7B，技术验证 |
| 2024-06 | Gemma 2 | 9B/27B，"知识密度" |
| 2025-03 | Gemma 3 | 多模态 + 128K |
| 2025-06 | Gemma 3n | PLE 架构 + 音频 |
| **2026-04** | **Gemma 4** | **四型号 + 256K + MoE + Apache 2.0** |

详见 [[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]] / [[Gemma4完全指南]]。

## 开源路线的演进

> **Google 做开源 LLM 这件事，走了两年多弯路。**
>
> 在 Gemma 1 之前，开源 LLM 基本是 Meta 在主导（Llama 系列），Google 的态度一直是"我有 Gemini，为什么要开源"。
>
> Gemma 1 是 Google 的第一次试水，更像 benchmark 项目。
> Gemma 4 是第一次真正的产品线。

## 关键节点：Apache 2.0

[[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]] 把许可证从 **Gemma License** 升级到 **Apache 2.0**：

| | Gemma License（旧） | **Apache 2.0**（新） |
|---|---|---|
| 商用 | 允许但有条款 | **自由** |
| 模型输出训练其它模型 | **禁止** | **允许** |
| 集成 / 修改 / 再分发 | 有限制 | **基本无限制** |

**意义**：开源模型路线**对开源社区和企业用户更友好**。

## 三家 AI 公司路线对比

| | [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] | **Google** | [[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]] |
|---|---|---|---|
| **模式** | 闭源 + 订阅 | **闭源 Gemini + 开源 Gemma 双线** | 开源 + 后训练 |
| **代表产品** | [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] / [[3-资源 Resources/LLMWiki/wiki/entities/模型_Claude_Opus_4.7]] | Gemini / **[[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]]** | [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] |
| **安全立场** | 强 [[3-资源 Resources/AI Digest wiki/概念/概念_负责任扩展政策\|RSP]] + [[3-资源 Resources/AI Digest wiki/概念/概念_Claude宪法\|宪法]] | 标准内容策略 + 开源责任分担 | 明确不审查 |
| **核心战略** | **价值对齐 + 透明度** | **生态分层** | **用户控制优先** |
| **可达性** | 仅 API | API + 完全本地 | 完全本地 |

## 与 Anthropic 的关键差异

Google **走双线**：
- **Gemini 闭源**做旗舰
- **Gemma 开源**做生态

Anthropic 几乎只做闭源。

> 这是 2026 年 AI 公司路线的最重要分化之一：
> - 闭源 only（Anthropic）
> - 双线（Google）
> - 开源 only（Nous Research / Meta）

## Day-0 集成生态

Google 在 Gemma 4 发布当天就铺好了**本地 Agent 接入路径**：

| 集成对象 | 来源 |
|---|---|
| [[3-资源 Resources/LLMWiki/wiki/entities/产品_OpenClaw]] | Hugging Face 发布博客原文 |
| [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] | 同上 |
| Open Code | 同上 |
| Pi | 同上 |

详见 [[Gemma4完全指南]] §06。

## AI Edge Gallery

Google 提供 Android App，**手机上装个 App 就能跑 Gemma 4**。
- 不用 Root
- 不用配环境
- 不用命令行

> 对普通用户来说，这可能是门槛最低的 LLM 体验方式。

## 来自的来源

- [[Gemma4完全指南]] · §01 + §06

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/模型_Gemma_4]] · 主要产品
- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Anthropic]] · 路线对比
- [[3-资源 Resources/LLMWiki/wiki/entities/公司_Nous_Research]] · 路线对比

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_MoE]] · Gemma 4 26B-A4B 使用
- [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]] · Gemma 4 主要使用方式

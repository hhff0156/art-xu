---
type: source
tags:
  - gemma
  - 开源模型
  - 本地部署
  - google
  - 端侧ai
summary: 花叔撰写的 Gemma 4 中文完全指南，42 页 8 章，覆盖 Gemma 进化史、四个型号选型、本地部署、OpenClaw 接入、端侧场景
sources:
  - raw/Gemma4完全指南.pdf
updated: 2026-05-20
---

# Gemma 4 完全指南 — 从入门到本地部署

> [!info] 来源信息
> - **书名**：Gemma 4 完全指南 — 从入门到本地部署
> - **作者**：[[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]
> - **版本**：v1.0.0
> - **发布**：2026-04-03 (build #0)
> - **涵盖型号**：**E2B / E4B / 26B-A4B / 31B**
> - **架构**：Dense + MoE · 多模态 · 256K 上下文
> - **许可证**：**Apache 2.0**
> - **总页数**：42 页 · 8 章 · 3 个 Part
> - **资料来源**：Google 官方文档 + Hugging Face + 本地实测

## 在橙皮书系列中的位置

| 书 | 主题 |
|---|---|
| [[Claude-Code从入门到精通]] | 交互式编码 |
| [[Claude-Code源码解析]] | Claude Code 设计决策 |
| [[Claude-Opus4.7-System-Card]] | Anthropic 旗舰模型 |
| [[Hermes-Agent从入门到精通]] | 自主后台 Agent |
| [[OpenClaw完全指南]] | 自托管多渠道 Agent |
| [[Obsidian-AI第二大脑]] | 知识管理 |
| **本书** | **开源端侧模型 + 本地 AI 后端** |

## 本书引入的新维度

| 视角 | 本知识库中的位置 |
|---|---|
| **闭源旗舰** | [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.7]]（[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]）|
| **开源端侧** | **[[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]]（[[3-资源 Resources/AI Digest wiki/公司/公司_Google]]）** ← 本书填补 |
| **开源后训练** | Hermes 模型家族（[[3-资源 Resources/AI Digest wiki/公司/公司_Nous_Research]]）|

## 核心论点

1. **Google 花两年从 benchmark 项目走到产品线**（Gemma 1 → 4，2024.02 ~ 2026.04）
2. **Gemma 4 = 第一个让花叔觉得"真的可以用"的版本** —— 性能 + 多模态 + 长上下文 + 本地友好 + 开放许可拧到一起
3. **许可证从 Gemma License 换成 [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署|Apache 2.0]]**（关键节点）
4. **四个型号覆盖全场景**：从手机到工作站
5. **本地模型的真正用法不是聊天，是当你自己的私有 AI 后端**
6. **Day-0 集成 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]]** —— Hugging Face 发布博客明确提及

## 章节速览

| 章节 | 核心产出 |
|---|---|
| **Part 1：认识 Gemma** | |
| §01 Gemma 进化史 | Gemma 1 → 2 → 3 → 3n → 4，两年四代 |
| §02 全家福 | 四型号详细对比 + Dense vs MoE + PLE 技术 |
| **Part 2：本地部署** | |
| §03 你的电脑能不能跑 | 硬件要求 |
| §04 Ollama 部署实战 | 最省事的方案 |
| §05 LM Studio + llama.cpp | GUI / 精细控制 |
| **§06 接入 OpenClaw 和龙虾产品** | **本地 Agent 完整路径** |
| **Part 3：用起来** | |
| **§07 端侧模型的黄金场景** | 隐私文档 / 代码 / 本地知识问答 / 多模态 / 本地 Agent |
| §08 进阶玩法与调优 | LoRA 微调 / 多模型协作 / 量化技巧 |

## Gemma 时间线（§01 重点）

```
2024-02   Gemma 1（2B/7B）          ─── 技术验证，benchmark 项目
2024-06   Gemma 2（9B/27B）         ─── 知识密度跳升，27B 段补位
2025-03   Gemma 3（1B/4B/12B/27B）  ─── 多模态 + 128K 上下文
2025-06   Gemma 3n（E2B/E4B）       ─── PLE 架构 + 音频支持
2026-04   Gemma 4（E2B/E4B/26B-A4B/31B）  ─── 真正的产品线 + Apache 2.0
```

## Gemma 4 四个型号（§02 重点）

| 型号 | 有效参数 | 总参数 | 上下文 | 架构 | 音频 | 定位 |
|---|---|---|---|---|---|---|
| **E2B** | 2.3B | 5.1B | 128K | Dense + PLE | ✅ | 手机/嵌入式 |
| **E4B** | 4.5B | 8B | 128K | Dense + PLE | ✅ | 消费级 |
| **26B-A4B** | 3.8B 激活 | 25.2B | **256K** | **MoE**（128+1 专家）| ❌ | 笔记本 |
| **31B** | 31B | 31B | 256K | 纯 Dense | ❌ | 工作站 |

**E** = Effective（有效参数）；**A4B** = 每 token 激活约 4B 参数。

## 关键引文

> **本地模型不是要替代云端 AI，是你的私人后备力量。**
> —— [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]]

> **你不需要它是最聪明的模型。你需要它是你自己的。**

> Hugging Face Gemma 4 发布博客原话：
> **We worked on making sure the new models work locally with agents like openclaw, hermes, pi, and open code.**

> 这才是本地模型该有的用法。不是拿它和 Claude 比谁聊天更聪明，**是把它当成你自己的私有 AI 后端**。

## 关键数据

| 指标 | 数据 |
|---|---|
| 26B-A4B 在 LiveCodeBench v6 | **77.1%** |
| 26B-A4B Codeforces ELO | **1718** |
| E2B 在树莓派 5 | **133 tok/s prefill / 7.6 tok/s 生成** |
| E2B 内存占用 | **<1.5GB** |
| Gemma 1 → 4 间隔 | 约 2 年 |

## 端侧黄金场景（§07）

1. **隐私文档**（发票/合同/体检报告，律师/会计场景）—— Google model card 主打 Document/PDF parsing/OCR
2. **代码助手**（不泄露/不花钱/离线）—— Continue / JetBrains AI Assistant + localhost
3. **本地知识问答**（256K 上下文可直接塞 10 万字技术手册）
4. **多模态**（OCR / UI 理解 / 产品标签 / 报错截图 / 屏幕录像分帧）
5. **本地 Agent**（固定流程 + 固定工具集 + 重复执行，绕开 API 费用 + rate limit）

## 接入 [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 的三条路径（§06）

| 路径 | 后端 | OpenClaw 配置 base_url |
|---|---|---|
| 1 | Ollama | `http://localhost:11434/v1` |
| 2 | llama.cpp | `http://localhost:8080/v1` |
| 3 | LM Studio | `http://localhost:1234/v1` |

> **配置的核心就一件事：把 API endpoint 指向本地。**

详见 [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]]。

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] · 作者
- [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] · 出品方
- [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] · 主角
- [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] · 主要接入对象
- [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] · 另一接入对象

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_MoE]] · Mixture-of-Experts 架构
- [[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署]] · Ollama/llama.cpp/LM Studio
- [[3-资源 Resources/AI Digest wiki/概念/概念_grep_vs_RAG]] · 256K 上下文 → 进一步弱化 RAG

## 关联比较

- [[闭源旗舰_vs_开源端侧模型]]

## 关联其它来源

- [[Claude-Opus4.7-System-Card]] · 闭源旗舰对比
- [[OpenClaw完全指南]] · §06 直接对应

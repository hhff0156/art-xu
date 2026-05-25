---
type: concept
tags:
  - 概念
  - 本地部署
  - ollama
  - llama.cpp
  - lm-studio
  - 私有ai
summary: 通过 Ollama/llama.cpp/LM Studio 在本地运行开源模型，作为自己的私有 AI 后端
sources:
  - raw/Gemma4完全指南.pdf
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/OpenClaw完全指南.pdf
  - raw/Obsidian-AI第二大脑.pdf
  - raw/Polymarket完全指南.pdf
updated: 2026-05-20
---

# 概念 · 本地 AI 部署

## 定义

**本地 AI 部署** 是通过 **Ollama / llama.cpp / LM Studio** 等工具，**在自己的设备上运行开源模型（如 [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]]），并通过 OpenAI 兼容 API 提供给其它工具调用**。

## 核心理念

> **本地模型不是要替代云端 AI，是你的私人后备力量。**
>
> 不是拿它和 Claude 比谁聊天更聪明，**是把它当成你自己的私有 AI 后端**。
>
> 免费、本地、不传数据、随时可用。
> —— [[Gemma4完全指南]] §06

> **你不需要它是最聪明的模型。你需要它是你自己的。**

## 三个主流本地运行时

| 工具 | 类型 | 适合 | OpenAI 兼容 API 端口 |
|---|---|---|---|
| **Ollama** | CLI | **最省事**（装好就用） | `localhost:11434/v1` |
| **llama.cpp** | CLI / server | 精细控制（GPU 层数 / 线程） | `localhost:8080/v1` |
| **LM Studio** | GUI | **喜欢图形界面**的用户 | `localhost:1234/v1` |

**三个都提供标准的 OpenAI 兼容 API**，**任何支持这个格式的工具都能接入**。

## OpenAI 兼容 API 的意义

> Ollama、LM Studio、llama.cpp 提供的都是**标准的 OpenAI 兼容 API**。
> 所以**任何支持这个格式的工具都能接入你的本地 Gemma 4**：

| 工具 | 类型 | 接入方式 |
|---|---|---|
| [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] | Agent 框架 | Settings 中修改 API endpoint |
| [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] | 本地 AI 助手 | 配置 OpenAI 兼容 API |
| Open Code | AI 编程助手 | 设置 `base_url` 指向本地 |
| Continue.dev | IDE 插件 | `config.json` 添加本地模型 |
| **任何 OpenAI SDK 应用** | 自定义 | 仅需修改 `base_url` |

## 配置实例：[[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] 接 Gemma 4

```json
// ~/.openclaw/openclaw.json
{
  "providers": {
    "local-gemma": {
      "base_url": "http://localhost:11434/v1",
      "model": "gemma4:26b-a4b",
      "api_key": "not-needed"
    }
  }
}
```

> 本地模型不需要真的 API key，但有些客户端要求这个字段存在，**随便填一个字符串就行**。

## 完整工作流

```
启动 Ollama
  → Gemma 4 加载
  → API 在 localhost:11434
  → OpenClaw 连接 API
  → 用自然语言下达任务
```

## 端侧黄金场景（5 类）

[[Gemma4完全指南]] §07 总结：

| # | 场景 | 价值 |
|---|---|---|
| 1 | **隐私文档**（发票/合同/体检/银行流水）| **数据不离开硬盘** |
| 2 | **代码助手** | 不泄露代码 / 不花钱 / 离线可用 |
| 3 | **本地知识问答** | 256K 上下文可直接塞 10 万字文档 |
| 4 | **多模态**（OCR / UI 理解 / 报错截图 / 屏幕录像）| 本地处理 |
| 5 | **本地 Agent**（固定流程 + 重复执行）| 绕开 API 费用 + rate limit |

## 三选哪个

| 你是 | 选 |
|---|---|
| 不想折腾 | **Ollama** |
| 要精细控制推理参数 | **llama.cpp** |
| 喜欢 GUI | **LM Studio** |

## Day-0 集成（来自 [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] / [[3-资源 Resources/AI Digest wiki/公司/公司_Nous_Research]] 等）

[[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] 在发布当天就和主流本地 Agent 框架完成集成：

> **We worked on making sure the new models work locally with agents like openclaw, hermes, pi, and open code.**
> —— Hugging Face Gemma 4 发布博客

**Day-0 集成不是社区折腾出来的，是 Google + Hugging Face 有意为之**。

## 与云端 AI 的关系（互补而非替代）

| 场景 | 推荐 |
|---|---|
| 高质量对话、复杂推理 | **云端**（[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]] / Claude / GPT） |
| 私密数据处理 | **本地**（[[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] + Ollama） |
| 重复批量任务 | **本地**（绕开 API 费用） |
| 移动端 / 离线 | **本地**（[[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] E2B 在树莓派 5 上跑） |
| 学习实验 | **本地**（可以调 temperature/system prompt 自由观察） |

## 与 [[3-资源 Resources/AI Digest wiki/人物/人物_花叔]] 多模型策略的对应

[[OpenClaw完全指南]] §30 推荐的混合模型策略：

| 角色 | 模型 | 月成本 |
|---|---|---|
| 主力 | Claude Sonnet | $3/M |
| 日常 | DeepSeek-V3 | $0.14/M |
| 心跳 | **Gemini Flash 免费额度** 或 **本地 Ollama** | $0 |
| Fallback | Sonnet → Haiku → DeepSeek | $0.14-$3/M |

**本地 Ollama 在这个策略中扮演"零成本心跳"角色**。

## 关联实体

- [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] · 主要本地模型
- [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] · 主要接入对象
- [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] · 另一接入对象

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_MoE]] · 26B-A4B 让本地大模型成为可能的关键架构
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_grep_vs_RAG]] · 256K 本地上下文进一步弱化 RAG 需求

## 本地 Agent 的真实战场：[[3-资源 Resources/AI Digest wiki/产品/产品_Polymarket]]

[[Polymarket完全指南]] §07 揭示了本地 Agent 的**真实金钱博弈场景**：

> [[3-资源 Resources/AI Digest wiki/产品/产品_OpenClaw]] / [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] 接 [[3-资源 Resources/AI Digest wiki/模型/模型_Gemma_4]] 本地后端，**24/7 在 Polymarket 上自动交易**。
>
> 排行榜前 20 中 **14 个是 Bot**。

### 为什么本地 Agent 在这里有独特优势

| 优势 | 详情 |
|---|---|
| **零 API 费用** | Bot 24/7 跑，每天几百次推理也不花钱 |
| **零 rate limit** | 不会撞 OpenAI / Anthropic 的速率限制 |
| **零数据传出** | 交易策略不上传第三方 |
| **极低延迟** | 100ms 以下 Bot 吃掉 73% 套利利润 |

### ⚠️ 风险警示

> **Bot 不是印钞机，它只是把你的策略执行得更快更精确。如果策略本身是错的，Bot 只会让你亏得更快。**
>
> **92.4% 钱包亏损**（包含大量 AI Agent 钱包）。

详见 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_AI交易Bot]]。

## 关联来源

- [[Gemma4完全指南]] · §04 / §05 / §06 / §07（本地部署主章）
- [[Hermes-Agent从入门到精通]] · 本地 LLM 接入选项
- [[OpenClaw完全指南]] · §30 成本控制中的本地选项
- [[Obsidian-AI第二大脑]] · §09 本地 AI 方案章节
- [[Polymarket完全指南]] · §07（本地 Agent 真实战场 + 风险）

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_本地AI部署|AI Digest · 概念_本地AI部署]](从 AI Digest items 自动提取的反链)

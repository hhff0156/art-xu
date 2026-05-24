---
created: 2026-05-20
updated: 2026-05-20
type: overview
tags:
  - llm
  - 学习路线
  - 路线图
summary: 从基础到进阶的 LLM 学习路线，按阶段给出目标、关键概念与对应的 Vault 笔记入口
placeholder_links: true
---

# LLM 学习路线

> [!info] 这是什么
> 一份个人 LLM 学习地图：按阶段拆分目标，并尽量链到本 Vault 中已有的笔记。**斜体占位链接**表示尚未实化的页面，需要后续在 `LLMWiki-Release-v1.0/wiki/` 下按 [[LLMWiki-Release-v1.0/TheSchema|TheSchema]] 约定创建。

> [!tip] 阅读方式
> - ✅ = 当前 Vault 中已有的笔记
> - ⏳ = 推荐建立的占位笔记（点击会让 Obsidian 询问是否创建）
> - 📖 = 推荐外部资料类型（暂无内部笔记）

---

## 📍 阶段 0：环境与工作流

> [!todo] 阶段目标
> 把"读 / 记 / 链"的工作流跑通，让后续学习能够沉淀为可复利的知识层。

- [ ] 熟悉 Obsidian 基本操作
  - ✅ [[obsidian 从 0 到熟悉]]
  - ✅ [[学习 Obsidian]]
- [ ] 理解本 Vault 的约定
  - ✅ [[CLAUDE]]（PARA + Obsidian 工作规范）
  - ✅ [[LLMWiki-Release-v1.0/TheSchema|TheSchema]]（Wiki 子项目的页面规范）
- [ ] 维护好导航入口
  - ✅ [[首页]]

---

## 📍 阶段 1：基础知识（数学 & 机器学习底座）

> [!todo] 阶段目标
> 能够理解 LLM 论文里大部分的数学符号与 ML 基础术语；可用 PyTorch 写出一个最小可运行的训练循环。

**关键主题**：
- 线性代数：矩阵乘法、SVD、特征值
- 概率与统计：分布、最大似然、贝叶斯
- 微积分：偏导、链式法则、梯度下降
- 机器学习基础：损失函数、过拟合、正则化、Train/Val/Test
- 深度学习入门：MLP、反向传播、激活函数、优化器

**Vault 笔记入口**：
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_反向传播]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_梯度下降]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_交叉熵损失]]*
- 📖 推荐资料：3Blue1Brown 神经网络系列、《深度学习》（花书）前几章

---

## 📍 阶段 2：Transformer 与现代 LLM 架构

> [!todo] 阶段目标
> 能够画出 Transformer 完整结构图，解释 Attention 公式每一项的含义；能跑通 nanoGPT 或类似 demo。

**关键主题**：
- Token 化：BPE / WordPiece / SentencePiece
- Embedding 与位置编码（绝对、相对、RoPE）
- Self-Attention：Q/K/V、Multi-head、Masked Attention
- Transformer Block：LayerNorm / Residual / FFN
- 训练范式：Causal LM / Masked LM / Seq2Seq
- 主流家族：GPT / LLaMA / Qwen / Mistral

**Vault 笔记入口**：
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_Transformer]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_Self-Attention]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_Tokenization]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_位置编码]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/comparisons/GPT_vs_LLaMA]]*
- 📖 推荐资料：原始论文 *Attention Is All You Need*、Karpathy nanoGPT 视频

---

## 📍 阶段 3：训练与微调

> [!todo] 阶段目标
> 理解从预训练 → SFT → RLHF/DPO 的完整流水线;能在小模型上完成一次微调实验。

**关键主题**:
- 预训练:数据清洗、Scaling Laws、训练目标
- SFT(Supervised Fine-Tuning):指令数据、Chat 模板
- RLHF / DPO / RLAIF 的差异与权衡
- 高效微调:LoRA / QLoRA / Adapter / Prefix Tuning
- 评估:Benchmark、MT-Bench、人工评测

**Vault 笔记入口**:
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_SFT]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_RLHF]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_DPO]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_LoRA]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/comparisons/RLHF_vs_DPO]]*

---

## 📍 阶段 4:推理与部署

> [!todo] 阶段目标
> 能在本地跑起一个开源模型(LLaMA / Qwen / Mistral),理解推理性能的关键瓶颈。

**关键主题**:
- 推理框架:llama.cpp / vLLM / TGI / SGLang
- 量化:FP16 / INT8 / INT4 / GGUF / AWQ / GPTQ
- KV Cache、PagedAttention、Speculative Decoding
- 服务化:批处理、流式输出、并发
- 硬件:GPU / Apple Silicon / CPU 推理

**Vault 笔记入口**:
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_KV_Cache]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_量化]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/comparisons/vLLM_vs_llama_cpp]]*

---

## 📍 阶段 5:应用层(Prompting / RAG / Agent)

> [!todo] 阶段目标
> 能用 LLM 搭建实际应用:从 Prompt Engineering 到 RAG 到多步 Agent。

**关键主题**:
- Prompt Engineering:Few-shot、Chain-of-Thought、ReAct
- 上下文工程:长上下文管理、Prompt Caching
- RAG:Embedding、向量数据库、检索策略、重排
- Tool Use / Function Calling
- Agent:ReAct、Reflection、Multi-Agent、记忆机制
- 评估与可观测性:trace、日志、回放

**Vault 笔记入口**:
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_Prompt_Engineering]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_RAG]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_Agent]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/concepts/概念_Tool_Use]]*

---

## 📍 阶段 6:前沿与延伸

> [!todo] 阶段目标
> 跟踪前沿,形成自己的判断;在某一个细分方向上具备深入研究的能力。

**关键主题**:
- 多模态:VLM、Audio LM、视频理解
- 长上下文:位置编码外推、Ring Attention
- 推理增强:o1 风格的 RL、自我对弈
- 安全与对齐:越狱、红队、Constitutional AI
- 经济与生态:开闭源之争、scaling 的边际收益

**Vault 笔记入口**:
- ⏳ *[[LLMWiki-Release-v1.0/wiki/overview/主题_多模态_综述]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/overview/主题_长上下文_综述]]*
- ⏳ *[[LLMWiki-Release-v1.0/wiki/overview/主题_LLM安全_综述]]*

---

## 🔗 相关索引

- 首页:[[首页]]
- Wiki 规范:[[LLMWiki-Release-v1.0/TheSchema|TheSchema]]
- Wiki 索引:[[LLMWiki-Release-v1.0/wiki/index|wiki/index]] *(当前为空)*

> [!note] 维护建议
> 1. 每完成一个阶段,把对应的 ⏳ 占位逐步实化为正式 wiki 页面(按 [[LLMWiki-Release-v1.0/TheSchema|TheSchema]] 的页面格式)。
> 2. 实化后,把本文的 ⏳ 改成 ✅,并在 [[LLMWiki-Release-v1.0/wiki/log|wiki/log]] 追加记录。
> 3. 跨阶段的对比(如 RLHF vs DPO)归到 `wiki/comparisons/`,综述类归到 `wiki/overview/`。

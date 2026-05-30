---
type: ai-entity
category: 概念
name: Fine-tuning
slug: 概念_Fine-tuning
aliases: [Fine-tune, 微调, 模型微调, SFT, Full Fine-tuning]
status: minimal-content
created: 2026-05-25
last_updated: 2026-05-26
tags: [ai-digest, 概念, 训练范式, peft]
placeholder_links: true
---

# Fine-tuning(微调)

类别:**概念** · 让通用大模型适配特定任务/领域/风格的训练范式

## TL;DR
在**已预训练好的大模型**基础上,用**少量特定领域数据继续训练**,让模型「岗前培训」式地学到行业知识、业务规则或表达风格。是 Prompt → RAG → Fine-tuning → Pre-train 这条 ROI 阶梯上的第三档,**改动模型权重**,比 Prompt/RAG 成本高但效果更稳定。

## 关键事实

| 维度 | 内容 |
|---|---|
| **是否改权重** | ✅ 是(区别于 Prompt / RAG) |
| **主流方案** | LoRA / QLoRA(参数高效微调 PEFT 的事实标准) |
| **典型成本** | LoRA 单卡可训,Full FT 需 8×A100 80G 起步(70B 模型) |
| **典型场景** | 垂直领域(法律 / 医疗 / 金融)、品牌话术、内部代码风格、小模型替代大模型、**联邦基础模型上的主权式微调([[产品_Tapestry]] 范式)** |
| **核心风险** | 灾难性遗忘、过拟合、评测集污染 |

## 主要类型

- **Full Fine-tuning**:更新全部参数,效果上限最高,成本最高
- **LoRA / QLoRA**:只训练低秩旁路矩阵,**便宜 + 快 + 可热切换**,主流选择
- **Instruction Fine-tuning**:用「指令-回答」对训练,让模型「会听话」
- **RLHF**:严格说是另一种范式,常作为微调后的对齐补充

## ROI 阶梯(选型口诀)

> **能 Prompt 就别 RAG,能 RAG 就别 Fine-tune,能 Fine-tune 就别 Pre-train。**
> 成本逐级上升,改动逐级加深 —— Fine-tuning 是「最后一公里」工具,不是银弹。

## 新兴用例:主权式微调(2026-05-26)

[[人物_Yann_LeCun]] 在 [[产品_Unsupervised_Learning]] Ep 86 推 [[产品_Tapestry]] —— 一个**联邦式基础模型**平台:各国和社区贡献的不是数据,而是**参数向量**,汇成一个全球共识模型;任何人/任何国家都可以在这个共识模型上 fine-tune 出符合自己**语言、文化、价值体系、政治现实**的本地版本。背后动机是「主权」:大多数既不属于美国也不属于中国的国家,不希望本国公民的信息来源被一个加州或深圳训练出来的模型「洗脑」。

这把 fine-tuning 的角色从「企业垂直化工具」拓展到「**国家级文化/政治本地化机制**」,与 [[模型_Gemma_4]] 等开源端侧模型 + 各地 SFT 的潮流是同一脉。

## 关联

- [[模型微调与 LoRA]] · **完整教程**(10 张 slides,涵盖 SFT / LoRA / QLoRA / DoRA / 企业落地全流程)
- [[RLHF 与模型对齐]] · 微调后的对齐范式
- [[Context Engineering 上下文工程]] · ROI 阶梯第一档(Prompt)
- [[大模型应用完整心智模型 v2]] · 整体心智地图
- [[LLM 的发展历程 2017—2026]] · 微调技术演进的历史脉络

## 来源

- 2026-05-25 用户对话提问「fine-tune 什么意思」,首次在 wiki 沉淀为概念卡片
- 2026-05-25 [[人物_Garry_Tan]] 在 [[公司_Thinking_Machines]] 平台上 fine-tune [[模型_Qwen3.5-397B]],提出「快+好用的多模态 fine-tuning」是惊艳级个人 AI 的解锁点 —— 见 [[2026-05-25 AI Builders Digest]]
- 2026-05-26 [[人物_Yann_LeCun]] 在 [[产品_Unsupervised_Learning]] Ep 86 提出「主权式微调」愿景([[产品_Tapestry]] 范式) —— 见 [[2026-05-26 AI Builders Digest]]

## 待补充

- [ ] DoRA / VeRA / LongLoRA 等 LoRA 家族变体的独立条目
- [ ] 企业落地的真实数据集大小经验值
- [ ] 与 [[概念_Continual_Learning]] 的边界划分
- [ ] 权威外部链接(Hugging Face PEFT 文档、Anthropic / OpenAI Fine-tuning 文档)

---

> 创建于 **2026-05-25** · 由用户主动提问驱动入链 · 遵循 [[AI Digest 链接命名规范]] §2 命名约定

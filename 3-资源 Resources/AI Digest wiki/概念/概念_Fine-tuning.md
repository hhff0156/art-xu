---
type: ai-entity
category: 概念
name: Fine-tuning
slug: 概念_Fine-tuning
aliases: [Fine-tune, 微调, 模型微调, SFT, Full Fine-tuning]
status: minimal-content
created: 2026-05-25
last_updated: 2026-05-25
tags: [ai-digest, 概念, 训练范式, peft]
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
| **典型场景** | 垂直领域(法律 / 医疗 / 金融)、品牌话术、内部代码风格、小模型替代大模型 |
| **核心风险** | 灾难性遗忘、过拟合、评测集污染 |

## 主要类型

- **Full Fine-tuning**:更新全部参数,效果上限最高,成本最高
- **LoRA / QLoRA**:只训练低秩旁路矩阵,**便宜 + 快 + 可热切换**,主流选择
- **Instruction Fine-tuning**:用「指令-回答」对训练,让模型「会听话」
- **RLHF**:严格说是另一种范式,常作为微调后的对齐补充

## ROI 阶梯(选型口诀)

> **能 Prompt 就别 RAG,能 RAG 就别 Fine-tune,能 Fine-tune 就别 Pre-train。**
> 成本逐级上升,改动逐级加深 —— Fine-tuning 是「最后一公里」工具,不是银弹。

## 关联

- [[模型微调与 LoRA]] · **完整教程**(10 张 slides,涵盖 SFT / LoRA / QLoRA / DoRA / 企业落地全流程)
- [[RLHF 与模型对齐]] · 微调后的对齐范式
- [[Context Engineering 上下文工程]] · ROI 阶梯第一档(Prompt)
- [[大模型应用完整心智模型 v2]] · 整体心智地图
- [[LLM 的发展历程 2017—2026]] · 微调技术演进的历史脉络

## 来源

- 2026-05-25 用户对话提问「fine-tune 什么意思」,首次在 wiki 沉淀为概念卡片

## 待补充

- [ ] DoRA / VeRA / LongLoRA 等 LoRA 家族变体的独立条目
- [ ] 企业落地的真实数据集大小经验值
- [ ] 与 [[概念_Continual_Learning]] 的边界划分
- [ ] 权威外部链接(Hugging Face PEFT 文档、Anthropic / OpenAI Fine-tuning 文档)

---

> 创建于 **2026-05-25** · 由用户主动提问驱动入链 · 遵循 [[AI Digest 链接命名规范]] §2 命名约定

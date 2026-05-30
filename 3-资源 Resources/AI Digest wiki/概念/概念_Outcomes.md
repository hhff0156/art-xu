---
type: ai-entity
category: 概念
name: Outcomes
slug: 概念_Outcomes
status: minimal-content
created: 2026-05-24
last_updated: 2026-05-24
reference_count: 7
tags: [ai-digest, 概念, minimal-content, anthropic]
placeholder_links: true
---

# Outcomes

类别:**概念**

## TL;DR
[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 在 2026-05-06 给 [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]] 推出的**成功评估机制**:用户写一份描述「什么算成功」的 rubric,由一个独立 grader(拥有自己的 context window,不会被 agent 推理污染)对每个输出打分并指出该改什么。内部 benchmark 中,outcomes 让任务成功率最多提升 10 个百分点(docx +8.4%、pptx +10.1%)。

## 关键事实
- **发布日期**:2026-05-06
- **隶属产品**:[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Managed_Agents]]
- **核心创新**:grader 拥有独立 context window,避免被 agent 推理污染
- **benchmark 提升**:任务成功率最多 +10pp(docx +8.4%、pptx +10.1%)
- **早期用户**:
  - Spiral by Every:lead 跑 [[模型_Claude_Haiku]],把起草任务分发给跑 [[模型_Claude_Opus]] 的 subagent,再用 outcomes 按编辑 rubric 把关
  - Wisedocs:outcomes 评分让文档 review 速度提升 50%

## 关联
- [[概念_Dreaming]] · 同期推出
- [[概念_Multiagent_Orchestration]] · 同期推出

## 来源
- [[2026-05-24 AI Builders Digest]] · 首次在 vault 中被引用

## 待补充
- [ ] rubric 的具体写法 / 模板
- [ ] grader 模型选择与成本
- [ ] 外部权威链接(Anthropic 官方博客)

---

> 创建于 **2026-05-24** · 由 [[AI Digest 链接命名规范]] §4 决策树驱动(出现 ≥ 2 次,补 stub)

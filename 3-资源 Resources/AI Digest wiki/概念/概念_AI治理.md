---
type: ai-entity
category: 概念
name: AI 治理
slug: 概念_AI治理
aliases: [AI Governance, AI治理, 企业AI治理, AI 治理]
status: full-content
created: 2026-05-28
last_updated: 2026-05-28
sources:
  - "[[2026-05-28 讨论纪要-企业落地 治理权限合规集成 builder共识与分歧]]"
  - https://www.anthropic.com/engineering/how-we-contain-claude
reference_count: 4
tags: [ai-digest, 概念, full-content]
placeholder_links: true
---

# AI 治理

类别:**概念** · AI Governance —— 在模型之外,确保 AI / agent 行为「**可控、可审计、可问责**」的那套**制度 + 工程**。

## TL;DR
当模型能力不再是瓶颈,**AI 治理**就成了企业落地的真正门槛。它不是单一技术,而是四件事的合集:**权限/访问控制、合规/安全、系统集成、人审 + 组织流程**。builder 圈的主流共识(见 [[2026-05-28 讨论纪要-企业落地 治理权限合规集成 builder共识与分歧]]):

> [!quote] [[人物_May_Habib]](Writer CEO)
> "Their biggest bottleneck **isn't model performance — it's governance**."
> 〈中文〉企业最大的瓶颈**不是模型性能,而是治理**。

## 为什么治理 = 企业落地的瓶颈
模型够聪明了,卡住落地的是"模型之外"的东西:

- [[人物_Jonathan_Frankle]](Databricks):"the intelligence of the model is typically **not the bottleneck**" —— 难在评估它有没有真做到你要的事。
- [[人物_Ali_Ghodsi]](Databricks):"it's actually the **governance of the data** that's the problem… because of **privacy**" —— 不是拿不到数据,是隐私不让用。
- [[人物_Aaron_Levie]](Box):CEO 容易得 "AI psychosis",只看到 happy-path demo,漏掉上线前 review、核对、接历史数据这"next 10–20 things"。

## 治理的四根支柱(对应讨论纪要 C1–C4)

| 支柱 | 含义 | 代表证据 |
|---|---|---|
| **① 权限 / 访问控制** | agent 能碰什么、以谁的身份碰 | [[人物_Arvind_Jain]] 的"permissions-aware retrieval";Anthropic"凭据不进沙箱";[[人物_Ivan_Burazin]] 的"员工级权限边界" |
| **② 合规 / 安全** | 隐私、审计、防外泄、可靠性 | Ghodsi 的"隐私是墙";Anthropic auto mode 17% 漏报 + postmortem;供应链投毒(guardrails-ai issue) |
| **③ 系统集成** | 接私有数据 / 工具 / 遗留系统 | Anthropic self-hosted sandbox + MCP tunnels;[[人物_Aaron_Levie]] 的 FDE;[[概念_MCP]] |
| **④ 人审 + 组织流程** | review 回路、灰度审计、组织改造 | repo/编辑评审规则;Anthropic 灰度+审计;[[人物_Madhu_Guru]] 的"performative AI mandates"反面教材 |

## 核心原则:结构性 > 行为性
全场最硬的共识——**治理要做进架构(环境层),不能寄望模型"懂事"(模型层)**。越聪明的模型,越不能靠"它做不到"当防线。

> [!important] [[公司_Anthropic]] · containment
> "The **deterministic boundary** is what gets hit when everything probabilistic misses." / "design for containment at the **environment layer first**, then steer behavior at the model layer."
> 〈中文〉当所有概率性防御都失手,真正兜底的是那条**确定性边界**;先在**环境层**做约束,再在模型层调行为。

典型工程化:① 凭据**永不进入沙箱**(Git token 注入 remote、MCP OAuth 存 vault 经 proxy);② 审批分类器**故意 reasoning-blind**(agent 没法用"理由"把它说服);③ 出口(egress)控制挡住"用户即注入向量"的钓鱼外泄。

## 反方与分歧:治理被高估了吗?
不是所有人都认同"治理是头号瓶颈":

- **[[人物_Scott_Wu]]**(Cognition/Devin):**最清晰的反方**——真正的约束是**真实脏任务里的领域知识/能力**("how good at Angular migrations if you've never seen Angular?"),不是治理或集成。
- **[[人物_Clem_Delangue]]**(HuggingFace):瓶颈在**模型适配**(小而专的开源模型),"LLM bubble, not AI bubble"。

> [!note] 关键观察
> "纯靠 scaling 就能吞掉一切"这种强论点,在 2026 年 builder 一手发言里几乎找不到出处;真正的反方是 Wu 这种"**是垂直领域能力、不是治理**"的中间立场。这把"治理是瓶颈"的命题成立度从 ~10 拉到 ~8.5。

## 工程化落地:OSS 控制平面(钱与代码在往这里涌)
GitHub 上正长出一整层"驯服 agent 行为"的基础设施(2026-05-28 `gh` 实测):

- **授权**:open-policy-agent/opa(11.8k★)、cedar-policy/cedar(1.5k★,"策略与代码分离 → 可审计")、permitio/opal(5.5k★,"Four-Perimeter"+每 agent 机器身份)
- **护栏**:guardrails-ai/guardrails(6.9k★,最高赞 issue 竟是其自身**供应链投毒**事件)、NVIDIA-NeMo/Guardrails(6.3k★,把鉴权/SOP 当一等公民)、OWASP LLM Top 10
- **互操作 + 网关**:[[概念_MCP]] servers(86k★)、a2aproject/A2A(24k★,第二高赞 issue 是经典授权漏洞 *confused deputy*)、企业 MCP gateway(archestra/agentgateway 等,"散落的 key 是治理的 non-starter")
- **沙箱**:e2b-dev/E2B(12.4k★,"enterprise-grade agents")、firecracker/gvisor
- ⚠️ 反向信号:MCP 标准化让"集成"商品化、osohq/oso 转闭源 —— 说明**护城河从"能授权"上移到"被托管的合规级治理产品"**。

## 在本 vault 的体现(AI 治理的工程化实证)
本 vault 的 `CLAUDE.md` 本身就是一份 AI 治理规约:**写盘边界(默认禁写区)、canon 特殊保护、治理类"决策/执行/起草"三权分离、跨平台脚本基线**。这正是 builder 们反复强调的"环境层结构性约束 > 模型层自觉"的同构落地。

## 关联实体
- 治理派:[[人物_May_Habib]] · [[人物_Ali_Ghodsi]] · [[人物_Arvind_Jain]] · [[人物_Jonathan_Frankle]]
- 反方:[[人物_Scott_Wu]] · [[人物_Clem_Delangue]]
- 工程:[[公司_Anthropic]] · [[人物_Ivan_Burazin]] · [[概念_MCP]] · [[概念_Sandbox]] · [[概念_Agent]]
- 相关概念:[[概念_AI_Infra垂直化]] · [[概念_IP护城河]]

## 外部链接
- Anthropic · How we contain Claude:https://www.anthropic.com/engineering/how-we-contain-claude
- Anthropic · Scaling Managed Agents:https://www.anthropic.com/engineering/managed-agents
- Permit.io · AI Access Control(Four-Perimeter):https://www.permit.io/ai-access-control

## 在 vault 内的出现
本页被以下笔记引用(Obsidian 反向链接面板自动维护):
- [[2026-05-28 讨论纪要-企业落地 治理权限合规集成 builder共识与分歧]] —— 治理为核心议题
- 人物 stub:[[人物_May_Habib]] / [[人物_Ali_Ghodsi]] / [[人物_Madhu_Guru]]

---

> 手动撰写 · 2026-05-28 · 由 Claudian 从 [[2026-05-28 讨论纪要-企业落地 治理权限合规集成 builder共识与分歧]] 提炼。配套:[[概念_AI_Infra垂直化]] · [[概念_IP护城河]]

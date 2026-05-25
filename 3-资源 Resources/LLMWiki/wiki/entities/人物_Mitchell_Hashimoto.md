---
type: entity
tags:
  - 人物
  - hashicorp
  - terraform
  - harness-engineering
summary: HashiCorp 联合创始人、Terraform 创造者，给 Harness Engineering 命名的人
sources:
  - raw/Hermes-Agent从入门到精通.pdf
  - raw/Claude-Code从入门到精通.pdf
updated: 2026-05-20
---

# 人物 · Mitchell Hashimoto

> [!info] 基本信息
> - **身份**：HashiCorp 联合创始人，Terraform / Vault / Vagrant 创造者
> - **当前项目**：Ghostty（终端模拟器）
> - **角色**：给 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering|Harness Engineering]] 命名的人

## 在本知识库中的角色

Mitchell 是 [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]] 概念的**实际提出者**和"飞轮式 [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md|CLAUDE.md]] 维护"方法论的代表实践者。

## 经典实践

> 他给 Ghostty 搭建 AI 工作流时，**配置文件里的每一行都对应 agent 过去犯过的一次错**。
> **文件是活的，一直在长。**

具体做法（《Harness Engineering》橙皮书记述）：

> 每次 Claude Code Agent 犯一个错，他就在 CLAUDE.md 里加一条规则：
> - 「不要在这个项目里用 any 类型。」
> - 「测试文件放在 `__tests__` 目录下，不要放在 src 里。」
> - 「commit message 用英文，动词开头。」
>
> 一条一条加，几周下来，CLAUDE.md 变成了一份非常详细的项目规范。Agent 从一个什么都不知道的新人，**变成了解项目所有暗规则的老手**。

Mitchell 描述这种感觉："**就像在训练一个新队员**。"

## 与 Hermes 的关系

[[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] 把 Mitchell 的手动方法**自动化**了：

| 维度 | Mitchell 的方式（手动） | [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent\|Hermes]] 的方式（自动） |
|---|---|---|
| 规则来源 | 人观察到问题后手写 | Agent 自己从反馈中提炼 |
| 存储位置 | CLAUDE.md（单个文件） | 多个 Skill 文件 + 记忆数据库 |
| 触发改进 | 人记得要加规则才会加 | 每次使用后自动评估 |
| 跨项目迁移 | 手动复制 CLAUDE.md | Skill 全局生效 |
| 改进速度 | 取决于人的勤快程度 | 持续自动 |

> Mitchell 手动写的规则往往**更精准**（人类对自己需求的认知更清晰）；Hermes 自动总结可能需要调整。但 **Hermes 把门槛降到了零**——不是每个人都有 Mitchell 那样的耐心。

## 关键判断（来自《Harness Engineering》）

Mitchell 的另一个论点（在 [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]] 中详细展开）：

> **如果 junior 开发者不接触代码细节，将来谁来设计 harness？**

他能给 Ghostty 写好 harness，因为**他理解终端模拟器的每个细节**。这种领域知识不能自动获得。

## 来自的来源

- [[Hermes-Agent从入门到精通]] · §01、§03、§17 多次引用
- [[Claude-Code从入门到精通]] · §05 飞轮章节引用
- *Harness Engineering* 橙皮书（未 ingest）

## 关联实体

- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Hermes_Agent]] · 把他的方法论自动化
- [[3-资源 Resources/LLMWiki/wiki/entities/产品_Claude_Code]] · 他日常使用的工具

## 关联概念

- [[3-资源 Resources/AI Digest wiki/概念/概念_Harness_Engineering]] · 给概念命名
- [[3-资源 Resources/AI Digest wiki/概念/概念_CLAUDE_md]] · 飞轮实践代表
- [[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop]] · "junior 开发者"担忧

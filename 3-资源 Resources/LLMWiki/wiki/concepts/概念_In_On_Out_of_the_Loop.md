---
type: concept
tags:
  - 概念
  - 人机协作
  - loop
  - kief-morris
  - 自改进
summary: Kief Morris 提出的人对 Agent 参与程度三层框架，决定了"人造缰绳"vs"Agent 自造缰绳"的边界
sources:
  - raw/Hermes-Agent从入门到精通.pdf
updated: 2026-05-20
---

# 概念 · In / On / Out of the Loop

## 定义

**In / On / Out of the Loop** 是 **Kief Morris** 提出的描述**人对 AI Agent 参与程度**的三层框架。每层都有不同的劳动模式和风险特征。

```
       In the loop      On the loop      Out of the loop
       ───────────      ───────────      ───────────────
       逐行审查           只管缰绳            你说要什么，
       Agent 的输出       不看输出           Agent 全搞定
```

## 三层定义

| 层 | 描述 | 类比 |
|---|---|---|
| **In the loop** | 逐行审查 Agent 的输出 | 紧盯着新员工 |
| **On the loop** | 不看输出，只管缰绳（CLAUDE.md / hooks / 评估机制） | 设定边界 + 偶尔抽查 |
| **Out of the loop** | 你说要什么，Agent 全搞定 | 完全放手 |

## 在 *Harness Engineering* 橙皮书中的结论

> **On the loop 可能是最好的平衡点。** 你不重复劳动，但你还在。

[[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto]] 的"每次错误加一条规则"实践，就是典型的 on the loop。

## [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent|Hermes]] 把讨论推到了新位置

Hermes 的[[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环]]是**自动的**：
- 它自己创建 Skill
- 它自己改进 Skill
- 它自己决定什么该记住

> 你部署好之后，它会越来越强。**这不是 on the loop 了。你连缰绳都不用亲手调，缰绳自己在长。**

### 第四层？

如果说 in / on / out 是经典三层，Hermes 让我们看到一个**第四层**：

```
In the loop → On the loop → Out of the loop → Agent makes its own loop
```

**Agent 自己制造自己的循环。** 这正是 [[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环]] 的本质。

## 根本性矛盾

> **自主 Agent 的价值在于你不用盯着，但安全需要你盯着。**

| 你的态度 | 后果 |
|---|---|
| 每天都看 Agent 改了什么 Skill | 那和手动维护有什么区别？ |
| 完全不看 | Agent 偷偷优化了一个错误方向，你**什么时候才会注意到**？ |

### Kief Morris 的判断（再次成立）

> in the loop 和 on the loop 的区别，**在你对结果不满意的时候最明显**。但如果 Agent 自改进了一个 Skill 而你从来没发现结果不对，**你什么时候才会注意到**？

## Hermes 的技术约束（受控的）

| 约束 | 说明 |
|---|---|
| **Skill 文件是可读的 markdown** | 不是黑箱权重，你打开就能看到 diff |
| **记忆数据在本地** | SQLite + FTS5，可直接查看和删除 |
| **工具权限有沙箱** | Agent 不能随意获取新的系统权限 |

> **从技术上看，Hermes 的自改进是受控的、可审计的**。你能看到它改了什么，能回滚，能删除。

### 但技术受控 ≠ 实际受控

> 问题出在**人这边**。
>
> 你会真的**每天**去看 Agent 改了哪些 Skill 吗？大概率不会。**部署 Hermes 的吸引力就在于"不用管它"。**

## 开源 vs 闭源：信任的不同形状

| 视角 | 类型 | 信任来源 |
|---|---|---|
| **闭源**（[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]） | 商业激励 | "我信任你的商业动机" —— Agent 失控会丢订阅用户 |
| **开源**（[[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]]） | 用户审计能力 | "我信任自己的审计能力" —— MIT 许可，**后果自负** |

> "**你能看到代码**"和"**你看了代码**"是两回事。
>
> MIT 许可证给了你审计的权利，但**不保证你会行使这个权利**。

## 自改进的天花板：反馈信号

> **天花板不在技术，在反馈信号。**

Hermes 的自改进循环依赖一个关键假设：**它能判断自己的改进是好是坏**。

| 情况 | 循环效果 |
|---|---|
| **你在场给反馈** | 有效（"不对" → Agent 调整） |
| **你不在场** | Agent 只能用自己的评估标准 |

但 **"更快/更准" ≠ "更对"**。有些错误需要领域知识才能发现。**Agent 不知道自己不知道什么。**

> [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto|Mitchell]] 能给 Ghostty 写好 harness，因为他**理解终端模拟器的每个细节**。自改进 Agent 没有 Mitchell 的领域知识。它能优化执行效率，**但不能判断方向是否正确**。

## 留给我们的问题

1. **你愿意让 Agent 自主改进到什么程度？**
   - 改写 Skill 文件？可以
   - 自动创建新 Skill？大概可以
   - 修改自己的核心配置？也许不行
   - 修改自己的学习循环逻辑？**绝对不行**
   - **你的边界画在哪里？**

2. **谁来审计自改进的结果？**
   - 你自己审计 → 多久审一次？
   - 社区审计 → 你信任社区的判断吗？
   - 没人审计 → 你接受这个风险吗？

3. **自改进 Agent 需要"遗忘"机制吗？**
   - 人会遗忘，这是 feature 不是 bug
   - Agent 的记忆**只增不减**
   - 三个月前学到的模式可能已过时

4. **Kief Morris 的担忧在 Hermes 这里变成了什么？**
   - 原版：如果 junior 开发者不接触代码细节，将来谁来设计 harness？
   - 升级版：**如果 Agent 自己设计自己的缰绳，将来谁来判断缰绳设计得对不对？**

## 花叔的判断

> 自改进 Agent 是这个领域最让人兴奋的方向，**但它的天花板由人的参与程度决定**。
>
> 完全放手不管的自改进 Agent，会**在效率上赢、在方向上输**。
>
> 最好的状态可能是：**让 Agent 在"怎么做"上自改进，你只管"做什么"和"别做什么"**。这不是偷懒，**是另一种 on the loop**。

## 关联概念

- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_学习循环]] · 自改进的具体机制
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_Harness_Engineering]] · 缰绳的方法论
- [[3-资源 Resources/LLMWiki/wiki/concepts/概念_模型福祉]] · "Agent 该有什么权限"的另一个维度

## 关联实体

- [[3-资源 Resources/AI Digest wiki/人物/人物_Mitchell_Hashimoto]] · "junior 开发者"担忧的提出者
- [[3-资源 Resources/AI Digest wiki/产品/产品_Hermes_Agent]] · 把讨论推到新位置

## 关联来源

- [[Hermes-Agent从入门到精通]] · §17 整章

## 🔗 关联 AI Digest wiki

本概念在 AI Digest 中也有反链聚合页:[[3-资源 Resources/AI Digest wiki/概念/概念_In_On_Out_of_the_Loop|AI Digest · 概念_In_On_Out_of_the_Loop]](从 AI Digest items 自动提取的反链)

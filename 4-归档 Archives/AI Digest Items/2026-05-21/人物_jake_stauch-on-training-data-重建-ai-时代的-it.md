---
date: 2026-05-21
type: ai-content-item
source_type: podcast
people:
  - 人物_Jake_Stauch
companies:
  - 公司_Serval
products: []
models: []
concepts: []
url: https://www.youtube.com/watch?v=j7ypvRUFY7M
tags:
  - ai-content-item
  - ai-source/podcast
generated_at: 2026-05-20T23:10:55.643Z
---
# [[3-资源 Resources/AI Digest wiki/人物/人物_Jake_Stauch]] on Training Data:重建 AI 时代的 IT

> [!tldr] The Takeaway
> 应用层公司在 AI 时代的护城河,不是更聪明的模型,而是"边界"——权限、审批、审计、API scope——让大模型可以在企业环境里放开手脚,同时让 IT 安心。

[[3-资源 Resources/AI Digest wiki/公司/公司_Serval]] 创始人兼 CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Jake_Stauch]] 上了红杉的 Training Data 播客。Serval 想做的是"AI 原生 ServiceNow":把"workflow on top of database"这个老抽象保留下来,但 workflow 和数据更新都用 AI 生成,自然语言描述完之后系统当场吐出可运行代码,从"几周到几个月"压到"几乎为零"。他对应用层 vs 基础模型这场旷日持久的辩论有自己一套答案:

> [!quote]
> "The product is the boundaries. The product is the controls. The product is actually what limits the capabilities of the model."

所以 Serval 的架构是两个 agent:一个 admin agent 帮 IT 把工具/技能/审批配置出来,另一个 helpdesk agent 给终端用户用,但后者只能调用前者授权过的工具。他的反主流观点也很具体——*"There's this big gap emerging between who wants autonomy and who wants control of these agents."* 员工想要完全自主的 cloud agent,公司不想要,这条裂痕跟当年 iPhone 撞 BlackBerry 时的 Shadow IT 一模一样。他对小公司怎么活在巨头脚下的回答同样不绕弯:*"Anthropic has added more ARR than ServiceNow has in the past twenty years"*——巨头有限的注意力本来就不会瞄准 ITSM,startup 用专注和客户洞察就能赢。组织层面他主张"fewer, better":没有 SE、没有 SDR、所有产品方向都"假设这个岗位不需要存在",AI 拿"first right of refusal";产品要做的也不再是用二十年的软件,*"I'm going build software that hopefully will last six months, and then I might have to rebuild it."* 来源:[YouTube](https://www.youtube.com/watch?v=j7ypvRUFY7M)。

[[3-资源 Resources/AI Digest wiki/公司/公司_Serval]] founder/CEO [[3-资源 Resources/AI Digest wiki/人物/人物_Jake_Stauch]] appeared on Sequoia's Training Data podcast. Serval is building "AI-native ServiceNow" — keeping the old "workflows on top of databases" abstraction but letting AI generate both the workflows and the data updates from natural-language descriptions, collapsing setup from weeks-to-months to near-zero. On the long-running application-layer-vs-foundation-models debate, his answer is sharp:

> [!quote]
> "The product is the boundaries. The product is the controls. The product is actually what limits the capabilities of the model."

That belief drives a two-agent architecture: an admin agent helps IT configure tools/skills/approvals; an end-user helpdesk agent can only call the tools the admin signed off on. His contrarian take is precise — *"There's this big gap emerging between who wants autonomy and who wants control of these agents."* Employees want fully autonomous cloud agents; the organization doesn't, and the resulting tension echoes the iPhone-vs-BlackBerry Shadow IT moment. On surviving alongside the labs, he was blunt: *"Anthropic has added more ARR than ServiceNow has in the past twenty years"* — labs simply don't have the focus to chase ITSM, and a startup wins with concentrated customer insight. Organizationally he preaches "fewer, better": no SEs, no SDRs, every role gets a "does this even need to exist?" interrogation with AI getting the right of first refusal. And the product mindset is short-horizon: *"I'm going build software that hopefully will last six months, and then I might have to rebuild it."* Source: [YouTube](https://www.youtube.com/watch?v=j7ypvRUFY7M). #ai/enterprise #ai/agents

---

## 来源

- 原文链接: https://www.youtube.com/watch?v=j7ypvRUFY7M
- 收录于今日 digest: [[2026-05-21 AI Builders Digest]]

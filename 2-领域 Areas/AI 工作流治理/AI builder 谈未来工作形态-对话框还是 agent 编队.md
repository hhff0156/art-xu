---
文档类型: 议题综述
领域: AI 工作流治理
议题: 未来工作形态
版本: v1.0
状态: 草稿
创建: 2026-05-25
最后更新: 2026-05-25
maintainer: ["@marx", "@claude"]
sources:
  - "[[2026-05-21 AI Builders Digest]]"
  - "[[2026-05-22 AI Builders Digest]]"
  - "[[2026-05-23 AI Builders Digest]]"
  - "[[2026-05-24 AI Builders Digest]]"
  - "[[2026-05-25 AI Builders Digest]]"
tags:
  - AI-Digest
  - 工作形态
  - agent
  - chat-vs-agent
  - 议题综述
aliases:
  - 未来工作 = 与 AI 对话框操作?
  - chat 框还是 agent 编队
placeholder_links: true
---

# AI builder 谈未来工作形态-对话框还是 agent 编队

> [!info] 问题
> "以后工作就是和 AI 的对话框操作了"——是否有 AI builder 说过类似论断?
>
> 本文从 [[2026-05-21 AI Builders Digest]] 到 [[2026-05-25 AI Builders Digest]] 这 5 天 digest 里穿成一条主线,把所有相关 builder 的原话、立场与时间戳整理出来。

## 一句话回答

**有,但答案有一个细微但关键的演化:**

- 把"工作 = 跟 LLM 对话框聊天"当作未来图景,**已经被 2026 年 5 月的主流 AI builder 划入"旧叙事"**。
- 他们用来替代的新叙事是 **"治理一群 agent"**——你不是用户,你是 8–10 个 agent 的 manager。
- 但 chat surface 本身没死,它升级成了 agent 编队的指挥台(典型例子: [[人物_Zara_Zhang]] 把 Claude Code 接进飞书群)。

所以严格回答提问: **"对话框"这个意象方向对了一半,但它是 2025 年 11 月之前的版本; 2026 年 5 月的 builder 描述的是 "agent 编队"。**

## 旧叙事 vs 新叙事-总览

| 维度 | 旧叙事 (被 builder 嫌弃) | 新叙事 (builder 现在的共识) |
|---|---|---|
| 工作形态 | 在 ChatGPT 对话框里 prompt | governing 多个长时 agent |
| 交互模式 | 单线程同步对话 | 异步、并行、长 horizon |
| 你的角色 | "用户" | 8–10 个 agent 的 "manager" |
| 主入口 | 网页 chat 窗口 | Slack / 飞书 / Cursor / Claude Code / IDE |
| 时间尺度 | 一次对话 = 几分钟 | 一个 session = 几小时到几天 |
| 能力边界 | 模型回复你的问题 | agent 自己 plan、执行、验收、提交 PR |

这张表本质是把这周 5 篇 digest 里的 7 位 builder 的发言**压成一条线索**——下面逐条给原话。

## Andrew Feldman (Cerebras CEO)-最具象的画面

**出处**: [[2026-05-25 AI Builders Digest]] / Cerebras IPO 那一集 No Priors 播客

> [!quote] Andrew Feldman, 关于 Cerebras 自家 800 人公司里的 AI 使用
> "A small subset of engineers have rewired their work around **'governing eight or ten agents seven by 24'**, including a dedicated QA agent and explicit handling of where coding models go wrong, and have gone from 10x to 100x."

中文版:

> "一小部分工程师已经把工作方式改成 **'同时 governing 八到十个 agent,7 × 24 不停'**,包括一个专门的 QA agent,并显式处理 coding model 容易出错的地方,这些人从 10x 直接跳到了 100x。"

**这是整周 digest 里最具象的画面**——未来的工程师不是写代码,而是同时治理 8–10 个 agent,像 manager 看面板一样。Feldman 还坦白其他人(包括他自己)还在 "limping along",尝试把 agent 套到 CEO、CFO、市场这些岗位的真实形态上。

> [!info] 数据点
> Cerebras 工程团队月度 token 花费在 8 个月里从 < $1k 涨到 $25k – $30k。这个开支曲线本身就是"工作形态正在变"的硬证据。

## Zara Zhang-agent 的主入口是聊天工具

**出处**: [[2026-05-23 AI Builders Digest]] / Claude Code Lark/Feishu Bridge 开源

> [!quote] Zara Zhang 的产品判断
> "It is a concrete bet that **the agent's primary surface should be your team chat tool, not a terminal**."
>
> "这是一个明确的产品判断: **agent 的主入口应该是团队聊天工具,而不是终端**。"

她做了什么:

- 把 [[产品_Claude_Code]] 接进飞书
- **一个群 = 一个 session**(告别一堆乱糟糟的终端 tab)
- 手机上聊天直接调用 CC
- 让 CC 读取所有飞书工作上下文(聊天 / 文档 / 会议纪要)并回写文档
- 在评论里 @ 它就能回复
- 给你发**带按钮的交互式卡片**

**这是最贴近"以后工作就是在对话框里操作"这句话的人**。但关键差别: 对话框对面**不是一个 LLM**,而是**一组 agent**,它们能并行跑、能调工具、能自己提交 PR。对话框只是指挥台。

## Zara Zhang-IC 和 manager 角色反转

**出处**: [[2026-05-22 AI Builders Digest]]

> [!quote] Zara Zhang 关于 AI-native 团队
> "**IC 应该开始用 manager 的方式思考**, 学会把任务派给 agent、定标准、验收产出; 而 manager 则应该更像 IC, 亲自动手做东西, 而不是只做单纯的人员管理。"

她引用 Google I/O 一场 developer session 的 [[概念_T_shape]] 模型,认为它不再只适用于开发者,而是适用于**每一个岗位**:

1. 在自己专业领域深耕
2. 横向拓展相邻技能
3. 叠加一层 "会用 AI"

**这条直接定义了未来工作的内容**: 你的日常 = 派活给 agent + 定 rubric + 验收产出 = manager 的工作流。

## Aaron Levie (Box CEO)-chat 工具是旧版本

**出处**: [[2026-05-23 AI Builders Digest]] / enterprise AI cost stratification 长贴

> [!quote] Aaron Levie 关于 AI 工作形态的演化
> AI 已经从 **"便宜小窗口的 chat 工具"** 复利演化成 **"贵一个数量级、能跑长时任务的 [[概念_Agent]]"**。

他的进一步论断:

- token 单价**不会**收敛到一个统一低价,反而**会越分越开**
- 前沿任务(coding / 科研 / 金融 / 咨询)会一直用比通用 model **贵一个数量级**的 frontier model
- 企业需要专门组建**新的财务团队、采购流程和技术方案**, 只为给每个任务挑性价比最高的 model
- 最终赢家是那些能帮客户做**"任务级模型路由"**的 labs 和平台

**这条的意义**: Levie 把 "chat 工具" 直接定义为 AI 的**早期形态**, "agent" 是它的**演化继任者**。如果你今天还把 "工作 = 跟 chat 框聊天" 当未来, Levie 会说你看的是去年的图景。

## Aditya Agarwal (South Park Commons GP)-6 个月前的范式

**出处**: [[2026-05-25 AI Builders Digest]]

> [!quote] Aditya Agarwal 关于 chat → agent 的时间标尺
> "Six months ago, in November 2025, the dominant way to use AI was still **'mostly just chat with LLMs and be so happy about it.'**"
>
> "六个月前, 也就是 2025 年 11 月, 主流的 AI 用法还是 **'主要就是跟 LLM 聊天, 然后觉得这就已经很神奇了'**。"

他给出的对比是: 到了 2026 年 5 月, **LLM 产出的代码量已经超过了人类历史上写过的所有代码总和**(具体数字可争论, 但表述本身捕捉了 chat → agent 转型有多短)。

**这条等于给"对话框时代"打了个时间戳**: 2025 年 11 月。再往后, 主流玩家已经在描述别的东西了。

## Nikunj Kothari (FPV Ventures)-assistant → coworker → worker 三段曲线

**出处**: [[2026-05-21 AI Builders Digest]]

> [!quote] Nikunj Kothari 关于工作形态的曲线
> 大多数人(哪怕在 Bay Area 这种 AI-pilled 圈子)都还**没真正定价 *assistant → coworker → autonomous worker* 这条曲线**。

他承认 "autonomy 现在还跑不通", 但点名三个加速因子:

1. **各 lab 在拼命收集 long-horizon RL 环境里的任务数据**
2. **各类 model harness**(他点名 `/goal`、Droid Missions)能撑越来越长的任务
3. **模型对自己错误的递归纠正能力**

他把这个阶段叫做 AI 的 ***"diffusion era"***(不是 diffusion model 那种), 也就是要把模型扩散进所有工作流——他称之为 **"the last mile of the last mile"**, 大概会跑 **10–20 年**。

**这条给整张图加了时间维度**: 我们今天看到的 "governing 8–10 agents" 只是曲线中间的一个点, 终点是 autonomous worker, 这条路要走 10–20 年。

## Peter Yang (Roblox PM)-学 Codex/Claude Code 是练习场

**出处**: [[2026-05-24 AI Builders Digest]] / 员工 AI 裁员应对指南

> [!quote] Peter Yang 给员工的训练建议
> "学习 [[产品_Codex]] 或 [[产品_Claude_Code]], **它们是练习与 agent 协作的最佳训练场**。即便公司不让你用, 我建议你也要自己用起来。"

他同时在做一个 solo founder 系列, 专门访谈那些用 [[概念_Agent]] 把产出提升 10 倍的人, 重点问:

- 他们的 **AI 技术栈**
- 他们**端到端**怎么搭
- 他们如何**并行管理多个 agent**

**这条的意义**: Peter 已经把 "与 agent 协作" 当成一种**可以训练、可以转化为简历竞争力的具体技能**, 而不是一个抽象的 "AI 时代要懂 AI"。

## Alex Rattray (Stainless CEO)-AI 的未来是"赛博格"

**出处**: [[2026-05-22 AI Builders Digest]] / AI and I 播客 (Anthropic 据报道 $300M 收购 Stainless 后)

> [!quote] Alex Rattray 的底层判断
> AI 的未来是 **"赛博格"**: 一半 LLM 神经网络, 一半传统 CPU 软件。**模型负责决策, 确定性的代码负责执行。**

他的核心观点:

- 我们花了 20 年学会怎么给 Python 开发者做好用的 SDK; 面向 LLM 我们又**回到起跑线**
- 不要给模型几百个工具, 给它**两个**: code-execution 沙盒 + doc-search 工具
- 让 Claude Code 一直挂在机器上, 把客户原话、SQL、support 修复都塞进一个 Git 仓库, 形成**"公司大脑"**

**这条给"未来工作形态"补了底层架构**: 工作不在对话框里, 也不在 agent 编队的指挥台里, 而是在 **agent 自己跑的 sandbox 里**——你只看结果、改规则。

## 关键洞察:对话框还在,但住的是 agent 编队

把上面 7 位 builder 的发言压扁成一句话:

> [!tldr] 整张图
> **"对话框"这个交互形式没死, 但它的内涵被换了:**
>
> - 2025 年版的对话框 = **一个 LLM** 和你来回聊
> - 2026 年版的对话框 = **一个 agent 编队的指挥台**(Zara Zhang 的飞书 bridge 是范例)
>
> 你输入的不是 "请帮我写一段代码", 而是 "帮我跑一个为期 3 天的 refactor, 维护一份 scratch-log, 完成后通知我"。Andrew Feldman 公司里的那些 100x 工程师, 现在在做的就是这件事。

## 这件事的反主流声音

不是所有 builder 都买这个叙事。digest 里也有冷静派:

- **[[人物_Yann_Dubois]]** ([[2026-05-23 AI Builders Digest]] / OpenAI post-training): "我们走的路径是 from **competitions** to **usefulness** to **users**"——他认为现在 "感觉变天" 主要是**可靠性越过阈值**, 不是工作形态出现新范式; 而且 [[概念_Continual_Learning]] **三年了还没攻克**。
- **[[人物_Jake_Stauch]]** ([[2026-05-21 AI Builders Digest]] / Serval): "There's this big gap emerging between who wants autonomy and who wants control of these agents." 员工想要完全自主的 cloud agent, **公司不想要**, 这条裂痕跟当年 iPhone 撞 BlackBerry 时的 Shadow IT 一模一样。
- **[[人物_Aaron_Levie]]** ([[2026-05-22 AI Builders Digest]]): [[概念_Forward_Deployed_Engineer]] 不会消失, 因为模型每变一次, 上个季度的 scaffolding 就过时, **客户更需要见过几百次落地的 vendor**, 而不是让内部团队反复造轮子。换句话说, 工作形态升级了, 但**人类专家**没下岗, 反而更值钱。

**结论**: "agent 编队" 是叙事方向, 但它不是 "今天就到了" 的现实——它是 10–20 年的扩散过程(Nikunj Kothari), 而且会被组织对 control 的需求长期拖慢(Jake Stauch)。

## 给你的实操结论

把上面整理出来的信号转换成可执行动作:

1. **别再用 "对话框" 当未来工作的隐喻**——它显得比当下 builder 共识落后半年到一年。换成 "agent 编队的指挥台"。
2. **现在就练 "manager + agent" 工作流**: 找一个长周期任务(refactor / 数据清洗 / 内容生产), 用 [[产品_Claude_Code]] 或 [[产品_Codex]] 跑, 记录: 我下了什么指令、agent 做了什么、我在哪里需要干预。Peter Yang 那条建议直接照搬。
3. **关注 "把 agent 接到日常 chat 工具" 的产品形态**: Zara Zhang 的飞书 bridge 是模板。判断标准: 是否能让一个普通员工不开终端就用上 agent?
4. **盯 token 成本结构**: Aaron Levie 的 stratification 论意味着, 未来 1–2 年企业落地 AI 的核心岗位之一是 "**任务级模型路由师**", 比 "prompt 工程师" 更接近真实需求。
5. **不要把这套叙事当作"今天就实现了"**: Yann Dubois 和 Jake Stauch 提醒你, **continual learning 没攻克 + 公司对 control 的需求**, 会让 autonomy 在企业内被压回去。看赔率, 别看口号。

## 引文索引

按 digest 日期排序的引述原文与出处链接:

| 日期 | 人物 | 立场 | 出处 |
|---|---|---|---|
| 2026-05-21 | [[人物_Nikunj_Kothari]] | assistant → coworker → autonomous worker 是 10–20 年扩散过程 | [推文](https://x.com/nikunj/status/2056865808832397344) |
| 2026-05-21 | [[人物_Jake_Stauch]] | "The product is the boundaries. The product is the controls." | [YouTube](https://www.youtube.com/watch?v=j7ypvRUFY7M) |
| 2026-05-22 | [[人物_Zara_Zhang]] | "IC 应该开始用 manager 的方式思考" | [推文](https://x.com/zarazhangrui/status/2057324988009685208) |
| 2026-05-22 | [[人物_Aaron_Levie]] | FDE 不会消失, 因为 agent 在 rewire workflow | [推文](https://x.com/levie/status/2057315272156135501) |
| 2026-05-22 | [[人物_Alex_Rattray]] | AI 的未来是赛博格 (LLM 神经网 + 确定性 CPU 代码) | [AI and I 播客](https://www.youtube.com/playlist?list=PLuMcoKK9mKgHtW_o9h5sGO2vXrffKHwJL) |
| 2026-05-23 | [[人物_Aaron_Levie]] | 从"便宜 chat 工具"演化成"贵一个数量级的 long-horizon agent" | [推文](https://x.com/levie/status/2057663408376516703) |
| 2026-05-23 | [[人物_Zara_Zhang]] | "agent 的主入口应该是团队聊天工具, 而不是终端" | [推文](https://x.com/zarazhangrui/status/2057710284920520906) |
| 2026-05-23 | [[人物_Yann_Dubois]] | "from competitions to usefulness to users"; continual learning 没攻克 | [MAD Podcast](https://www.youtube.com/watch?v=DhD1zZ8w8Mw) |
| 2026-05-24 | [[人物_Peter_Yang]] | "学 Codex / Claude Code 是练习与 agent 协作的最佳训练场" | [推文](https://x.com/petergyang/status/2057830781352034322) |
| 2026-05-25 | [[人物_Andrew_Feldman]] | "governing eight or ten agents seven by 24" | [No Priors 播客](https://www.youtube.com/watch?v=jeop9wfb9jU) |
| 2026-05-25 | [[人物_Aditya_Agarwal]] | "Six months ago... mostly just chat with LLMs" (旧范式时间戳) | [推文](https://x.com/adityaag/status/2058233900464238801) |

## 元信息

- **生成路径**: [[follow-builders]] skill → [[3-资源 Resources/AI Digest]] 5 篇 digest → 本议题综述
- **议题相邻**: [[AI Digest 链接命名规范]] (本目录) / [[概念_Agent]] / [[概念_Forward_Deployed_Engineer]] / [[概念_T_shape]]
- **可演化方向**: 等下一周 digest 出来后, 把新的 builder 发言增量补到对应小节, 维持"5 天滚动 + 越累越厚"的形态

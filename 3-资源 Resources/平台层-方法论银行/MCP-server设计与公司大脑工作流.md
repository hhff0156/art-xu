---
date: 2026-05-22
type: methodology
status: active
tags:
  - methodology
  - mcp
  - claude-code
  - company-brain
  - ai-copilot
  - business-tool
related:
  - "[[3-资源 Resources/AI Digest wiki/概念/概念_MCP]]"
  - "[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]"
  - "[[3-资源 Resources/AI Digest wiki/人物/人物_Dan_Shipper]]"
  - "[[3-资源 Resources/AI Digest wiki/人物/人物_Alex_Rattray]]"
  - "[[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]]"
  - "[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]]"
  - "[[3-资源 Resources/AI Digest wiki/产品/产品_Notion]]"
  - "[[3-资源 Resources/AI Digest wiki/产品/产品_HubSpot]]"
source_tweet: https://x.com/danshipper/status/2057122805657821240
source_podcast: AI and I · Alex Rattray on Stainless (2026-10)
source_event: Anthropic 2026-05 以 3 亿美元收购 Stainless
captured_via: follow-builders digest · 2026-05-22 AI Builders Digest
updated: 2026-05-22
---

# 方法论 · MCP server 设计 + 公司大脑工作流

> **来源**:[[3-资源 Resources/AI Digest wiki/人物/人物_Dan_Shipper]](Every CEO,Stainless 早期投资人) 2026-05-22 的推文,综合他 2026-10 月采访 [[3-资源 Resources/AI Digest wiki/人物/人物_Alex_Rattray]](Stainless CEO)的 [[3-资源 Resources/AI Digest wiki/产品/产品_AI_and_I]] 播客内容
> **触发事件**:[[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] 以 3 亿美元收购 [[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]],Dan 把 10 月那期节目翻出来重新审视
> **本质**:**这不是关于 Stainless 的方法,这是关于"怎么用 MCP + Claude Code 在自己公司里建 AI copilot"的方法**

---

## 0. TL;DR(给只想看一眼的人)

```
       Claude/Agent
           │
           ▼
     ┌──────────┐
     │ MCP Server │ ← 设计:瘦(small toolset, precise names, JSON filter)
     │ ────────── │
     │ list_X    │ ← 大型 API:dynamic mode,只 3 个工具
     │ learn_X   │
     │ exec_X    │
     └──────────┘
           │
           ▼
   ┌─────────────────┐
   │ Notion / HubSpot │ ← 接入业务系统
   │  + Git repo      │ ← 客户反馈 + SQL 查询存进版本库
   └─────────────────┘
           │
           ▼
     "公司大脑"
```

**一句话**:**MCP 的未来是 2 个工具**(代码执行 + 文档检索),不是几百个手工 endpoint。

---

## 1. 五条核心 Takeaway(@marx 可直接套)

### 1.1 设计 MCP server 要"瘦"

**原文**:
> design MCP servers lean — small toolset, precise names, minimal inputs and outputs, often a JSON filter layered on top.

**展开**:

| 维度 | 错误做法 | 正确做法 |
|---|---|---|
| **工具数量** | 把整个 API endpoint 列表 1:1 翻译成 MCP tools(50+ 个) | 抽出 **5-10 个**最核心的"工作动词" |
| **工具名** | `getResourceByIdWithExpandFields`(机器风格) | `find_customer`(人类语言动词 + 名词) |
| **入参 schema** | 暴露完整的 OpenAPI schema(几十字段) | 只保留 3-5 个**模型真正需要的**字段;其它走默认 |
| **出参 payload** | 返回完整 JSON 对象 | **加一层 JSON filter**,只返回模型下一步要用的字段 |

**判断标准**:每次设计完 MCP tool,自问:
- 工具名能让一个**从没见过 API 文档**的开发者立刻理解吗?
- 入参字段能用一句话写完吗?
- 出参字段如果直接喂回模型,会不会**塞爆 context**?

> [!tip] 反模式
> 把现成 OpenAPI spec 喂给 LLM 自动生成 MCP server。结果:工具又多又啰嗦,模型选错工具 / context 爆掉。**所有自动化生成的 MCP 都要手工裁过一遍。**

### 1.2 大型 API 用 "Dynamic Mode"(三工具范式)

**原文**:
> for large APIs switch to a "dynamic mode" where the model only sees three tools (list endpoints, learn about one, execute it).

**展开**:

如果你的 API 真的有 100+ endpoints(比如 HubSpot / Salesforce / Notion),**别试图把它们都暴露给模型**。改成"动态发现"模式:

```
工具 1:list_endpoints(filter?)
        → 返回 endpoint 摘要列表(name + 一句话描述)
        
工具 2:learn_endpoint(name)
        → 返回该 endpoint 的完整 schema(参数 + 出参 + 示例)
        
工具 3:execute_endpoint(name, params)
        → 真正调用
```

**模型的工作流**:
1. 用 `list_endpoints("billing")` 找候选
2. 用 `learn_endpoint("create_invoice")` 看一眼怎么调
3. 用 `execute_endpoint(...)` 调

**好处**:
- 模型看到的"工具菜单"永远只有 3 个,**context 不会膨胀**
- 适配任意大小的 API(模型自己探索就行)
- API 增减新 endpoint,**MCP server 不用改**(因为只是数据)

### 1.3 接进 Notion / HubSpot 当 Business Copilot

**原文**:
> wire MCP servers into Notion and HubSpot to use them as a business copilot.

**展开**:

不要把 Notion / HubSpot 当成"文档 / CRM 工具",当成 **AI 的工作面板**:

| 业务系统 | MCP 接入后能做什么 |
|---|---|
| **Notion** | "把所有客户反馈分类,标准 / 紧急 / 长期 三类" → AI 直接在 Notion 里改 |
| **HubSpot** | "把过去 30 天没续费的客户挑出来,发个回访 sequence" → AI 直接操作 |
| **HubSpot + Notion** | "Notion 里的产品 idea → 自动建 HubSpot deal,挂到对应 contact" → 跨系统 |

**关键**:这不是"AI 帮你写邮件",是 **AI 在你的业务系统里直接动手**。

### 1.4 公司大脑(Company Brain)模式

**原文**:
> build a "company brain" by keeping Claude Code running and saving customer feedback and SQL queries into a shared Git repo.

**展开** —— **这是最有信号的一条**,具体步骤:

```
1. 建一个 Git repo:company-brain/
   ├── customer-feedback/      ← 每条客户反馈一个 .md
   ├── sql-queries/             ← 每条好用的 SQL 留档
   ├── decisions/               ← 公司决策记录
   ├── learnings/               ← 教训库
   └── CLAUDE.md                ← AI 的工作约定

2. Claude Code 一直挂着,team 里所有人都用同一份 CLAUDE.md
   - 客户提反馈 → Claude 自动写进 customer-feedback/
   - 谁查了个有用的 SQL → Claude 自动归档到 sql-queries/
   - 任何决策 → Claude 写一份记录归 decisions/

3. 任何新人 / 任何新 agent 接入,read 这个 repo 就能立刻有"公司记忆"
```

**为什么 Git repo 而不是 Notion / Confluence**:
- 版本化(可回看演化)
- 文本化(AI 能直接 grep / read)
- 多人协作不冲突(merge 工具成熟)
- 免费,跨工具

> [!important] 这套和你 vault 的关系
> @marx 你的 `/Users/marx13738460375/Documents/Obsidian Vault/` 已经是一个"公司大脑"原型 —— PARA + Claudian + .claude/skills/。
> 缺的只是**让 Claudian 在团队成员的笔记本上也跑起来**(共享 vault),就完整了。

### 1.5 押注 MCP 的未来是 2 个工具

**原文**:
> bet that the future of MCP is two tools (code execution plus doc search), not hundreds of bespoke endpoints.

**展开**:

```
未来的 MCP 范式只需要 2 个核心工具:

工具 1:exec_code(language, code)
        → 直接执行 Python/SQL/JS,什么都干
        
工具 2:search_docs(query)
        → 全文检索文档,模型自己读
```

**为什么**:
- LLM 已经足够强,**能自己写代码完成 90% 的任务**,不需要你包成 endpoint 给它
- "几百个 bespoke endpoint" = 你在替模型做选择题,**反而限制它**
- 加上 doc search,模型缺什么知识自己查

**反过来看 Stainless 业务的本质**:Stainless 帮公司生成 SDK,**这套 SDK 就是"几百个 bespoke endpoint"模式的工具链**。Anthropic 收购 Stainless 是为了:
1. 短期:吃下 SDK 自动化生成的市场
2. 长期:**Anthropic 押的是 1.5 的方向**(thin code-exec + doc-search),Stainless 现有客户是过渡期的现金流

---

## 2. 对 @marx 电影公司的翻译

### 2.1 用 Dan Shipper 思路重新设计你的 Claudian 工作流

| Takeaway | 你已经在做(✅)/ 没做(❌) | 行动建议 |
|---|---|---|
| **1 瘦 MCP server** | ✅ 你 `.claude/skills/` 已经是这套(skill 定义清楚,工具少) | 维持 |
| **2 dynamic mode** | ❌ 你的 6 个故事链路工具(树状图/鱼骨图/剧本/分镜/视觉/审稿)是**静态**列举 | 不需要改,只有 < 10 个工具时静态更好;**等 IP 数 ≥ 5 再考虑** |
| **3 接 Business Copilot** | 暂无对应业务系统(电影公司没有 CRM) | 短期不需要 |
| **4 公司大脑** | ✅ vault 本身就是公司大脑;但**只有你在用** | **把 vault 同步给 3 编剧 + 5 导演**,让 9 个人都在一个 Git repo |
| **5 押注 2 工具未来** | 不适用(你不做工具产品) | 关注 Anthropic 后续动作 |

### 2.2 落地一项具体动作:把 vault 变共享 Git repo

如果只想做**一件事**,做这个:

```bash
# 1. 把当前 vault 推到私库
cd "/Users/marx13738460375/Documents/Obsidian Vault"
git init
git add .gitignore  # 先排除 .obsidian/workspace.json 等本机文件
git commit -m "init company brain"
gh repo create marx-film-co/company-brain --private --source=.
git push -u origin main

# 2. 让 3 编剧 + 5 导演克隆
# 每人:git clone + 装 Obsidian + 装 Claudian + 配同样的 cliPath

# 3. 约定写作流:
#    - 每天收工 git pull
#    - 写完 git push
#    - 冲突手动 merge(Obsidian 文件级冲突极少)
```

**风险**:
- 8 人同时写同一份文件会冲突 — 缓解:每人主写自己负责的 IP / 故事
- `.claudian/sessions/` 是团队共享的会话索引(只含 metadata,不含对话正文) — 提交
- 私密笔记(财务 / HR) — 单独 vault,不放进 company-brain

---

## 3. 引用与拓展

### 3.1 推文 / 播客原始信号

| 时间 | 信号 | 链接 |
|---|---|---|
| 2026-10 | Dan Shipper 采访 Alex Rattray | [AI and I 节目](https://x.com/danshipper/status/2057122805657821240) |
| 2026-05 | Anthropic 收购 Stainless 报道 | 3 亿美元 |
| 2026-05-22 | Dan Shipper 翻出旧采访 重新整理 takeaway | 本方法论的直接来源 |

### 3.2 相邻方法论

- [[Obsidian-Pipeline-Methodology]] —— 端到端 AI 信息管道(本方法论是其"工具层"细化)
- [[团队-Obsidian-Git-接入SOP]] —— 个人接入(本方法论扩到团队接入)
- [[AI协作方法]] —— 与 Claude 协作的通用方法(本方法论是其"MCP / 工具设计"专题)

### 3.3 相关 entity

- [[3-资源 Resources/AI Digest wiki/人物/人物_Dan_Shipper]](Every CEO,本方法论 messenger)
- [[3-资源 Resources/AI Digest wiki/人物/人物_Alex_Rattray]](Stainless CEO,本方法论原始智识来源)
- [[3-资源 Resources/AI Digest wiki/公司/公司_Stainless]](API SDK 生成,Anthropic 收购)
- [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]](Claude 母公司)
- [[3-资源 Resources/AI Digest wiki/概念/概念_MCP]](本方法论核心协议)
- [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]](公司大脑模式的承载工具)

---

## 4. 待办(@marx 可选)

- [ ] **决定**:vault 是否变共享 Git repo(给 8 人团队)— §2.2
- [ ] **观察**:Anthropic 收 Stainless 后下一步动作(尤其 SDK 生成方向)— 若押注 1.5 成立,Stainless 现有产品线会被改造或退役
- [ ] **延伸阅读**:听一遍原播客("AI and I · Alex Rattray on Stainless · 2026-10"),看完整 90 分钟有没有更多 takeaway 没被 Dan 摘出来
- [ ] **复盘**:三个月后(2026-08)回看本方法论 §1.5(押注 2 工具)是否成立 — 看 Anthropic 推出了什么新东西

---

## Changelog

- **v1.0** · 2026-05-22 · @marx + @claude · 从 [[2026-05-22 AI Builders Digest]] item 落地为方法论

---

## 相关笔记
- 上游:[[Obsidian-Pipeline-Methodology]] · [[团队-Obsidian-Git-接入SOP]]
- 同级:[[AI协作方法]] · [[平台层-方法论银行]]
- 下游/衍生:(待补 · §4 待办落地后)
- 引用术语:[[3-资源 Resources/AI Digest wiki/概念/概念_MCP]] · [[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]

---

## 🔗 IP 中的使用案例

> [!info] 谁在用本方法
> 本方法是**平台共享方法论**,各 IP 在 [[平台-档-2026-16STAGE 16 阶段流水线|16STAGE 流水线]] 不同阶段调用。

| IP | 使用阶段 | IP 内的方法论入口 |
|---|---|---|
| **IDB** | 未启用(预留) | [[IDB-方法论银行-MOC]] |
| **Mnemosyne 银河遗纪** | 未启用(预留) | [[Mnemosyne-方法论银行-MOC]] |

**上级入口**:[[平台层-方法论银行]]


---
date: 2026-05-20
type: project-todo
status: active
project: Follow Builders Pipeline
tags:
  - todo
  - follow-builders
  - obsidian-pipeline
related:
  - "[[Obsidian-Pipeline-Methodology]]"
  - "[[3-资源 Resources/AI Digest wiki/产品/产品_Claude_Code]]"
  - "[[3-资源 Resources/AI Digest wiki/产品/产品_Obsidian]]"
---

# Follow Builders Pipeline — 优化待办

跟踪 2026-05-20 一次实施后,识别出的优化项。
完整原始建议见 [[Obsidian-Pipeline-Methodology]] 第八章。
✅ 已完成 / ⬜ 待办 / 🔄 进行中 / ❌ 决定不做

---

## 🔴 短期(1-2 周内)

### ✅ #1. 给方法论 note 加 frontmatter + wikilink

- **状态**:已完成 2026-05-20 晚
- **结果**:`3-资源 Resources/` 和 `4-归档 Archives/方法论/` 下两份都加了 frontmatter,related 字段链向 `[[产品_Claude_Code]]` `[[产品_Obsidian]]` `[[概念_PARA]]` `[[概念_Skills]]` `[[概念_MCP]]` `[[1-项目 Projects/follow builders pipeline/todo|follow-builders]]`

### ⬜ #2. 第 7-15 天回头修订方法论

- **何时做**:2026-05-27 至 2026-06-04 之间
- **要做什么**:跑了一周自动化之后,在方法论 note 末尾加一个 `## v2 修订` section,记录:
  - 哪些步骤其实没那么重要(可以删/精简)
  - 哪些坑文档没提(要补)
  - 实际做电影项目时跟今天的差异(如果到时已经开始)
- **完成判据**:方法论文档底部出现 `## v2 修订` 段,且至少 3 条修订记录
- **关联**:[[Obsidian-Pipeline-Methodology]] 整篇

---

## 🟡 中期(下周-下月)

### ⬜ #3. 把 Claude.ai 对话历史存档到 vault

- **何时做**:任何空闲时间
- **要做什么**:
  - 打开 Claude.ai 这次对话,点对话标题旁的 ⋯ 菜单,找"导出"或"保存"功能
  - 导出后存到:`4-归档 Archives/方法论实战记录/2026-05-20 follow-builders 端到端实施记录.md`
  - 在文件顶部加 frontmatter:`type: implementation-log`,related 链到方法论
- **完成判据**:实战记录 note 在 `4-归档 Archives/方法论实战记录/` 下,跟方法论文档形成双链
- **价值**:理论(方法论)↔ 实战(对话记录),以后做新项目时一前一后看

### ⬜ #4. 给 follow-builders 项目建一个 entity note

- **何时做**:任何空闲时间
- **要做什么**:在 vault 里创建 `[[1-项目 Projects/follow builders pipeline/todo|follow-builders]]` 这个 entity note(可能放在 `1-项目 Projects/Follow Builders Pipeline/follow-builders.md` 或 `3-资源 Resources/skills/follow-builders.md`,看哪里顺手)
- **内容应包含**:
  - 是什么、谁做的(zarazhangrui)、license
  - 我做了哪些改动(L1 → L2 升级:onConflict、命名规范、拆分内容 note)
  - 现在的 config 位置:`~/.follow-builders/config.json`
  - 关键文件位置:run-digest.sh、deliver-obsidian.cjs、SKILL.md、launchd plist
  - 已知限制(每天 12 分钟跑、需要 Mac 开机或唤醒、依赖中心 feed 可用性)
  - 未来可能的优化(链向本 todo)
- **完成判据**:`[[1-项目 Projects/follow builders pipeline/todo|follow-builders]]` note 存在,且在多份相关 note 里被自动反链

### ⬜ #5. 给方法论加 mermaid 决策树

- **何时做**:做下一个项目之前(让决策可视化)
- **要做什么**:在方法论文档第二章"5 个核心决策"开头,加一段 mermaid 流程图,比如:
  ```mermaid
  flowchart TD
      A[新项目] --> B{数据源?}
      B -->|已有现成 feed| C[直接用]
      B -->|无现成 feed| D{需要 API key?}
      D -->|要| E[GitHub Actions + Secrets]
      D -->|不要| F[本地 cron / launchd 抓]
  ```
- **完成判据**:方法论第二章顶部出现可渲染的 mermaid 图,且至少包含 5 个决策中的 3 个

---

## 🟢 长期(几个月后)

### ⬜ #6. 把方法论做成 Obsidian Template

- **何时做**:做完第 2 个 pipeline 项目之后(那时已经验证模板的可行性)
- **要做什么**:
  - 安装 Obsidian 的 Templater 插件(或用内置 Templates 插件)
  - 创建一个模板,每次新项目 `Cmd+P → Template` 插入,自动生成带"5 决策 + 7 步骤"勾选框的 project note
- **完成判据**:能用一个快捷命令生成新项目 note,且 checklist 完整

### ⬜ #7. 系列化产出(blog / GitHub repo)

- **何时做**:做完 2-3 个类似项目之后
- **要做什么**:
  - 升级方法论到 v2/v3
  - 写一篇个人 blog post 分享
  - 整理自己的 skill template repo,放到 GitHub(可以放在 BlinkLLMWiki 项目里)
- **完成判据**:有公开 artifact(blog / repo / 视频),被至少几个人看到/使用

---

## 🔵 元级别(看看就好)

### ⬜ #8. 量化"知识资产复利"

- **当前**:[[知识资产分层 L0-L3]] · v0.1 占位已建(2026-05-24 · 链接治理 B1)
- **要做什么**:在 vault 里建一个 `[[知识资产分层 L0-L3]]` note,用方法论文档第八章 #8 的表格作为起点,记录:
  - L0:每天的 AI digest 内容(短期)
  - L1:follow-builders 工程实例(中期)
  - L2:方法论文档(长期)
  - L3:跟 AI 协作做工程项目的元方法论(永久)
  - 以后每做一个项目,更新 L1-L3,看资产怎么累积
- **价值**:对知识工作者来说,这种"显式跟踪自己产出的多层资产"很罕见,但很有杠杆

### ⬜ #9. 实验:让方法论 note 跟新项目 note 互相引用

- **何时做**:做"AI 电影知识点提取"项目时自然会发生
- **要做什么**:在新项目 note 里写:`基于 [[Obsidian-Pipeline-Methodology]] 第 4 章的快速适配清单,实际改动: ...偏差: ...`
- **完成判据**:方法论文档的"反向链接"面板里,显示至少 1 个项目 note 反链回来

---

## 跟踪节奏

- 每周日晚检查这份 todo,把已完成的标 ✅
- 每月初(每月 1 号)整体回顾,决定是否调整优先级
- 完成的 todo 可以补充实际操作的链接(指向具体改动的 note),做知识沉淀

---

## 备注

- 这份 todo 不是必须做完的清单,是**机会清单**。每项的判断标准是"做了有没有价值",不是"必须做完"
- 如果某项做了感觉没什么意义,可以标 ❌ 决定不做(也是有效的决策)
- 主动产生新 idea 也可以加到这份清单里

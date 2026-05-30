---
type: moc-draft
batch: Batch-5
target_path: 3-资源 Resources/平台层-流程规范/模板地图.md（建议落点）
created: 2026-05-30
status: draft-for-marx-review
placeholder_links: true
---

# B6 · 模板地图 MOC 草稿

> 起草草稿，**未执行**。落点建议 `3-资源 Resources/平台层-流程规范/模板地图.md`（红区，需 marx review）；备选落 `00_Team/Guidelines/模板地图.md`。

## 0. 为什么要这份 MOC

Phase 0 扫描发现模板散落在 **5 个不同位置 + 3 种命名风格**：

| 位置 | 命名风格 | 数量 | 性质 |
|---|---|---|---|
| `_templates/` | `xxx模板.md` | 2 | vault 根模板（marx owner） |
| `2-领域 Areas/团队 lessons/_模板/` | `xxx-模板.md` | 1 | 团队 lesson 模板 |
| `3-资源 Resources/AI Digest wiki/_模板/` | `模板-xxx.md` | 5 | AI Digest 知识图谱模板 |
| `3-资源 Resources/平台层-工作流文档/_示例故事模板/` | `xxx.md.template` | 14 | 故事产物模板（13 份 + 占位） |
| `3-资源 Resources/平台层-审稿系统-Hermes/**` | `xxx.md.template` | 3 | Hermes 审稿模板 |
| `3-资源 Resources/平台层-skill进化-Hermes/**` | `xxx.md.template` | 2 | Hermes skill 进化模板 |
| `1-项目 Projects/Mnemosyne-银河遗纪/剧/_剧名模板/` | `xxx.md.template` | 1+ | Mnemosyne 单剧模板 |
| `.claude/skills/*/assets|references/` | `xxx-templates.md` | 6 | skill 内置模板（不入模板地图） |

新成员根本不知道该复制哪个；老成员升级模板时也找不到对照表。

## 1. 模板地图（按用途分类）

### 1.1 全员 / 全 vault 模板（`_templates/`）

| 模板 | 路径 | 用途 | 占位符 | Owner |
|---|---|---|---|---|
| 学习计划 | `_templates/AI学习法-学习计划模板.md` | 个人学习计划 | 课程名/目标 | marx |
| 提案 | `_templates/提案模板.md` | 治理/工作流提案 | 题目/影响范围 | marx |
| **member-profile** ⚠️ 缺 | （建议建：`_templates/member-profile.md.template`） | 新成员入职 / 12 名空 profile | {GitHub handle}/{中文名}/{phase} | 待 marx 审 B8 |

### 1.2 团队 lessons 模板

| 模板 | 路径 | 用途 | Owner |
|---|---|---|---|
| lesson | `2-领域 Areas/团队 lessons/_模板/lesson-模板.md` | 团队 lesson 起草 | marx |

### 1.3 AI Digest wiki 模板（5 类）

| 模板 | 路径 | 用途 |
|---|---|---|
| 公司 | `3-资源 Resources/AI Digest wiki/_模板/模板-公司.md` | AI 公司词条 |
| 人物 | `3-资源 Resources/AI Digest wiki/_模板/模板-人物.md` | AI builder 词条 |
| 模型 | `3-资源 Resources/AI Digest wiki/_模板/模板-模型.md` | LLM/模型词条 |
| 产品 | `3-资源 Resources/AI Digest wiki/_模板/模板-产品.md` | AI 产品词条 |
| 概念 | `3-资源 Resources/AI Digest wiki/_模板/模板-概念.md` | AI 概念词条 |

### 1.4 故事产物模板（IDB / Mnemosyne 通用，14 份）

> 这是创作流水线"13 阶段 + 索引"的 canonical 模板源。每个新故事按这里复制。

| 模板 | 路径 |
|---|---|
| 树状图 | `3-资源 Resources/平台层-工作流文档/_示例故事模板/[故事名]树状图.md.template` |
| 鱼骨图 | `[故事名]鱼骨图.md.template` |
| 写作执行文档 | `[故事名]写作执行文档.md.template` |
| 评论审稿 | `[故事名]评论审稿.md.template` |
| 视觉风格 | `[故事名]视觉风格.md.template` |
| 角色关系图 | `[故事名]角色关系图.md.template` |
| 故事线（时间线） | `[故事名]故事线（时间线）.md.template` |
| 剧本 | `[故事名]剧本.md.template` |
| 结构稿审稿 | `[故事名]结构稿审稿.md.template` |
| +10 备用 | `[故事名]+10备用.md.template` |
| 责编报告 | `[故事名]责编报告.md.template` |
| CLAUDE.local | `CLAUDE.local.md.template` |
| 世界观（通用） | `世界观.md.template` |
| 故事核心树状图（通用） | `故事核心树状图.md.template` |
| 故事鱼骨图（通用） | `故事鱼骨图（三段·不归点结构）.md.template` |

⚠️ 注意：命名占位用 `[故事名]`（方括号），与 IDB README 旧路径同源风格。**新建故事时方括号必须替换**——否则文件名会出现实际方括号，影响 wikilink。

### 1.5 平台 Hermes 模板

| 模板 | 路径 | 用途 |
|---|---|---|
| 打分记录 | `3-资源 Resources/平台层-审稿系统-Hermes/Hermes成稿打分层/打分记录.md.template` | gate2 三模型评委会落地 |
| 故事结构稿自检表 | `3-资源 Resources/平台层-审稿系统-Hermes/结构稿审稿层/故事结构稿自检表.md.template` | 结构稿审稿 |
| 树状图+鱼骨图审稿标准 | `3-资源 Resources/平台层-审稿系统-Hermes/结构稿审稿层/树状图+鱼骨图审稿标准.md.template` | 审稿 rubric |
| skill field-report | `3-资源 Resources/平台层-skill进化-Hermes/field-report模板.md.template` | skill 进化反馈 |
| skill 进化提案记录 | `3-资源 Resources/平台层-skill进化-Hermes/进化提案-记录.md.template` | skill 进化 batch 记录 |

### 1.6 Mnemosyne IP 专属

| 模板 | 路径 | 用途 |
|---|---|---|
| 剧元数据 | `1-项目 Projects/Mnemosyne-银河遗纪/剧/_剧名模板/_剧元数据.md.template` | Mnemosyne 单剧元数据 |

### 1.7 历史归档（不再复用）

| 模板 | 路径 | 状态 |
|---|---|---|
| 旧 IDB workbench CLAUDE | `4-归档 Archives/IDB-历史移交包/idb-workbench-移交包/CLAUDE.md.template` | 归档，仅参考 |

### 1.8 个人 scratch 模板（不进 MOC）

`20_Members/marx/Drafts/poster-studio-双件套-skills-20260528/.../prompt-templates.md` 等
——个人草稿区，不算团队模板。

### 1.9 skill 内置模板（不进 MOC）

`.claude/skills/*/assets|references/*-templates.md`
——skill 自带，不算团队复用模板。

## 2. 命名风格统一建议

当前 3 种风格并存：
- `xxx模板.md`（如 `提案模板.md`）—— 中文后缀
- `xxx-模板.md`（如 `lesson-模板.md`）—— 中文前缀
- `xxx.md.template`（如 `[故事名]树状图.md.template`）—— 英文 .template 后缀

**建议长期统一**（不在本 batch 内执行）：
- 全部走 `xxx.md.template`（英文 .template 后缀）
- 理由：（a）Obsidian 不会把 `.md.template` 当做笔记，避免污染笔记索引；（b）GitHub 上视觉上一眼看出是模板；（c）`scripts/check-links.py` 已经对 `.template` 不扫
- 迁移成本：约 8 个 `xxx模板.md` 改名 + 反链更新——单独 PR

## 3. MOC 落点决策

| 选项 | 落点 | 利弊 |
|---|---|---|
| A | `3-资源 Resources/平台层-流程规范/模板地图.md` | 与 LINKS/GIT/16STAGE 等平台规范并列，长期 canonical（推荐） |
| B | `00_Team/Guidelines/模板地图.md` | 与命名规范、SOP 并列，新成员入口更明显 |
| C | `_templates/README.md` | 模板目录自带 index | 但只能覆盖 _templates/，跨目录模板看不到 |

推荐 A，理由：是"治理性 MOC"，跨多区域，平台层最合适。

## 4. 待 marx 拍板

| Q | 选项 |
|---|---|
| Q1 | 落点 A / B / C |
| Q2 | 是否同时启动 §2 命名统一迁移？还是先建 MOC，后续单独 PR 迁移 |
| Q3 | `_templates/member-profile.md.template`（B8 产出）是否纳入本 MOC §1.1 |
| Q4 | 是否对每条模板都加 Owner 字段（除 marx 外是否有共同 owner）|

## 5. 影响范围 + 回滚

| 维度 | 评估 |
|---|---|
| 新建文件，不改其他模板 | 安全 |
| 影响反链 | 新增 wikilink 指向所有模板 → 模板会从"零入度"变成"高入度"，链接图更清晰（正面影响） |
| 回滚 | 删除新文件即可 |

## 6. 执行触发语

> "执行 B6"

独立 commit：

```
docs(governance): add template map MOC across vault
```

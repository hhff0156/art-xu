---
title: 通用板块上传提交 SOP（草稿）
type: sop-draft
author: marx
created: 2026-05-25
status: draft
scope: team
aliases: [通用提交, 通用上传, 板块提交 SOP, generic submission SOP]
tags:
  - sop
  - draft
  - 团队规范
  - 工作流
---

# 通用板块上传提交 SOP（草稿）

> [!note] 文档状态
> 本文为草稿，目标位置：`00_Team/Guidelines/通用板块上传提交 SOP.md`。
> review 后请用 Obsidian 的 Move file 搬运。

## 0. 这份 SOP 解决什么

本 SOP 是**兜底 SOP**——除了以下已有专门 SOP 的内容外，所有团队成员往 vault 写盘类的提交都走本 SOP：

| 内容类型 | 走哪份 SOP |
|---|---|
| 单条 lesson 评审晋升 | [[Lessons 评审 SOP]] |
| 方法论（IP 内 / 平台化） | [[方法论评审 SOP]] |
| 完整故事成稿（充电宝/夹层级） | [[故事成稿提交 SOP]] |
| **以上之外的一切**（实体卡片 / IP 设定 / 外部参考 / Bases / Canvas / 模板 / 团队文档 / 资源…） | **本 SOP** |

具体覆盖范围举例：

- `3-资源 Resources/` 下的：人物 / 产品 / 公司 / 模型 / 概念 / 主题 卡片
- `3-资源 Resources/平台层-方法论银行/` 之外的平台资源（如 `平台层-工作流文档/`、`平台层-流程规范/`）
- `2-领域 Areas/{IP}-IP/` 下的：人物档案、世界设定笔记（非 canon）、IP 级 MOC、Bases、Canvas
- `00_Team/` 下的：Onboarding 文档、Guidelines 文档、团队级 Lessons 索引
- `_templates/` 下的：新模板
- `1-项目 Projects/{IP}/task/` 下的非 lesson 类备忘
- AI Digest Items 摘要笔记
- 附件（图片 / PDF / 音视频）

## 1. 权限边界速查（先对照清楚再动手）

来自 [[CLAUDE]] §0「默认写权限」：

| 目标路径 | AI 直接写权限 | 提交方式 |
|---|---|---|
| `20_Members/{自己}/**` | ✅ 自由写 | 不需要本 SOP |
| `1-项目 Projects/{IP}/task/lessons/**` | ⚠️ 仅 Lesson 工作流指令范围内 | 走 [[Lessons 评审 SOP]] |
| `1-项目 Projects/{IP}/{故事}/**` | ⚠️ 需明确指令 | 走 [[故事成稿提交 SOP]] |
| `2-领域 Areas/{IP}-IP/方法论银行/**` | ❌ 默认禁止 | 走 [[方法论评审 SOP]] |
| `2-领域 Areas/{IP}-IP/canon/**`、`超canon/**`、`_canon-XX特定/**` | ❌ **强禁止** | Lore Master 流程（不开放给本 SOP） |
| `2-领域 Areas/{IP}-IP/` 下其他路径 | ⚠️ 需人工确认 | **走本 SOP** |
| `3-资源 Resources/**` | ❌ 默认禁止 | **走本 SOP** |
| `00_Team/**` | ❌ 默认禁止 | **走本 SOP** |
| `_templates/**` | ❌ 默认禁止 | **走本 SOP** |
| `4-归档 Archives/**` | ❌ 默认禁止 | **走本 SOP** |
| 其他成员的 `20_Members/{他人}/**` | ❌ 强禁止 | 不允许，请对方自己提交 |

**核心原则**：所有"AI 直接写权限为 ❌ 或 ⚠️"的目标路径，提交都走"草稿 → 人工 review → Obsidian Move file 搬运"三步流程。

## 2. 标准三步提交流程

```
[步骤 1] 草稿落地到 20_Members/{自己}/Drafts/  ← AI 可以自由写
   ↓
[步骤 2] 自检 + 同行 review
   ↓
[步骤 3] 作者在 Obsidian 里用 Move file 搬到目标位置
```

### 步骤 1 · 草稿

- 路径：`20_Members/{自己}/Drafts/`
- 命名：见 §4 命名约定
- frontmatter 必填字段：见 §5
- AI 协作：在草稿阶段，AI 可以自由生成、修改

### 步骤 2 · 自检与 review

#### 自检（作者自己）

按本 SOP §6 的「分场景自检表」逐项过。

#### 同行 review（看类型决定要不要）

| 内容类型 | 是否需要同行 review |
|---|---|
| 个人风格强的资源（人物 / 公司 / 产品卡片） | 不需要，作者自检即可 |
| 团队规范文档（Guidelines / Onboarding） | **需要**，至少 1 位团队 lead 看过 |
| IP 级设定文档（非 canon）（角色档案、设定补充） | **需要**，IP owner + Lore Master 看过 |
| `_templates/` 下的新模板 | **需要**，团队 lead + 至少 1 位会用该模板的人看过 |
| AI Digest 类摘要 | 不需要，但作者必须确认 source 准确 |
| 跨成员合作的内容（多 author） | **需要**，所有 author 确认 |

review 方式：作者把草稿 wikilink 贴到团队频道，被指定的 reviewer 在该笔记末尾加 `## review 意见` 小节手写反馈。

### 步骤 3 · 搬运（入库）

由作者本人在 **Obsidian 里**用 Move file 操作：

- ⚠️ **禁止用文件系统层面的 mv / rename / cp** —— 会破坏反向链接
- ⚠️ **禁止让 AI 替你搬** —— AI 不能跨边界写盘，必须人在 Obsidian 里点
- ✅ 用 Obsidian 的右键 "Move file to..." 或拖拽到目标文件夹

搬运后：

- Obsidian 会自动更新所有指向该笔记的反向链接
- 检查目标目录是否有 `_Index.md` / MOC 文件，若有，**手动追加一行**链到新笔记
- 在团队频道发一条"已入库"通知（参考 §8 提交报告格式）

## 3. 单次提交批量上限（来自 CLAUDE.md 硬性指令）

> 不要批量写入团队区。一次操作如果涉及超过 **5 个**团队区文件，停下来请求分批确认。

落实到本 SOP：

- 同一次提交 ≤ 5 个文件 → 按 §2 走完
- 6–20 个文件 → 拆 2–4 次提交，每次相隔至少 24 小时
- > 20 个文件 → **必须先开"清洗任务"对齐贴**（参考 [[命名规范]] §5 附录提到的清洗任务模式），列影响范围、文件清单、预期变更，团队 lead 同意后再分批走

特例：

- **附件批量导入**（图片 / PDF，目标 `attachments/`）：不计入"团队区文件"上限，但作者需在提交报告里附完整文件清单
- **AI Digest Items 当天摘要**（目标 `3-资源 Resources/AI Digest Items/yyyy-mm-dd/`）：单天单次 ≤ 30 条，且必须是 AI 自动产出的事件型笔记，不计入"实体卡片"上限

## 4. 命名约定（按目标路径分场景）

参照 [[命名规范]]。本 SOP 不重写，只列各类内容的"命名速查"：

| 内容类型 | 命名规则 | 示例 |
|---|---|---|
| 实体卡片（人 / 产品 / 公司 / 模型 / 概念 / 主题） | `{前缀}_{名字}` | `人物_Andrej_Karpathy`、`产品_Claude_Code` |
| IP 设定文档（非 canon） | `{IP 简码}{主题}-v{版本号}` | `IDB世界观-主-v2.1`、`名词索引-IDB-v1.1` |
| 团队 Guidelines | `{主题}.md` 直接命名 | `命名规范.md`、`Lessons 评审 SOP.md` |
| Onboarding | `{主题}.md`，放在 `00_Team/Onboarding/` | `如何加入团队.md` |
| 模板 | `{用途}.md.template` 或直接 `{用途}模板.md` | `[故事名]剧本.md.template`、`提案模板.md` |
| AI Digest 当日摘要 | `{前缀}_{slug}-{长尾标题}.md` | `人物_aaron_levie-on-enterprise-ai-cost.md` |
| 平台层流程档 | `平台-档-{年份}-{编号}{主题}.md` | `平台-档-2026-13STAGE 13 阶段流水线.md` |

跨平台兼容性（CLAUDE.md §1.2 硬性要求）：

- ❌ 文件名禁用：`/ \ : * ? " < > |`
- ⚠️ 谨慎使用空格：建议用 `-` 或 `_` 替代（但中文标题里的空格 OK）

## 5. frontmatter 必填字段（按目标路径分场景）

### 5.1 实体卡片（人 / 产品 / 公司 / 模型 / 概念 / 主题）

```yaml
---
type: <person | product | company | model | concept | topic>
aliases: [<同义词1>, <英文/中文对照>, <缩写>]
tags: [<前缀小写>, <子分类>]
created: <YYYY-MM-DD>
source: <资料来源 URL，若有>
---
```

详细规则见 [[命名规范]] §2.1–§2.7。

### 5.2 IP 设定文档（非 canon）

```yaml
---
ip: {IP}-IP
type: <ip-setting | character-bio | naming-index>
version: v{X.Y}
upstream: "[[{IP}-MOC]]"
tags: [{ip 小写}, {ip 小写}/{类型}]
ACCESS_LEVEL: <CREATOR | EDITOR | READER>
---
```

### 5.3 团队 Guidelines / Onboarding

```yaml
---
tags: [团队规范, {主题}]
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
owner: 团队公共
status: <draft | active | deprecated>
aliases: []
---
```

### 5.4 模板

```yaml
---
type: template
template_for: <这个模板用来生成什么类型的笔记>
created: <YYYY-MM-DD>
---
```

### 5.5 AI Digest Items

```yaml
---
type: digest
source: <URL>
source_type: <podcast | x | youtube | blog | paper>
date: <YYYY-MM-DD>
people: ["[[人物_xxx]]"]      # 若提及人物，用 wikilink
products: ["[[产品_xxx]]"]    # 若提及产品
companies: ["[[公司_xxx]]"]   # 若提及公司
tags: [digest, {子分类}]
---
```

## 6. 分场景自检表

> [!todo] 提交前 60 秒过对应小节。任何一条不勾 → 不要提交。

### 6.1 通用（所有提交）

- [ ] 草稿当前位于 `20_Members/{自己}/Drafts/`（不是直接写在目标路径！）
- [ ] frontmatter 至少包含 §5 对应场景的必填字段
- [ ] 命名符合 §4 对应场景的规则
- [ ] 单次提交 ≤ 5 个团队区文件（否则按 §3 拆批次）
- [ ] 链接全部用 wikilink `[[…]]`，不用 `[文本](路径.md)`
- [ ] 没有死链（Obsidian 的 "Broken links" 视图扫一遍）
- [ ] 内容是中文为主、结构化（表格 / 列表 / Callout 优先于长段散文）

### 6.2 实体卡片（人 / 产品 / 公司 / 模型 / 概念 / 主题）

- [ ] **搜过了吗**：用 Obsidian 搜索 + aliases 列表确认没有同义笔记
- [ ] 前缀选对（对照 [[命名规范]] §2.0 总览表）
- [ ] frontmatter 的 `type` 填了
- [ ] aliases **不与他人笔记重名**（见 [[命名规范]] §3.3 反模式 1）
- [ ] aliases **不是过宽 3 字母词**（如 `GIT` / `SFT` / `RAG`，需加 prefix；见反模式 3）

### 6.3 IP 设定文档（非 canon）

- [ ] 该 IP 真的存在（在 `2-领域 Areas/{IP}-IP/` 下）
- [ ] frontmatter 的 `ip` 字段与目标 IP 一致
- [ ] **不是 canon**（如果是世界观核心事实，停下来走 Lore Master 流程，不走本 SOP）
- [ ] 版本号 `v{X.Y}` 已分配，不撞号

### 6.4 团队 Guidelines / Onboarding

- [ ] 至少 1 位团队 lead 已在草稿末尾留过 review 意见
- [ ] `status: draft`（首次提交一律 draft，让团队会议确认后才改 active）
- [ ] 与现有 Guidelines **没有规则冲突**（若有，先把冲突列出来开对齐贴）

### 6.5 模板

- [ ] 至少 1 位会用该模板的人 review 过
- [ ] 模板里的占位符用 `<>` 或 `[]` 标注，方便复制后批量替换
- [ ] frontmatter 自身也是模板内容的一部分（不要漏掉）

### 6.6 AI Digest Items

- [ ] source URL 真实可访问
- [ ] 没有混入个人观点 / 二创内容（摘录归摘录，评论归评论，分两段写）
- [ ] **不冒充实体卡片**：文件名不要让人误以为是 `人物_xxx` 卡片
- [ ] 提到的人物 / 产品 / 公司用 wikilink 关联到现有卡片（没有就先在 §6.2 流程里建好）

### 6.7 附件（图片 / PDF / 音视频）

- [ ] 路径：`attachments/`（不是直接丢在故事目录里）
- [ ] 文件名清晰可读，含日期或主题：`2026-05-25-architecture-diagram.png`
- [ ] 体积合理：单图 < 5MB，超过先压缩；PDF 优先用 OCR 文本版而非纯图扫描
- [ ] 在引用它的笔记里用 `![[attachments/xxx.png]]` 嵌入语法

## 7. AI 写盘"硬红线"（再次强调）

来自 [[CLAUDE]] §2.2 + §0 默认写权限：

| 操作 | 是否允许 |
|---|---|
| AI 在 `20_Members/{自己}/Drafts/` 写草稿 | ✅ |
| AI 帮忙改 `20_Members/{自己}/` 内其他文件 | ✅ |
| AI 直接写 `00_Team/`、`3-资源 Resources/`、`_templates/`、其他成员目录 | ❌ |
| AI 直接写任意 IP 的 `canon/`、`超canon/`、`_canon-XX特定/` | ❌ **绝对禁止**（IP 根基，污染恢复成本极高） |
| AI 直接写任意 IP 的 `方法论银行/` | ❌（走 [[方法论评审 SOP]]） |
| AI 用文件系统 mv / rename 搬运 | ❌（破坏反向链接） |
| AI 单次写 > 5 个团队区文件 | ❌（必须分批） |

违反上面任何一条 → 停下来请求确认，不要执行。

## 8. 提交报告格式（团队频道发）

入库后在团队频道发一条标准化报告，方便其他成员追踪：

```
[通用提交] {主题简述} · {目标路径}
- 内容类型：{实体卡片 / IP 设定 / Guidelines / 模板 / Digest / 附件 …}
- 文件数：N
- review 状态：{无需 / 已 review by @xxx / 待 review}
- 关键链接：[[xxx]]、[[yyy]]
- 影响的反向链接：自动跟随 / 需手动检查的列表
```

## 9. 退回与回滚

### 9.1 退回（轻量）

任何团队成员发现提交有问题（命名错、frontmatter 缺字段、与现有内容冲突），可以在团队频道回一条：

```
@作者 退回 [[xxx]]，原因：xxx，请按 SOP §6.{对应小节} 补正
```

退回**不要求把文件搬回 Drafts**，作者就地修改即可，修完回复 "已修正"。

### 9.2 回滚（重量）

若提交已造成实际污染（错引 canon、误改他人笔记、删了不该删的反向链接），由团队 lead 发起回滚：

1. 在 Obsidian 里把出错文件 Move 到 `4-归档 Archives/退回-{YYYY-MM-DD}/{作者}/`
2. 用 git history 排查影响范围（受影响的反向链接、嵌入引用、Canvas 引用）
3. 在团队频道发"回滚报告"

回滚是**强信号**——同一作者一个月内累计 ≥ 3 次回滚，团队 lead 与作者 1v1 复盘流程问题。

## 10. 与其他 SOP 的关系

- 本 SOP 是**兜底**。任何更具体的内容类型有专门 SOP 时，**走专门 SOP**。
- 若发现某类内容反复出现、复杂度高，应当**从本 SOP 派生出独立 SOP**（例：未来可能从本 SOP 拆出"实体卡片提交 SOP"、"AI Digest 提交 SOP"等）。
- 派生新 SOP 时，**在本 SOP §0 表格追加一行**，把对应内容类型从"本 SOP 覆盖"剥离。

## 11. 修订记录

| 日期 | 修订人 | 内容 |
|---|---|---|
| 2026-05-25 | marx（草稿） | 初稿，基于 CLAUDE.md 写盘边界 + 命名规范 + 现有 SOP 兜底设计 |

---

> [!todo] review 待办
> - [ ] 团队对齐"单次 ≤ 5 个团队区文件"是否需要按内容类型微调
> - [ ] 决定退回 / 回滚是否需要 Issue 跟踪
> - [ ] 决定是否需要补建 `00_Team/Guidelines/提交记录看板.md`
> - [ ] review 通过后用 Move file 搬到 `00_Team/Guidelines/通用板块上传提交 SOP.md`

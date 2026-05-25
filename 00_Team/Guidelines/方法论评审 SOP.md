---
title: 方法论评审 SOP（草稿）
type: sop-draft
author: marx
created: 2026-05-25
status: draft
scope: team
aliases: [方法论评审, 方法论提名, methodology review SOP]
tags:
  - sop
  - draft
  - 团队规范
  - 方法论
---

# 方法论评审 SOP（草稿 · 每周一次）

> [!note] 文档状态
> 本文为草稿，目标位置：`00_Team/Guidelines/方法论评审 SOP.md`。
> review 后请用 Obsidian 的 Move file 搬运（保留反向链接）。
> 参考样板：[[Lessons 评审 SOP]]（节奏更紧凑，每 2 天一次；本 SOP 节奏更慢）。

## 0. 为什么节奏比 Lessons 慢

方法论与 lesson 的差别：

| 维度 | Lesson | 方法论 |
|---|---|---|
| 颗粒度 | 一条经验、一句话 | 一套可重复执行的流程 / 框架 |
| 验证成本 | 低，回顾即可 | 高，至少在 1 个 IP 内被实操验证过 |
| 推翻成本 | 低，撤回标签即可 | 高，已被引用的剧本 / 分镜会跟着错 |
| 评审节奏 | 每 2 天 | **每周 1 次**（建议固定周五 16:00–17:00） |

方法论一旦进入方法论银行，会被剧本 / 分镜 / 责编引用。错一条，连带污染下游。**慢一点、严一点是必要的**。

## 1. 适用范围

本 SOP 覆盖以下三种晋升路径：

| 路径 | 起点 | 终点 |
|---|---|---|
| **A · IP 内方法论提名** | 草稿（`20_Members/{自己}/Drafts/`） | `2-领域 Areas/{IP}-IP/方法论银行/` |
| **B · 方法论平台化**（跨 IP 共用） | 已存在的 IP 方法论 | `3-资源 Resources/平台层-方法论银行/` |
| **C · 外部方法论引入**（费曼 / SCQA / 麦基等大师方法） | 草稿 + 引文出处 | 视适用范围走 A 或 B |

**不在本 SOP 范围内**：
- ❌ 个人 lesson（走 [[Lessons 评审 SOP]]）
- ❌ canon / 世界观 / 角色档案（走 Lore Master 流程，不开放评审制）
- ❌ AI Digest 摘要（资源区，归档不评审）

## 2. 提名前的"作者自检"（不达标的不进队列）

作者在提名前必须满足以下硬条件，**评审人有权直接驳回未达标的提名**：

- [ ] 草稿位于 `20_Members/{自己}/Drafts/`
- [ ] 文件名格式：`方法论-{方法论名}-草稿.md`
- [ ] frontmatter 包含：`type: methodology-draft`、`author`、`created`、`tags: [methodology, draft]`
- [ ] 正文至少包含 4 节：**适用场景 / 执行步骤 / 失败模式 / 至少 1 个 IP 实操案例**
- [ ] 案例必须是**真实做过**的，链到对应故事 / 项目笔记（`[[充电宝鱼骨图]]` 这种）；不接受"我打算用"
- [ ] 如果是路径 C（外部引入），必须附原始出处（书 / 论文 / 视频 / 帖子 URL）

不强求字数，但通常合格草稿至少 800 字。

## 3. 候选标记（作者发起）

作者自检通过后，在草稿 frontmatter 加：

```yaml
tags:
  - methodology
  - draft
  - candidate-methodology   # ← 新增这行
```

并补 `proposed_scope` 字段，告诉评审人你认为它应该落到哪里：

```yaml
proposed_scope: ip          # ip | platform
proposed_ip: IDB-IP         # 仅 proposed_scope=ip 时填
```

加完标签后**留在 Drafts/**，不要自己搬到方法论银行——评审通过才搬。

## 4. 评审仪式

### 4.1 时间

每周五 16:00–17:00（**待团队确认后填入**），60 分钟为限。

> 注：方法论评审比 lessons 评审长，因为单条评审往往需要追问案例细节。如果队列超过 4 条，临时拆成两次。

### 4.2 参与人

| 角色 | 是否必到 |
|---|---|
| 团队 lead（主持） | 必到 |
| 被评审方法论的作者 | **必到，答辩** |
| 该方法论目标 IP 的 owner（路径 A） | 必到 |
| 各 phase lead（编剧 / 导演 / 后期） | 至少各 1 人 |
| Lore Master（路径 B，跨 IP 时） | 必到 |

作者缺席 → 该条延期到下一周。**不接受书面答辩代替到场**。

### 4.3 评审维度（4 维，比 lessons 多 1 维"可证伪"）

| 维度 | 通过标准 | 不通过示例 |
|---|---|---|
| **通用性** | 至少能在目标 scope（IP 或平台）内复用 ≥ 3 次 | "只在充电宝故事用过一次" |
| **可操作性** | 描述足够具体，新人读了能照做 | "保持节奏感"（太抽象，无法执行） |
| **非冗余** | 方法论银行 / 平台层内无等价或更好条目 | 已经有"三幕结构"，又来一篇"开端-发展-高潮" |
| **可证伪** | 给出该方法**不适用**的场景或失败标志 | "万能方法，任何时候都好用"（这种直接驳回） |

**4 维必须全过**。任一不过 → 驳回。

### 4.4 投票规则

不投票。**lead 决断 + 公开异议机制**：

- lead 综合答辩与各 phase lead 意见后做决定
- 若任一 phase lead 强烈异议（明确说"我反对晋升"），lead 不可单独通过 → 该条延期到下一周，期间作者与异议者 1v1 对齐
- 异议次数不限，但**同一条方法论被延期 ≥ 3 次自动驳回**（防止无限挂起）

## 5. 执行裁决

### 5.1 通过（路径 A · IP 内）

Lead 对 Claudian 说：

> 把 `[[方法论-{名}-草稿]]` 晋升到 `{IP}-IP` 方法论银行

Claudian 动作：
1. 复述意图请求二次确认（honor-system 权限确认）
2. 把草稿 frontmatter 改造：
   - `type: methodology-draft` → `type: methodology`
   - 移除 `tags` 里的 `draft` 和 `candidate-methodology`
   - 追加 `tags: [methodology-{ip}, ip-validated]`
   - 追加 `approved_at: YYYY-MM-DD`、`approved_by: <lead 名>`
3. **不自动搬运文件**。Claudian 仅完成 frontmatter 改造，搬运由 lead 在 Obsidian 里用 Move file 操作（保留反向链接）
4. 搬运目标：`2-领域 Areas/{IP}-IP/方法论银行/{方法论名}.md`
5. 搬运后，作者在该 IP 的 `方法论银行-MOC.md` 追加一行链接

### 5.2 通过（路径 B · 平台化）

前置条件：该方法论已经在 ≥ 3 个 IP 方法论银行里被实际引用，且 lead 召集了 ≥ 2 个 IP 的 owner 共同评审。

Lead 对 Claudian 说：

> 把 `[[{IP}-IP/方法论银行/{方法论名}]]` 平台化

Claudian 动作：
1. 复述意图请求二次确认
2. frontmatter 改造：
   - 追加 `tags: [methodology-platform, platform-validated]`
   - 追加 `validated_in_ips: [IP1, IP2, IP3]`
3. 由 lead 用 Move file 搬到 `3-资源 Resources/平台层-方法论银行/`
4. 原 IP 方法论银行里**保留一份指向平台层的指针笔记**（避免下游引用断链）：

```markdown
---
type: methodology-pointer
canonical: "[[3-资源 Resources/平台层-方法论银行/{方法论名}]]"
---
# {方法论名}
本方法已平台化，canonical 见上方 frontmatter 的 `canonical` 字段。
```

### 5.3 驳回

Lead 对 Claudian 说：

> 驳回 `[[方法论-{名}-草稿]]`

Claudian 动作：
1. 复述意图请求二次确认
2. 从草稿 `tags` 移除 `candidate-methodology`
3. **不删除草稿**，保留在作者的 Drafts/ 里
4. Lead **手写**评审意见追加到草稿正文末尾"## 评审意见"小节（不让 Claudian 代笔，保证作者读到真实反馈）

作者改进后可以重新提名（标签加回 `candidate-methodology`），无次数上限——但每次重新提名相隔至少 7 天，让作者有时间消化反馈。

## 6. 记录

每次评审结束，在 `00_Team/Guidelines/方法论评审-记录.md` 顶部追加一行（若该文件不存在，第一次评审时由 lead 创建）：

```
- YYYY-MM-DD 方法论评审：N 条入队，M 条通过（A: x / B: y），P 条驳回，Q 条延期
```

并把当周通过的方法论以 wikilink 形式列在该行下方，方便后续回溯。

## 7. 不在本仪式内做的事

- ❌ 不重写方法论内容（那是作者的活）
- ❌ 不评判方法论的"原创性"，只判 4 维标准
- ❌ 不在仪式外私下晋升
- ❌ Claudian 不自动搬运文件（避免反向链接断裂；搬运必须由人在 Obsidian 里操作）
- ❌ 不让 AI 代写"评审意见"

## 8. 如果某次没有评审人到齐

- 缺 lead → 整周跳过
- 缺作者 → 该条延期，其他正常评审
- 缺目标 IP owner（路径 A）或跨 IP owner（路径 B）→ 仅该条延期

`candidate-methodology` 标签会一直保留，下次继续。**不要因为没人评审就自动驳回**。

如果某条方法论候选超过 4 周仍未裁决，lead 在下一次评审里**优先过它**，避免无限积压。

## 9. 紧急通道（不常用）

如某条方法论是为了**修复正在污染剧本的错误方法**（例：发现"X 鱼骨结构"在 3 个故事里都导致 pacing 崩盘），可由任一 phase lead 发起紧急评审：

- 提名时 tags 追加 `urgent-review`
- lead 在 24 小时内召集临时评审会
- 评审维度不变（4 维全过）
- 通过后 Claudian 在 frontmatter 标 `urgency_reason: <理由>`，方便后续追溯

紧急通道**不能用来抢节奏**——必须有"已经在污染下游"的实证。

## 10. 修订记录

| 日期 | 修订人 | 内容 |
|---|---|---|
| 2026-05-25 | marx（草稿） | 初稿，基于 Lessons 评审 SOP 类比 + 方法论的特殊性扩展 |

---

> [!todo] review 待办
> - [ ] 团队 lead 拍板每周评审固定时间
> - [ ] 决定路径 B 的"≥ 3 个 IP 引用"阈值是否调整
> - [ ] 决定是否需要单独建 `00_Team/Guidelines/方法论评审-记录.md` 看板
> - [ ] review 通过后用 Move file 搬到 `00_Team/Guidelines/方法论评审 SOP.md`

---
文档编号: 平台-档-2026-LES-DUO
文档类型: 平台层 lessons · dual-Claude 协同工作法
版本: v1.0
状态: 活跃 · 提层自 IDB lessons.md L-003 + L-003 v2 子模式 1-3
最后更新: 2026-05-21
maintainer: ["@marx"]
ACCESS LEVEL: PLATFORM
aliases: [LES-DUO, dual-Claude-工作法]
---

# 平台-档-2026-LES-DUO · dual-Claude 协同工作法

> 文档编号:平台-档-2026-LES-DUO
> 文档类型:平台层 lessons · dual-Claude 协同纪律(跨 IP 共享)
> ACCESS LEVEL:PLATFORM

---

## 0. 这份文档是什么

整合 vault 中所有关于 **dual-Claude 协同(web Claude + Claudian)工作法** 的 lessons。

源条目(IDB lessons.md):

| 编号 | 描述 | 状态 |
|------|------|------|
| **L-003** | web Claude 无文件读权时推测 vault 状态不标"未实测"导致 false premise | 完整内容仍在 [[lessons\|IDB lessons]] · 本文为提层索引 + key takeaway |
| **L-003 v2 子模式 1** | 接力卡是 snapshot · vault 在产出后继续演化 · 接力卡不自动刷新 | 同上 |
| **L-003 v2 子模式 2** | 同一 marx 在不同会话/文档给出口径偏差 · 执行者需对照所有相关 snapshot | 同上 |
| **L-003 v2 子模式 3** | 接力卡列出的"红链白名单"可能漏列实际新增 wikilink | 同上 |

提层目的:让其他 IP / 其他 dual-Claude 协同场景能直接引用 `[[平台-档-2026-LES-DUO dual-Claude 协同工作法|平台-档-2026-LES-DUO]]` 而不需通过 IDB-internal 间接引用。

---

## 1. L-003 · web Claude 无文件读权时的 false premise 风险

**核心场景**:web Claude 给出推荐 · marx 拍板 · Claudian(有文件读权)落地执行。

**典型错误链**:
- web Claude 涉及具体文件内容 / 字段存在性 / 协议条款定义时,**基于描述 + 推理推测**
- 推测时**未显式标"假设未实测"** → 推荐里把"若 X 不存在"作为可能性之一,但口径上没强调"我没看过具体内容"
- Claudian 在 落地时**没有立即 push back**(差点直接执行 marx 拍板的字面指令)
- 实际:落地时一 grep 发现 premise 翻了

**正确做法**(双向):

### 1.1 web Claude(无文件读权一侧)

涉及具体文件内容、字段存在性、协议条款定义时,**必须显式标**:

- `(假设未实测 · 需 Claudian 校核 [文件名] [字段])`
- 或推荐里写**双分支**:"**若有**:动作 A / **若无**:动作 B / **请先校核**"

### 1.2 Claudian(有文件读权一侧)

接到 web Claude 转来的推荐 + marx 拍板时:

- **先读对应文件验证 premise**,**再**执行 marx 的字面指令
- 若 premise 翻了,**先报回 marx**,不要因为"marx 已拍板"就闷头执行
- 这是对 L-002 ground truth 原则的延伸:**间接证据 → 直接验证 → 才动手**

**完整事件 + 关联**:[[lessons|IDB lessons]] L-003

---

## 2. L-003 v2 子模式 1 · 接力卡是 snapshot · vault 演化不自动刷新

**核心结论**:接力卡产出时是某一时刻 snapshot,vault 在那之后继续演化(更多 follow-up 产出 / 更多文件落地 / 版本升级),接力卡**不会自动刷新**。

**实例**(2026-05-21 Phase 2 B1+B2 delta 实测发现):

- 接力卡 §3.1 A1/A2 标"v0.1 推测稿 · 待校核",实测 [[三联枢纽规范]] v1.0 / [[_canon-YAML-schema]] v1.1 **已闭合**
- 接力卡 §3.2 B3 标"待 Phase 2 物理迁移",实测 [[平台层-方法论银行]] 8 md / [[平台层-人才库]] 6 md / [[平台层-审稿系统]] 4 md **已就位**
- 接力卡 §1.2 只列 9-Inbox 2 份配套,实测 9-Inbox 有 4 份(_IDB反链待办 + followup-Q1边界 是接力卡时点后产出)

**应对**:web Claude 接力卡产出后**立即标 "snapshot 截止时点"**(典型:UTC 时间或 marx 会话 ID)· 涉及具体 vault state 时显式标 `(基于截止时点 zip · 需 Claudian 落地时刷新)`

**完整事件 + 关联**:[[lessons|IDB lessons]] L-003 v2 子模式 1

---

## 3. L-003 v2 子模式 2 · marx 不同会话口径偏差

**核心结论**:同一 marx 在不同会话/文档给出口径**偏差**(不是错,是不同时点 / 不同语境的合理变化)· **执行者需对照所有相关 snapshot**。

**实例**:

- 接力卡 §3.2 B2 列 **4 份** 平台版含 5DIM,9-Inbox/`交付清单.md` 只列 **3 份**(不含 5DIM)
- 三联实例命名 接力卡说 "IDB-档-2026-001-A/B/C",vault 实际是 [[IDB世界观-主-v2.1]] / [[名词索引-IDB-v1.1]] / [[永久不解释清单-IDB-v1.1]]
- 接力卡 §3.2 B1 描述路径 `1-项目 Projects/IDB/README.md`,vault 实际是 `2-领域 Areas/IDB-IP/_admin/README-IDB.md`

**应对**:Claudian 接到接力卡后,**对照所有相关 snapshot**(接力卡 / 交付清单 / followup / daily snapshot 等),把口径偏差列入 delta 报告 · 让 marx 拍板"以哪份为准"

**完整事件 + 关联**:[[lessons|IDB lessons]] L-003 v2 子模式 2

---

## 4. L-003 v2 子模式 3 · 接力卡红链白名单漏列

**核心结论**:接力卡列出的"预期红链白名单"可能**漏列**实际新增 wikilink(因为接力卡产出后 vault 演化 / 因为 web Claude 数错 / 因为某些 wikilink 在接力卡视野之外)。

**实例**(2026-05-21 实测):

- 接力卡 §4 说 **12 条** 预期红链,实测 `metadataCache.unresolvedLinks` 有 **14 条 active**(+ 3 条 false positive · 详见 [[平台-档-2026-LES-OBS Obsidian wikilink + DOM probe|LES-OBS]] §2 子模式 4)
- [[README-IDB]] 双份编号 bug(frontmatter `IDB-档-2026-107` / 正文 banner `IDB-档-2026-000`)web Claude 在 zip 里没看到 — 接力卡完全未提

**应对**:Claudian 在 B/C 段执行前,跑全 vault `unresolvedLinks` 扫描 · 与接力卡 §4 对照 · 把漏列项列入 delta 报告 · 与 false positive 一并过滤(子模式 4 + 子模式 3 联合应用)

**完整事件 + 关联**:[[lessons|IDB lessons]] L-003 v2 子模式 3

---

## 5. dual-Claude 协同 SOP(整合 L-003 + 3 子模式)

任何 web Claude → Claudian 协同动作的 **5 步 SOP**:

| 步 | 动作 | 责任方 |
|---|------|------|
| 1 | web Claude 产出推荐 / 接力卡 · **必须标 snapshot 截止时点 + (假设未实测) anchor** | web Claude |
| 2 | marx 读推荐 · 拍板(或追问) | marx |
| 3 | Claudian 接到 marx 拍板 + 接力卡 zip · **不立即执行** · 先做 delta 分析(接力卡 vs vault 实际,逐项 grep/view) | Claudian |
| 4 | Claudian 报 delta 给 marx(分叉项 / false positive / 漏列 / gap)· 等 marx 二次拍板 | Claudian → marx |
| 5 | marx 二次拍板后 Claudian 执行 · 每步给小 manifest · 完成后给段总结 | Claudian |

**反模式**:Claudian 看到 marx 拍板就跳过 step 3-4 直接执行(L-003 原始事件就差点这样)。

---

## 关联文档

- 源(完整内容):[[lessons|IDB lessons]] L-003 + L-003 v2 子模式 1-3
- 同平台 lessons:[[平台-档-2026-LES-OBS Obsidian wikilink + DOM probe|LES-OBS]](Obsidian 静态行为)/ [[平台-档-2026-LES-DAN PARA 重构 dangling references|LES-DAN]](PARA dangling)
- 入口:[[平台层-lessons-全局]]
- 治理:[[轻重提案二轨规范]] / [[跨IP修改广播协议-10人轻量版|跨 IP 修改广播协议]]

## Changelog

- **v1.0** · 2026-05-21 · @marx + @claude · Phase 2 收尾段 follow-up 3 · 提层自 IDB lessons.md(L-003 + L-003 v2 子模式 1-3)· 新增 §5 dual-Claude 协同 SOP(整合 5 步流程)

---

> 平台。

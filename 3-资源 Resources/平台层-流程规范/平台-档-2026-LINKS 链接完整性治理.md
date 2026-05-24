---
文档编号: 平台-档-2026-LINKS
文档类型: 平台层 · 流程规范 · 链接完整性治理
上游: "[[平台-档-2026-GIT 团队 Git 协作流程]]"
版本: v1.2
状态: v1.2 · 2026-05-24 · baseline 99.5% 健康度,23 dangling(P0 修脚本 + P1 数据清理 + P2 AI Digest 豁免落地完成)
最后更新: 2026-05-24
maintainer: ["@marx"]
ACCESS LEVEL: PLATFORM
aliases: [LINKS, 链接巡检, dangling links, 平台-档-2026-LINKS]
tags: [链接, dangling, 治理, ci, 平台规范]
---

# 平台-档-2026-LINKS · 链接完整性治理

> 文档编号:平台-档-2026-LINKS
> 文档类型:平台层流程规范 · 链接完整性治理
> ACCESS LEVEL:PLATFORM

---

## 0. 这份文档是什么

定义 vault 中 `[[wikilink]]` 的健康度治理机制:扫描脚本、CI 自动检查、新增 PR 必须不引入新的 dangling link。

> [!important] 为什么这事儿重要
> vault 的核心价值是「**笔记之间的关联**」。一旦链接坏了,知识网就开始破洞,而且**很难自愈** —— 没人会主动遍历所有笔记找断链。

---

## 1. 当前基线(2026-05-24 v1.2 升级后)

```
已索引笔记:    449  (v1.1: 449)
扫描 md 文件:  493  (v1.1: 493)
总 wikilink:   4576 (v1.1: 4554)
dangling 数量: 23   (v1.1: 441) ← -418!
豁免数量:      221  (v1.1: 0)
健康度:        99.5%(v1.1: 90.32%) ← +9.18 个百分点
```

> [!success] v1.2 一次性达成 v2.0 目标
> P0(脚本修)+ P1(数据清理)+ P2(AI Digest 豁免)三步并 1 个 PR 完成,
> dangling 从 441 → **23**,健康度从 90.32% → **99.5%**(原计划 v2.0 2027 才能到 ≥98%)。
> 详细动作清单见 [[2-领域 Areas/vault治理/dangling-清理路线图-v1.2]] § 综合行动计划。

> [!note] 23 条剩余 dangling 是什么
> 主要是 Mnemosyne 启动相关的「计划中但还没建」笔记(如 `平台-档-2026-5DIM` / `Mnemosyne 副轨晋升 gate` / `跨IP修改广播协议`),
> 以及 `[[重-13→16阶段升级-2026-05-23]]` 这个未建的 change-management 文档。
> 这些会随 Phase 3 任务 A · Mnemosyne 启动时自然清理(见 Issue #12)。

> [!note] dangling 数量为啥这么多
> 主要原因(按贡献度排序):
> 1. **PARA 重构 + schema 演进**:11→13→16 STAGE / 2→3 GATE / TRIG v1.0→v1.1 升级期间的过渡引用
> 2. **占位类 wikilink**:`[[X]]`、`[[L-002]]`、`[[平台-档-2026-LES-XXX]]`、`[[待建笔记]]`
> 3. **跨章节细粒度引用**:`[[作者品味-跨IP §2]]`(章节符 § 不算标准 Obsidian 格式)
> 4. **归档与活跃文件断链**:部分文件归档到 `4-归档 Archives/` 后仍有外部引用
> 5. **IDB / Mnemosyne 双 IP 实例化引用**:5DIM-小说版 / 5DIM-剧本版 等子文档很多尚未建,先行 anchor
>
> **不要求一次性清零**,治理目标是「**净增为零**」:不允许新 PR 让 dangling 数变大。
> 见 §4 分阶段目标。

---

## 2. 巡检工具

### 2.1 本地手动跑

```bash
cd /path/to/company-brain

# 默认输出:人类可读报告
python3 scripts/check-links.py

# JSON 输出(供工具消费)
python3 scripts/check-links.py --json | jq '.summary'

# 严格模式(有 dangling 就退出码 1,可入本地 pre-push hook)
python3 scripts/check-links.py --strict
```

### 2.2 GitHub Actions 自动跑

`.github/workflows/link-check.yml` 在每个 PR 触发:

| 事件 | 行为 |
|---|---|
| PR 改动 `**/*.md` | 自动跑巡检 + 评论到 PR |
| PR 改动脚本本身 | 同上 |
| 手动触发(workflow_dispatch)| 任何时候可在 Actions 页面手动跑 |

PR 评论内容(示例):
```
🔗 link-check 报告
| 指标 | PR 分支 | main 基线 |
|---|---|---|
| dangling links | 443 | 441 |
| 总 wikilinks | 4560 | - |
| 健康度 | 90.29% | - |

⚠️ 新增了 2 条 dangling link
```

### 2.3 匹配规则(简要)

| 形式 | 检查方式 |
|---|---|
| `[[note]]` | 全 vault 找 `note.md`(case-insensitive) |
| `[[folder/note]]` | 优先按相对路径找 |
| `[[note#heading]]` | 只查 `note` 存在,**不深查 heading**(代价大) |
| `[[note#^block]]` | 同上 |
| `[[note\|alias]]` | 检查 `note`,alias 仅显示 |
| `![[image.png]]` | 检查 attachment 存在 |
| 代码块内 `[[...]]` | **跳过**(避免示例代码误报) |

### 2.4 跳过的目录

为减少噪音 + 加速,以下目录不扫:
- `.obsidian/` `.claude/` `.claudian/` `.git/` `.github/`
- `node_modules/`
- `attachments/`(不会含 wikilink)
- `4-归档 Archives/`(归档默认不查;**有需要可调脚本里 SKIP_DIRS**)

---

## 3. 工作流:遇到 dangling 怎么处理

### 3.1 PR 评论显示「新增了 N 条 dangling」

四种可能:

| 原因 | 处理 |
|---|---|
| 我改名 / 移动了文件,反向链接没改 | **改正反向链接**(用 Obsidian 全局搜索 + 替换) |
| 我新建了一个 `[[xxx]]` 但目标还没建 | 是有意占位 → §3.2;不是 → 改成无 link 或建文件 |
| 我删了文件,但其他文件还引用它 | 删除引用,或恢复文件,或改成普通文本 |
| 误报(脚本不认识某种语法)| 在 PR 里说明,贴出来给 marx 判断 |

### 3.2 占位 wikilink 的合法用法

有时候你想故意留个 `[[待建笔记]]` 作为 TODO 提示。**这种情况允许**,但有条件:

- 在 frontmatter 加 `placeholder_links: true`
- 或在那行旁注释 `<!-- placeholder: 计划在 IDB-002 项目结束时建 -->`

未来脚本可识别这两种豁免,目前**先靠 PR review 把关**。

### 3.3 改名 / 移动文件的反向链接修复 SOP

Obsidian 在 Settings → Files & Links 里有 "Automatically update internal links"。**确认开启**。

操作流:
1. **确认 Auto-update internal links 已开**(Settings → Files & Links)
2. 在 Obsidian 里用 F2 / 右键 rename 改名(**别用文件系统 mv**)
3. Obsidian 会自动更新所有 wikilink
4. 跑一次 `python3 scripts/check-links.py` 确认 health 没掉
5. commit

> [!warning] 终端 mv 不会触发 Obsidian 重命名
> 用 `mv old.md new.md` 在终端改名,**Obsidian 不知道**,反向链接全断。**永远用 Obsidian 内的重命名**。

---

## 4. 治理目标(分阶段)

| 阶段 | 目标 | 时间表 | 状态 |
|---|---|---|---|
| **v1.0** | 92.14% / 340 dangling · 16STAGE 升级前 | 2026-05-24 早 | 已退役(同日被覆盖) |
| **v1.1** | 90.32% / 441 dangling · 16STAGE 升级后 · 净增为零 | 2026-05-24 中 | 已退役(同日被 v1.2 覆盖) |
| **v1.2 当前** | **99.5% / 23 dangling** · P0+P1+P2 完成 | 2026-05-24 晚 | ✅ **达成** |
| v1.3 | clean up 剩余 23 条(Mnemosyne 启动时一起做) | 2026-Q3 | 与 Issue #12 绑定 |
| v2.0 | 健康度 100%,strict 模式入 ruleset + heading-level 深查 | 2027 | 规划中 |

> [!success] v1.2 一次性达成,提前 2 年半
> 原计划 v2.0 才到 ≥98%,实际通过 1 PR 直接到 99.5%。关键改进:
> - **修脚本 4 件**(P0):转义 `\|` 还原 / `§` anchor / 归档纳入 index / placeholder 模式豁免
> - **数据清理 1 件**(P1):Claudian 接入 v1.0 → 团队-Obsidian-Git-接入SOP(8 处)
> - **AI Digest 豁免**(P2):22 个源文件加 `placeholder_links: true` frontmatter

---

## 5. 与其他治理文档的关系

```
平台-档-2026-LINKS(本文)        ← wikilink 健康度
        ↓ 谁触发巡检
平台-档-2026-GIT v1.1            ← PR 工作流(触发 Actions)+ 16STAGE/3GATE gate 与 PR 对应
        ↓ 改名 / 移动的反向链接规则
[[CLAUDE]] §1.1 链接与引用       ← 双链优先 / 不破坏关系
```

### 5.1 16STAGE / 3GATE 升级如何影响本规范

平台层 schema 升级(13→16 STAGE / 2→3 GATE)对链接治理的直接影响:

| 影响 | 现状 | 治理动作 |
|---|---|---|
| 旧名 `13STAGE` `2GATE` 引用变断链 | 已转为「残留壳指针」,未真断 | 不主动清理(残留壳本身是有意保留的过渡) |
| 新名 `16STAGE` `3GATE` 反向被引用不完整 | 部分 IDB 子文档未回写 | v1.2 阶段清理 |
| 5DIM-小说版 / 5DIM-剧本版 子文档 anchor 但未建 | 41+ 处占位引用 | 等 IDB / Mnemosyne 实例化时跟进 |
| Mnemosyne-银河遗纪 路径修正 | 已完成 | ✅ 不再产生新断链 |

---

## 6. 已知 false positive 模式

脚本目前已知会误报的情况(后续版本修):

| 模式 | 例子 | 现状 |
|---|---|---|
| 章节符 `§` | `[[作者品味-跨IP §2]]` | 误报为 dangling | 等 v1.1 加豁免 |
| 转义 `\]]` | `[[xxx\]]` | 当作 link 解析 | 等 v1.1 改正则 |
| 嵌套 `[[[xxx]]` | `[[[名词索引-IDB-v1.1]]` | 当作两个 link | 用户改写法即可 |
| URL fragment `#` | `[[note#^abc]]` | 仅查 note,不查 ^abc | v1.0 设计如此 |

---

## 7. 版本记录

| 版本 | 日期 | 改动 | 维护人 |
|---|---|---|---|
| v1.0 | 2026-05-24 | 落地版,baseline 92.14%, 340 dangling(当日即被升级覆盖) | @marx |
| v1.1 | 2026-05-24 | 同期对齐 16STAGE/3GATE/TRIG v1.1 升级:baseline 重设 90.32% / 441 dangling | @marx |
| v1.2 | 2026-05-24 | P0(脚本修 4 件)+ P1(Claudian 接入 v1.0→新 SOP 8 处)+ P2(AI Digest 22 文件 frontmatter 豁免)一并落地;baseline 99.5% / 23 dangling;一次性达成原计划 v2.0(2027)的 ≥98% 目标 | @marx |

---

## 🔗 关联

- [[平台-档-2026-GIT 团队 Git 协作流程]](v1.1 同期对齐)
- [[平台-档-2026-16STAGE 16 阶段流水线]](升级源头)
- [[平台-档-2026-3GATE 三 PROJECT LAW gate 标准]](升级源头)
- [[平台-档-2026-TRIG 触发语驱动协议]](v1.1)
- [[平台-档-2026-SEC 敏感内容治理]]
- [[平台-档-2026-OPLG Obsidian 插件与主题治理]]
- `scripts/check-links.py` 脚本本体
- `.github/workflows/link-check.yml` workflow
- [[CLAUDE]] §1.1 链接与引用规则

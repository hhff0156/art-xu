---
文档编号: 平台-档-2026-LINKS
文档类型: 平台层 · 流程规范 · 链接完整性治理
上游: "[[平台-档-2026-GIT 团队 Git 协作流程]]"
版本: v1.0
状态: v1.0 · 2026-05-24 落地 · baseline 92.14% 健康度,340 dangling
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

## 1. 当前基线(2026-05-24)

```
已索引笔记:    438
扫描 md 文件:  482
总 wikilink:   4326
dangling 数量: 340
健康度:        92.14%
```

> [!note] dangling 数量为啥这么多
> 主要原因:
> 1. PARA 重构期间留下的旧引用(13STAGE → 16STAGE 等 schema 演进)
> 2. 占位类 wikilink:`[[X]]`、`[[L-002]]`、`[[平台-档-2026-LES-XXX]]`
> 3. 跨章节细粒度引用:`[[作者品味-跨IP §2]]`(章节符 § 不算标准 Obsidian 格式)
> 4. 部分文件被归档但仍有外部引用
>
> **不要求一次性清零**,治理目标是「**净增为零**」:不允许新 PR 让 dangling 数变大。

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
| dangling links | 342 | 340 |
| 总 wikilinks | 4332 | - |
| 健康度 | 92.10% | - |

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

| 阶段 | 目标 | 时间表 |
|---|---|---|
| **v1.0 当前** | 不增不减,baseline 92.14% | 已生效 |
| v1.1 | 健康度 ≥ 95%,clean up 占位 | 2026-Q3 |
| v1.2 | 健康度 ≥ 98%,strict 模式入 ruleset(dangling 增 ⇒ block PR)| 2026-Q4 |
| v2.0 | 健康度 100%,加 heading-level 深查 | 2027 |

---

## 5. 与其他治理文档的关系

```
平台-档-2026-LINKS(本文)        ← wikilink 健康度
        ↓ 谁触发巡检
平台-档-2026-GIT                 ← PR 工作流(触发 Actions)
        ↓ 改名 / 移动的反向链接规则
[[CLAUDE]] §1.1 链接与引用       ← 双链优先 / 不破坏关系
```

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
| v1.0 | 2026-05-24 | 落地版,baseline 92.14%, 340 dangling | @marx |

---

## 🔗 关联

- [[平台-档-2026-GIT 团队 Git 协作流程]]
- [[平台-档-2026-SEC 敏感内容治理]]
- [[平台-档-2026-OPLG Obsidian 插件与主题治理]]
- `scripts/check-links.py` 脚本本体
- `.github/workflows/link-check.yml` workflow
- [[CLAUDE]] §1.1 链接与引用规则

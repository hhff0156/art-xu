---
文档编号: 平台-档-2026-LINKS
文档类型: 平台层 · 流程规范 · 链接完整性治理
上游: "[[平台-档-2026-GIT 团队 Git 协作流程]]"
版本: v1.3
状态: v1.3 · 2026-05-30 · 基线重置 / 分层治理 / 803 dangling / 91.75% 健康度
最后更新: 2026-05-30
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

定义 vault 中 `[[wikilink]]` 的健康度治理机制:扫描脚本、CI 自动检查、新增 PR 在 strict 区**不得引入新的 dangling**;report-only 区只报不拦;placeholder 区(原始知识图谱)走 frontmatter 豁免。

> [!important] 为什么这事儿重要
> vault 的核心价值是「**笔记之间的关联**」。一旦链接坏了,知识网就开始破洞,而且**很难自愈**——没人会主动遍历所有笔记找断链。

---

## 1. 当前基线(2026-05-30 v1.3 重置后)

```
已索引笔记:    1129  (v1.2: 449)
扫描 md 文件:  1283  (v1.2: 493)
总 wikilink:   ~9709 (v1.2: 4576)
dangling 数量: 803   (v1.2: 23)
豁免数量:      9     (v1.2: 221,大量旧豁免随 v1.3 重清)
健康度:        91.75% (v1.2: 99.5%)
```

> [!warning] 为什么从 99.5% → 91.75%
> 不是回退,而是 6 天体量翻倍 + 重新校准:
> - **Mnemosyne 银河遗纪 IP 完整建仓**:新增数百份 IP 资产(纪元/_canon-*/方法论银行/素材),其中大量 wikilink 指向计划中但还没建的笔记
> - **AI Digest 入库**:`3-资源 Resources/AI Digest*/` 增加 500+ 知识图谱节点,大量红链是"待补"的人物/公司/模型/概念
> - **vault 总笔记数 449 → 1129**(+151%),总 wikilink 4576 → ~9709(+112%);旧 23 基线已完全失真
>
> v1.2 → v1.3 的根本变化:从「**追求 99%+ 全 vault 健康度**」改为「**分层治理:活动区 strict / 资料区 report-only / 知识图谱区 placeholder 豁免**」(marx 决议 2026-05-30 §5)。

---

## 2. dangling 分层(2026-05-30 实测)

按一级目录聚合 803 条 dangling:

| 区域 | 条数 | 占比 | 治理层 |
|---|---:|---:|---|
| `3-资源 Resources/` | 537 | 66.9% | 拆分(见 §2.1) |
| `20_Members/` | 205 | 25.5% | Drafts 区 placeholder;其他 strict |
| `2-领域 Areas/` | 23 | 2.9% | **strict** |
| `Inbox/` | 17 | 2.1% | report-only |
| `00_Team/` | 11 | 1.4% | **strict** |
| `1-项目 Projects/` | 5 | 0.6% | **strict** |
| `AGENTS.md` | 3 | 0.4% | **strict** |
| `CLAUDE.md` | 2 | 0.2% | **strict** |

### 2.1 `3-资源 Resources/` 细分

| 子区 | 条数 | 治理层 |
|---|---:|---|
| AI Digest Items | 321 | placeholder(frontmatter `placeholder_links: true`) |
| AI Digest | 121 | placeholder |
| AI Digest wiki | 44 | placeholder + 高频实体补 stub |
| ai-course | 35 | placeholder |
| 开发概念辨析 | 6 | **strict** |
| 平台层-人才库 | 3 | **strict** |
| 方法论 Methodology | 2 | **strict** |
| 平台层-skill进化-Hermes | 2 | **strict** |
| 平台层-审稿系统-Hermes | 1 | **strict** |
| 平台层-流程规范 | 1 | **strict**(本文档所在) |
| LLMWiki | 1 | placeholder |

### 2.2 `20_Members/` 细分

| 子区 | 条数 | 治理层 |
|---|---:|---|
| marx(主要 Drafts) | 200 | Drafts 子目录 placeholder;非 Drafts 区 **strict** |
| xingdonghao | 3 | **strict** |
| ff4551987 | 2 | 决议 4 删除后自然清零 |

---

## 3. 三层治理(marx 决议 2026-05-30 §5 落地)

### 3.1 strict 区(必修,CI 拦门)

任何 PR 触碰以下区域**新增 dangling 即 CI 阻断**:

- `1-项目 Projects/**`
- `2-领域 Areas/**`
- `00_Team/**`
- `CLAUDE.md`、`AGENTS.md`、`首页.md`
- `3-资源 Resources/平台层-**/`
- `3-资源 Resources/方法论*/`
- `3-资源 Resources/开发概念辨析/`
- `20_Members/{user}/`(根目录,不含其下 `Drafts/`)

合计当前 dangling ≈ **44** 条,纳入清零计划(见 §5)。

### 3.2 report-only 区(不拦门,仅 CI 上报)

- `Inbox/**`
- `3-资源 Resources/AI Digest*/`(若未启用 placeholder 豁免)
- `3-资源 Resources/ai-course/**`(若未启用 placeholder 豁免)
- `3-资源 Resources/LLMWiki/**`

### 3.3 placeholder 区(frontmatter 豁免,不计入 dangling)

策略:在区域内文件 frontmatter 加 `placeholder_links: true`,由 `scripts/check-links.py` v1.2 起的文件级豁免机制处理。

候选区:
- `3-资源 Resources/AI Digest Items/**` (321 条)
- `3-资源 Resources/AI Digest/**` (121 条)
- `3-资源 Resources/AI Digest wiki/**` (44 条)
- `3-资源 Resources/ai-course/**` (35 条)
- `20_Members/marx/Drafts/**` (~200 条)

加 `placeholder_links: true` 不等于"放弃维护",而是**承认这是知识图谱生长中的红链**,主要价值不在被解析,而在被锚定。

### 3.4 行内豁免(v1.3 新增)

如果某条 wikilink 是**确定要保留的占位**(例如计划中的产物锚点),在该行末尾加 HTML 注释:

```markdown
- [[未来要建的方法论文档]] <!-- placeholder: 等 IDB 第 7 个故事立项时建 -->
```

`scripts/check-links.py` v1.3 起会识别同行 `<!-- placeholder: ... -->` 并把该行所有 wikilink 标 `inline_placeholder_comment` 豁免。**比 frontmatter 豁免粒度更细**,适合活动区内的零星占位。

---

## 4. 高频实体 stub note 补建

对 placeholder 区红链做频次统计,**被引用 ≥ 5 次**的红链补一行 stub note(最小 frontmatter + 一行说明),让知识图谱不再悬空:

```bash
python3 scripts/check-links.py --json | python3 -c "
import sys, json
from collections import Counter
d = json.load(sys.stdin)
c = Counter(x['target'] for x in d['dangling'])
for t, n in c.most_common(50):
    if n >= 5: print(n, t)
"
```

新建的 stub note 落 `3-资源 Resources/AI Digest wiki/概念_xxx.md`(按现有模板)。

---

## 5. 巡检工具

### 5.1 本地手动跑

```bash
cd /path/to/company-brain

# 默认输出:人类可读报告
python3 scripts/check-links.py

# JSON 输出(供工具消费)
python3 scripts/check-links.py --json | jq '.summary'

# 严格模式(有 dangling 就退出码 1,可入本地 pre-push hook)
python3 scripts/check-links.py --strict
```

### 5.2 GitHub Actions 自动跑

`.github/workflows/link-check.yml` 在每个 PR 触发:

| 事件 | 行为 |
|---|---|
| PR 改动 `**/*.md` | 自动跑巡检 + 评论到 PR |
| PR 改动脚本本身 | 同上 |
| 手动触发(workflow_dispatch) | 任何时候可在 Actions 页面手动跑 |

v1.3 改用 `git worktree add` 取 main 基线,不污染 PR 工作区。

PR 评论格式(示例):

```
🔗 link-check 报告
| 指标 | PR 分支 | main 基线 |
|---|---|---|
| dangling links | 805 | 803 |
| 总 wikilinks | 9712 | - |
| 健康度 | 91.71% | - |

⚠️ 新增了 2 条 dangling link
```

### 5.3 匹配规则(简要)

| 形式 | 检查方式 |
|---|---|
| `[[note]]` | 全 vault 找 `note.md`(case-insensitive) |
| `[[folder/note]]` | 优先按相对路径找 |
| `[[note#heading]]` | 只查 `note` 存在,**不深查 heading** |
| `[[note#^block]]` | 同上 |
| `[[note\|alias]]` | 检查 `note`,alias 仅显示 |
| `![[image.png]]` | 检查 attachment 存在 |
| 代码块内 `[[...]]` | **跳过**(避免示例代码误报) |

### 5.4 跳过的目录

为减少噪音 + 加速:

- `.obsidian/` `.claude/` `.claudian/` `.git/` `.github/`
- `node_modules/`
- `attachments/`
- `4-归档 Archives/`(作为「源」不扫;作为「目标」可被解析)

---

## 6. 工作流:遇到 dangling 怎么处理

### 6.1 PR 评论显示「新增了 N 条 dangling」

| 原因 | 处理 |
|---|---|
| 我改名/移动了文件,反向链接没改 | 改正反向链接(Obsidian 全局搜索+替换,或重新走 Move file) |
| 我新建了一个 `[[xxx]]` 但目标还没建 | 有意占位 → §6.2;不是 → 改成无 link 或建文件 |
| 我删了文件,但其他文件还引用它 | 删除引用,或恢复文件,或改成普通文本 |
| 误报(脚本不认识某种语法) | 在 PR 里说明,贴出来给 marx 判断 |

### 6.2 占位 wikilink 的合法用法(3 种豁免)

| 方式 | 用法 | 适用场景 |
|---|---|---|
| **文件级**(v1.2+) | frontmatter `placeholder_links: true` | 整文件都是占位类内容(知识图谱原始笔记) |
| **模式级**(v1.2+) | `[[X]]` / `[[L-001]]` / `[[xxx-XXX]]` 自动豁免 | 文档示例 / lesson 编号占位 |
| **行内级**(v1.3+) | 同行加 `<!-- placeholder: 计划在 X 项目立项时建 -->` | 活动区内的单条计划性占位 |

### 6.3 改名 / 移动文件的反向链接修复 SOP

Obsidian Settings → Files & Links → 确认 "Automatically update internal links" 开启。

操作流:
1. **确认 Auto-update internal links 已开**
2. 在 Obsidian 里 F2 / 右键 rename 改名(**别用文件系统 mv**)
3. Obsidian 自动更新所有 wikilink
4. 跑一次 `python3 scripts/check-links.py` 确认 health 没掉
5. commit

> [!warning] 终端 mv 不会触发 Obsidian 重命名
> 用 `mv old.md new.md` 在终端改名,Obsidian 不知道,反向链接全断。**永远用 Obsidian 内的重命名**(或 obsidian-cli skill)。

---

## 7. 治理目标(分阶段)

| 阶段 | 目标 | 时间表 | 状态 |
|---|---|---|---|
| v1.0 | 92.14% / 340 dangling · 16STAGE 升级前 | 2026-05-24 | 已退役 |
| v1.1 | 90.32% / 441 dangling · 16STAGE 升级后 | 2026-05-24 | 已退役 |
| v1.2 | **99.5%** / 23 dangling · P0+P1+P2 完成(vault 体量小) | 2026-05-24 | 已退役 |
| **v1.3 当前** | **91.75%** / 803 dangling · 基线重置 + 三层治理 | 2026-05-30 | ✅ **达成** |
| v1.3.1 | placeholder 区 frontmatter 批量注入完成(~521 文件) | +1 周 | 等 marx 批量授权 |
| v1.3.2 | strict 区清零(44 条) + 高频 stub 补建(≥ 5 次) | +2 周 | |
| v1.4 | strict 区 100% + 全 vault 健康度 ≥ 99% | +1 月 | 与决议 5 目标对齐 |
| v2.0 | CI strict 模式入分支保护;heading-level 深查 | TBD | 规划中 |

> [!note] 为什么不一次性回到 99%
> v1.2 的 99.5% 是在 vault 449 篇笔记规模下做到的。现在 1129 篇 + 还在涨,Mnemosyne IP 的"未建笔记锚点"是 by-design 的成长缝隙。
> 三层治理让活动区维持 strict、知识图谱区允许成长,是更长期可维护的策略。

---

## 8. 与其他治理文档的关系

```
平台-档-2026-LINKS(本文)        ← wikilink 健康度
        ↓ 谁触发巡检
平台-档-2026-GIT v1.1            ← PR 工作流(触发 Actions)+ 16STAGE/3GATE gate 与 PR 对应
        ↓ 改名 / 移动的反向链接规则
[[CLAUDE]] §1.1 链接与引用       ← 双链优先 / 不破坏关系
[[CLAUDE]] §0 写权限             ← strict 区与写权限红区高度重合
```

### 8.1 16STAGE / 3GATE 升级如何影响本规范

| 影响 | 现状 | 治理动作 |
|---|---|---|
| 旧名 `13STAGE` `2GATE` 引用变断链 | 已转「残留壳指针」,未真断 | 不主动清理 |
| 新名 `16STAGE` `3GATE` 反向被引用不完整 | 部分 IDB 子文档未回写 | strict 区清零阶段处理 |
| 5DIM-小说版 / 5DIM-剧本版 子文档 anchor 但未建 | 41+ 处占位引用 | 行内 placeholder 豁免兜底 |
| Mnemosyne-银河遗纪 IP 大量未建笔记锚点 | 数百处 | 启用 frontmatter `placeholder_links: true` |

---

## 9. 已知 false positive 模式

| 模式 | 例子 | 处理 |
|---|---|---|
| 章节符 `§` | `[[作者品味-跨IP §2]]` | v1.2 已修(§ 当 anchor) |
| 转义 `\]]` | `[[xxx\]]` | v1.2 已修(末尾 `\` 跳过) |
| 嵌套 `[[[xxx]]` | `[[[名词索引-IDB-v1.1]]` | 当作两个 link;用户改写法即可 |
| URL fragment `#` | `[[note#^abc]]` | 仅查 note,不查 ^abc(v1.0 设计如此) |

---

## 10. 版本记录

| 版本 | 日期 | 改动 | 维护人 |
|---|---|---|---|
| v1.0 | 2026-05-24 | 落地版,baseline 92.14%/340 dangling | @marx |
| v1.1 | 2026-05-24 | 16STAGE/3GATE/TRIG v1.1 升级对齐:90.32%/441 | @marx |
| v1.2 | 2026-05-24 | P0(脚本修)+P1(数据清理)+P2(AI Digest 豁免);99.5%/23 | @marx |
| **v1.3** | **2026-05-30** | **基线重置**:vault 6 天体量翻倍(Mnemosyne 建仓 + AI Digest 入库),dangling 23→803,health 99.5%→91.75%;**引入 strict / report-only / placeholder 三层治理**;脚本 v1.3 加 inline placeholder 豁免;CI 改 `git worktree` 取基线 | @marx |

---

## 🔗 关联

- [[平台-档-2026-GIT 团队 Git 协作流程]]
- [[平台-档-2026-16STAGE 16 阶段流水线]]
- [[平台-档-2026-3GATE 三 PROJECT LAW gate 标准]]
- [[平台-档-2026-TRIG 触发语驱动协议]]
- [[平台-档-2026-SEC 敏感内容治理]]
- [[平台-档-2026-OPLG Obsidian 插件与主题治理]]
- `scripts/check-links.py` 脚本本体(v1.3)
- `.github/workflows/link-check.yml` workflow
- [[CLAUDE]] §1.1 链接与引用规则
- [[CLAUDE]] §0 写权限(strict 区与红区高度重合)

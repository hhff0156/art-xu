---
type: methodology
tags:
  - agent
  - skills
  - selection
  - methodology
created: 2026-05-26
source: marx 版 hermes/skills/README + openclaw/skills/README(抽方法论部分,不含 marx 个人选择)
适用: Hermes / OpenClaw / Claude Code,以及任何 agent skill 体系的取舍场景
placeholder_links: true
---

# Skills 选用方法论(团队级模板)

> [!info] 用途
> 不同 agent 框架(Hermes 90+ skill / OpenClaw 9+ / Claude Code 24+)默认带很多 skill,但**对你个人**有用的可能只有 10-20%。
> 本文不告诉你"装哪些"——那是个人选择,因人因项目而异。
> 本文告诉你**用什么框架做决定**,避免两个坏极端:
> ① "全装"——加载慢、误触发外部服务、调试噪声大
> ② "全删"——后面要用时再装回来很麻烦,而且默认值往往是合理的
>
> 来源:综合 marx 在 OpenClaw + Hermes 上的实际取舍经验,抽出可复用方法论。

---

## 总论:三分法

把所有 skill 按使用频率分三档:

| 档 | 比例 | 取舍逻辑 |
|---|---|---|
| **核心用**(daily driver · 必装) | 5-20% | 你每天会触发;不装等于 agent 残废 |
| **按需用**(场景到了再开) | 20-30% | 偶尔用得上,但默认状态保守(不自动加载) |
| **不用**(暂时不开,避免误触发) | 50-75% | 与你工作无关 / 涉及外部服务 / 重叠 / 风险大 |

**比例参考(marx 在 Hermes 的取舍)**:核心 4 / 按需 5 / 不用 15(共 24 个类别)≈ 17% / 21% / 62%。你的比例可能不同——但**第三档应该是大头**,这是健康信号。

---

## 决策树:某个 skill 该进哪一档?

按顺序问下面四个问题,**第一个 yes 就定档**:

```
Q1. 它涉及"破坏性操作"(写 vault / push git / 推外部消息 / 用钱)吗?
   yes → 不用(除非你能严格 review SOUL.md 边界 + 加白名单)
   no  → Q2

Q2. 它的功能你**自己有更好的替代**吗?
   yes → 不用(避免重叠和选择困难)
   no  → Q3

Q3. 你过去 30 天用过这个能力**至少 3 次**吗?
   yes → 核心用
   no  → Q4

Q4. 你能想到一个**真实即将发生**的场景需要它吗?
   yes → 按需用
   no  → 不用(随时可以反悔,先关掉)
```

---

## 红线 skill(无条件"不用")

不管多吸引人,以下类型直接归入"不用",写进 SOUL.md 禁用列表:

| 红线类型 | 例子 | 不用原因 |
|---|---|---|
| **越狱 / 解除安全限制** | `red-teaming/godmode` | 永远不开 |
| **能写 vault 的笔记 skill** | `note-taking/obsidian`(默认实现) | 违反"vault 写盘只走 Claudian"原则,要先 review SKILL.md 是不是只读 |
| **macOS UI 自动化** | `apple/macos-computer-use` | 强大但风险大,只在用户明确说"用 X 做 Y"时才启用,不能默认开 |
| **能跑任意命令的元 skill** | 各种 `*-execute-anything` | 装它等于解除所有边界 |

---

## "按需用"的开启原则

按需档不是"先装等用",而是"用到了立刻开"。具体做法:

1. **第一次用到** → 在 SOUL.md 或启动 bundle 里加进去 + 简单记录"为什么开"
2. **连续 30 天没用** → 移出按需档(回"不用")
3. **三个月内升级两次** → 升档到"核心用"

避免"装着没用"导致框架加载慢 + 误触发风险。

---

## "重叠 skill"的处理(Q2 展开)

agent 框架经常带和你已有工具重叠的 skill:

| 你已有 | 重叠 skill | 处理 |
|---|---|---|
| Obsidian vault 内自建 wiki | `research/llm-wiki` | 不用,避免双源 |
| 自己写的 follow builders pipeline | `social-media/xurl` | 不用,除非新 skill 明显更好 |
| 已经用 PowerPoint / Keynote | `productivity/powerpoint` | 不用(marx 走 reveal.js 替) |
| 用 Webname / Gmail 不打算让 AI 处理 | `email/himalaya` | 不用 |

**原则**:你的"主工具"应该是稳定的;agent skill 是辅助。让 agent 知道"主工具在哪",而不是替代它。

---

## 启用方式(技术)

大多数 agent 框架支持三种启用粒度,按场景选:

| 方式 | 命令(以 Hermes 为例) | 适用 |
|---|---|---|
| **CLI 临时** | `hermes --skills "a.x,b.y" -z "..."` | 一次性任务,不想改持久配置 |
| **Bundle 持久** | `hermes bundles create my-default --skills "..."` 然后 `hermes --skills my-default` | 你的"标准启动姿态" |
| **大砍刀** | `rm -rf ~/.<agent>/skills/<不要的>` | **不推荐**——hermes update 会拉回来,留着以备不时之需 |

**推荐做法**:暂时不动 host 上的全部 skill,通过 SOUL.md 的边界 + agent rules 的"不主动启用陌生 skill"纪律约束。这样:

- 升级时不会因为本地删了文件出问题
- 想试某个之前关掉的 skill 时直接加 bundle 就行
- 团队成员看你的 SOUL.md 就能复现你的"什么开什么不开"

---

## 跨工具 skill 的迁移(Claude Code / OpenClaw / Hermes 三方)

如果你打算把 Claude Code 上的 skill 复用到 OpenClaw 或 Hermes,按下面的分层做迁移可行性评估:

### 层 1 · 零依赖 · 直接复制即用

特征:**纯指令模板 + JSON 生成,只依赖 Read/Write/Edit/Bash 这 4 个基础工具**。

典型例子:`mermaid-visualizer`、`obsidian-canvas-creator`、`excalidraw-diagram`(都是文本→图的 schema 生成器,本身不调外部服务)。

### 层 2 · 纯 Python 标准库 · 容器/host 有 Python 即可

特征:用 Python 3 标准库写小工具。

典型例子:`obsidian-md-to-html`、`obsidian-md-to-revealjs`(后者依赖前者的 parser,**必须一起迁,不能拆**)。

### 层 3 · 有 pip 依赖 · 需在目标 host 装

特征:`requirements.txt` 不为空。

典型例子:`scholar-skill`(`pip install -r requirements.txt`)。

**决策原则**:如果不是高频用,直接跳过,等真需要时再迁——避免一开始就装一堆依赖污染环境。

### 层 4 · 工具集合依赖 · 评估后再迁

OpenClaw 默认 4 工具(Read/Write/Edit/Bash)是 Claude Code 工具子集,**没有** `Glob`、`Grep`、`WebFetch`。用了这些工具的 skill 要么改写(Bash 替 Glob/Grep,curl 替 WebFetch)、要么放弃。

### 不迁(明确边界)

| 类型 | 不迁原因 |
|---|---|
| Claude Code 自身的元 skill(`update-config`、`keybindings-help`) | 跨工具语义不存在 |
| 涉及 vault 写盘的(`obsidian:*` 系列) | 写盘只走 Claudian,迁到 OpenClaw / Hermes 违反 SOUL.md |
| 各内置工具 skill(`verify`、`code-review`、`run`) | 走桥接 skill 调 Claude Code 即可,不需要本地副本 |

---

## 桥接 skill(让三个 agent 互相调用)

每个 framework 通常有一个"调另一个 agent 的 skill":

| 框架 | 桥接 skill | 用途 |
|---|---|---|
| OpenClaw | `openclaw-claude-code-skill` | OpenClaw → Claude Code(让 IM 触发的任务走 Claudian 落盘) |
| Hermes | `autonomous-ai-agents/claude-code` | Hermes → Claude Code(让后台任务把 vault 写盘转给 Claudian) |
| Claude Code | (走 MCP / CLI 直接调) | 任意方向 |

**建议**:先单 agent 用熟,再装桥接 skill。先观察 1-2 周,确认主工具能解决 80% 场景再桥接——否则只是徒增复杂度。

---

## 模板:你自己的 skill 选用清单(建议格式)

为每个 framework 维护一份这样的清单(放在自己的 `{framework}-workspace/skills/README.md`):

```markdown
# {Framework} Skills · {你的名字} 的选用清单

## 总结
{比例,例 24 个类别里核心 4 / 按需 5 / 不用 15}

## 核心用
| skill | 用途 | 你的具体用法 |

## 按需用(场景到了再开)
| skill | 用途 | 开启条件 |

## 不用
| 类别 | 数量 | 不用原因 |

## 启用方式
{你自己的 bundle 命令 / SOUL.md 限制}

## 待办
- [ ] 第一次跑起来后 review 默认加载哪些
- [ ] 把"核心 + 按需"做成 bundle
- [ ] 关键:review 写盘类 skill 是否有 vault 写权限,有就禁用
```

---

## 关联

- 上游来源(marx 版):
  - [[20_Members/marx/hermes-workspace/skills/README]] — Hermes 24 类的具体分层
  - [[20_Members/marx/openclaw-workspace/skills/README]] — OpenClaw 9 个迁移层
  - [[20_Members/marx/工具栈 README]] — 三工具决策矩阵
- 标准规范:[[3-资源 Resources/LLMWiki/wiki/concepts/概念_agentskills_io]]
- SOUL 配套规则:各 framework 的 SOUL.md §"skill 边界"节

---

## 变更记录

| 版本 | 日期 | 改动 |
|---|---|---|
| v0.1(团队) | 2026-05-26 | 从 marx 的 OpenClaw + Hermes skills README 抽取方法论部分,去掉 marx 个人选择,保留"决策树 / 红线 / 重叠处理 / 跨工具迁移分层"通用框架 |

---
type: directory-readme
tags:
  - live
  - process-notes
  - hermes
  - zara-adapt
created: 2026-05-26
related:
  - "[[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526]]"
  - "[[20_Members/marx/Drafts/_live/README]]"
---

# `hermes-workspace/_live/` · Hermes 过程笔记暂存区

> [!info] 这是什么
> [[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526|vault 适配 zara 改造提案]] §1.1 「过程笔记即透明」对 Hermes 24/7 后台运行的落地点。
> Hermes 在做什么 → 实时写到这里 → marx 任何时候打开 vault 都能看到"夜班团队"正在做什么。

---

## 与 `20_Members/marx/Drafts/_live/` 的区别

| 维度 | `Drafts/_live/`（claudian + openclaw） | `hermes-workspace/_live/`（本目录） |
|---|---|---|
| **写入主体** | claudian（marx 在场触发）+ openclaw（飞书触发） | Hermes（24/7 自主运行，marx 不在场） |
| **典型任务** | 用户对话触发的长任务（写代码、画图、查资料） | 后台监控任务（follow builders、追新闻、code review） |
| **节奏** | bursty（用户触发后短时间高频写） | 稳态（cron 调度 / 长时挂着） |
| **marx 查阅频次** | 任务进行中 + 完成后 | 想起来才看（"hermes 凌晨干了啥"） |

---

## 文件命名约定（与 Drafts/_live/ 一致）

```
<task-short-name>-<YYYYMMDD-HHMM>.live.md       ← 进行中
<task-short-name>-<YYYYMMDD-HHMM>.session.md    ← 完成归档
```

Hermes 特有的：
- `cron-<job-name>-<YYYYMMDD>.live.md` ← cron 触发的周期任务，按天滚动一份文件，append 模式

---

## 文件内格式（建议）

```markdown
---
type: live-process-note
agent: hermes
task: 一句话描述任务
trigger: cron | event | manual
started_at: 2026-05-26T03:00:00+08:00
completed_at: null
related_anchor: [[<相关笔记>]]
---

# <task>

## 调度信息

- trigger: cron 0 3 * * *（每天凌晨 3 点）
- triggered_at: 2026-05-26T03:00:00+08:00
- expected_duration: ~30 min

## 工具调用进度

- 03:00:01 ▶ Fetch follow-builders feed
- 03:00:05 ✓ Fetched 47 items
- 03:00:06 ▶ Filter relevant items (Anthropic / OpenClaw / 飞书)
- ...

## 当前思考

<agent 实时 update>

## Final summary（完成时填）

<总结 + 给 marx 的 alert / 建议>
```

---

## 硬性约束

| 约束 | 理由 |
|---|---|
| ❌ **不进 git 追踪**（同 Drafts/_live/） | 写盘频次高，git status 噪声爆炸 |
| ✅ 完成的 `.session.md` 由 hermes 自己**择优归档**到 `20_Members/marx/hermes-workspace/logs/` 或 `Drafts/` | hermes 自改进的一部分 |
| ❌ 单个 `.live.md` 不超过 10MB（比 Drafts/_live/ 5MB 宽松，因 cron job 可能跑很长） | 超了说明 hermes 失控，自己 stop + alert marx |
| ✅ marx 可以**读**任何 `.live.md` 看当前进度 | "夜班团队"的可视化窗口 |
| ❌ marx **不直接编辑** `.live.md` | hermes 还在写时编辑会冲突，要改通过 hermes 自己的 channel |

---

## 当前状态（2026-05-26）

| 项 | 状态 |
|---|---|
| Hermes 部署 | ⏳ 待装（按 [[20_Members/marx/工具栈 README]] §"阶段 2"）|
| 本目录 | ✅ 已建（占位，等 hermes 装好启用） |
| `.gitignore` 加 `**/_live/` | ⏳ 同 [[20_Members/marx/Drafts/_live/README]]，等 marx 决定 |
| hermes-workspace 完整骨架 | ⏳ 装 hermes 时一起建（SOUL.md、logs/、scratch/）|

---

## 关联

- 改造提案：[[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526]]
- 兄弟目录：[[20_Members/marx/Drafts/_live/README]]
- 工具栈决策：[[20_Members/marx/工具栈 README]]
- workspace 注册：[[20_Members/marx/.workspaces]]
- Hermes 知识根基：[[Hermes-Agent从入门到精通]]

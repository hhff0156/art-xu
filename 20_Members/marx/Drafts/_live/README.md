---
type: directory-readme
tags:
  - live
  - process-notes
  - drafts
  - zara-adapt
created: 2026-05-26
related:
  - "[[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526]]"
placeholder_links: true
---

# `_live/` · agent 过程笔记暂存区

> [!info] 这是什么
> [[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526|vault 适配 zara 改造提案]] §1.1 「过程笔记即透明」的落地点。
> agent 跑长任务时把"我在干什么"实时写到这里的 `<task>.live.md`，等同 zara `feishu-claude-code-bridge` 的 streaming card —— 只不过 vault 化、可 wikilink、可 review。

---

## 谁会往这里写

| agent | 写什么 | 频次 |
|---|---|---|
| **Claudian**（Obsidian 内 CC） | 长任务（>30s / 多工具调用）的 `<task>.live.md` | 按节流策略（建议每 200ms 合并 flush 一次） |
| **OpenClaw** | 飞书/Telegram 触发的长任务的 `<task>.live.md` | 同上 |
| **Hermes** | 写到 [[20_Members/marx/hermes-workspace/_live/]]，不写本目录 | — |

---

## 文件命名约定

```
<task-short-name>-<YYYYMMDD-HHMM>.live.md       ← 进行中
<task-short-name>-<YYYYMMDD-HHMM>.session.md    ← 完成归档（自动 rename）
```

示例：
- `feishu-bot-诊断-20260526-1200.live.md`
- `idb-第三幕-鱼骨图-20260526-1430.live.md`

---

## 文件内格式（建议）

```markdown
---
type: live-process-note
agent: claudian | openclaw | hermes
task: 一句话描述任务
started_at: 2026-05-26T12:00:00+08:00
completed_at: null   # 完成时 fill
related_anchor: [[<相关笔记>]]   # 可选，session 锚
---

# <task>

## 工具调用进度

- 12:00:01 ▶ Read [[CLAUDE.md]]
- 12:00:02 ✓ Read [[CLAUDE.md]] (4521 tokens)
- 12:00:03 ▶ Grep "zara" in vault
- 12:00:05 ✓ Grep "zara" 6 matches
- ...

## 当前思考

<agent 实时 update>

## Final reply（完成时填）

<final 内容>
```

---

## 硬性约束

| 约束 | 理由 |
|---|---|
| ❌ **不进 git 追踪** | 写盘频次过高，git status 噪声爆炸 |
| ✅ 完成的 `.session.md` 可以归档到 `Drafts/` 主目录或别处，**那时再进 git** | 过程是 transient，结果才是资产 |
| ❌ 单个 `.live.md` 不超过 5MB | 超了说明 agent 失控，停手报 alert |
| ✅ agent 自己写、自己 rename | 用户不要直接编辑 `.live.md`（agent 还在写时编辑会冲突） |

---

## `.gitignore` 问题（待 marx 决定）

按上述硬性约束，`_live/` 应在 `.gitignore` 加一行：

```gitignore
# 在 vault 根 .gitignore 加：
**/_live/
```

但 `.gitignore` 在项目根（不在 marx 自由区），按 [[CLAUDE.md]] §2.2 改任何治理文件需 review。

**目前临时方案**：先建本目录但不放任何 `.live.md`，等 marx 决定 `.gitignore` 怎么改后再启用 agent 写入。

---

## 关联

- 改造提案：[[20_Members/marx/Drafts/vault-适配zara设计-改造提案-20260526]]
- 配套 skill：[[20_Members/marx/openclaw-workspace/skills/feishu-zara-style-ux/SKILL]]
- 飞书 plugin 提案：[[20_Members/marx/Drafts/OpenClaw-飞书plugin-v2体验改进提案-20260526]]
- workspace 注册表：[[20_Members/marx/.workspaces]]
- vault 治理：[[CLAUDE.md]]

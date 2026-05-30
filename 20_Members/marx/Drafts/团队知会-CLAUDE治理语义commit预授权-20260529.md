---
title: 团队知会 · CLAUDE.md 新增「治理改动的语义 commit 预授权」
created: 2026-05-29
tags: [团队知会, 治理, workflow, git, CLAUDE]
related-commit: ee4a809
status: 已 push（直接进 main，绕过 PR — 见操作留痕）
placeholder_links: true
---

# 团队知会 · CLAUDE.md 新增「治理改动的语义 commit 预授权」

> 留档备查。对应 commit `ee4a809`（2026-05-29），已 push 至 origin/main。

## 背景

本 vault 用 Obsidian Git 每 30 min auto-commit（`vault: auto-sync {{date}}`），会把 AI 未提交的成体系改动打包进无语义 backup commit，git log 不可追溯改了啥、为啥改。为此在 CLAUDE.md「治理类改动的执行边界」节末尾新增一条预授权规则，让 AI 改完一个逻辑单元就给干净、可追溯的语义 commit。

## 知会正文（可直接贴飞书 / PR 描述）

```
【团队知会 · CLAUDE.md 新增治理规则】

各位，刚给 CLAUDE.md「治理类改动的执行边界」节加了一条预授权，知会一下：

• 是什么：AI 做治理类 / .claude/skills/ / 多文件成体系改动时，每完成一个
  逻辑单元可【自主 git commit 一个语义 commit】，不用每次单独问授权。

• 为什么：Obsidian Git 每 30min auto-commit 会把 AI 没提交的成体系改动打包成
  无语义的 "vault: auto-sync" backup，git log 没法追溯改了啥、为啥改。新规则让
  AI 改完立即给一个干净、可追溯的 commit。

• 边界（重要，对外闸门没动）：
  - 只 commit、【绝不 push】；治理 push 仍一律人工 GOVERNANCE_PUSH_OK=1 + pre-push gate
  - canon / 超canon / _canon- 仍【禁止 AI 写】
  - 禁 reset / amend / force / 改 git config
  - 精确 add（禁 git add -A），不卷别人的散改动

• 透明：这条规则本身因属工作流修复，已直接 push 到 main（commit ee4a809），
  绕过了「走 PR」分支保护，特此补知会。有异议见该节，回滚 = 删那一节。

—— marx / 2026-05-29
```

## 操作留痕

- **commit**：`ee4a809 docs(CLAUDE): 增治理改动语义 commit 预授权(AI 边做边提交)`
- **push**：`GOVERNANCE_PUSH_OK=1 git push`（本地 pre-push 治理 gate 经授权放行）；GitHub 分支保护「Changes must be made through a pull request」被 admin 权限 **bypass**
- **起草提案原文**：[[AI边做边语义commit-工作流优化提案-20260529]]
- **回滚**：删 CLAUDE.md「治理改动的语义 commit 预授权」节即恢复「治理改动需逐次授权 commit」

## 待办（可选）

- [ ] 在团队渠道（飞书群 / 周会）实际发出上方知会正文
- [ ] 若团队对治理规则有 PR review 惯例，可补一个事后说明 PR 留痕

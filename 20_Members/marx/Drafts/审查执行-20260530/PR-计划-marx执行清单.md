---
type: pr-execution-handoff
created: 2026-05-30
status: ready-for-marx-push
target_branch: governance-cleanup-20260530
total_commits: 25 (pre-existing 3 + 本次 22)
placeholder_links: true
---

# PR 准备 · marx 执行清单

> AI 不可 push（CLAUDE.md 治理预授权 §6）。本文给 marx 一组完整命令。

## 0. 当前 git 状态

```
local main  = origin/main + 25 commits
新 branch    = governance-cleanup-20260530 (= main HEAD)
backup branch= backup/main-pre-pr-split-20260530 (= main HEAD)
```

25 commits = 3 个 pre-existing（marx 的 vault backup + Mnemosyne logo）+ 22 个本次审查执行。

## 1. 单 PR 方案（推荐）

**理由**：22 个本次 commit + 3 个 marx 自己的 commit 都是 governance / treaty 改动，主题统一，一次性 review 最简洁。

### 1.1 命令（marx 执行）

```bash
cd /Users/marx13738460375/Documents/Obsidian\ Vault

# Step 1: push feature branch (pre-push gate 要 GOVERNANCE_PUSH_OK=1)
GOVERNANCE_PUSH_OK=1 git push -u origin governance-cleanup-20260530

# Step 2: 开 PR (marx 用 GitHub CLI 或网页)
gh pr create \
  --base main \
  --head governance-cleanup-20260530 \
  --title "Governance cleanup batch · 2026-05-30 (Codex audit execution)" \
  --body-file 20_Members/marx/Drafts/审查执行-20260530/PR-body.md
```

### 1.2 PR body 见 [[PR-body]] (同目录)

### 1.3 marx 在 GitHub UI 选 merge 策略

- **Squash merge**：把 25 commit 压成 1 个，main 历史最干净
- **Merge commit**：保留 25 个 commit 历史，可追溯每一步
- **Rebase**：line up to main，linear history

**推荐 Squash merge**：本批 commit 已经分得很细，main 上看 1 个 PR 入口 + GitHub PR 内可展开 25 个 commit 即可。

## 2. 4-PR 拆分方案（备选）

如果 marx 希望按主题分批 review，可拆 4 个 PR。每个需要单独 cherry-pick 到新 branch（**marx 或我下次会话执行**，本次不做）。

| PR | Commits | Theme |
|---|---|---|
| PR-A 治理 + 模板地图 | 6c79cd1, b2e35d3 | Foundation: CODEOWNERS / PR 模板 / 工具基线 owner / 模板地图 |
| PR-B 链接治理 v1.3.1 | 07084f0, 1ebe396, 3c77e90, 5a91cd5, 10933d3, 1597b8f, 5bc640a | Script v1.3.1 + LINKS doc + placeholder 注入 508 + stubs + source fix |
| PR-C IDB + 归档 + 成员 | 803fe6b, 8f3ec8b, 9e07830, b1e4d3c, f344f44, 099d575, 7bb9c69 | IDB README 修 + admin banner + 跑鞋归档 + member 模板/脚本 + 12 占位 + ff 接手 + ff 归档 |
| PR-D Skills 治理 | 2297ff3, b5f8588, ce3a7c6, a4ef031, d027d26, c435902 | audit 台账 + 5 LICENSE + H frontmatter + K3 报告 + 11 LICENSE + 8 active |

注：拆分需要 chained cherry-pick；建议 marx 优先走 **方案 1 单 PR**，merge 后历史也清晰。

## 3. 主题分类（PR body 内容）

### 3.1 治理基础 (4 commits)
- `6c79cd1` CODEOWNERS + PR 模板 + 工具基线 owner 迁移
- `b2e35d3` 模板地图 MOC v1.0
- `099d575` ff4551987 onboarding 接手到 marx
- `7bb9c69` ff4551987 profile 归档

### 3.2 链接治理 (7 commits, 99.53% health)
- `07084f0` check-links v1.3 raw docstring + inline placeholder + worktree
- `1ebe396` LINKS 文档 v1.3 (baseline 23/99.5% → 803/91.75% reset)
- `3c77e90` inject-placeholder-links helper script
- `5a91cd5` placeholder 区 508 文件 frontmatter 注入
- `10933d3` check-links v1.3.1 stop skipping attachments/
- `1597b8f` 4 高频 dangling-target stubs (审稿系统-Hermes 等)
- `5bc640a` 14 处源头 placeholder fix (lesson 标题 等)

### 3.3 IDB 路径 + 跑鞋归档 (3 commits)
- `803fe6b` 修 _admin/README-IDB.md 旧 `剧本/` → 实际 `1-项目 Projects/IDB/`
- `8f3ec8b` 4 个 _admin 文档加路径别名 banner
- `9e07830` 跑鞋 _v*_backup 4 目录归档 + 索引重写

### 3.4 成员管理 (3 commits)
- `b1e4d3c` member-profile 模板 + init-member-profile 跨平台脚本
- `f344f44` 12 个空 profile 占位
- (ff4551987 退场归到 §3.1 治理基础)

### 3.5 Skills 治理 (6 commits, audit + LICENSE)
- `2297ff3` 41 skill 审计台账 + risk classification
- `b5f8588` 5 marx 批 MIT LICENSE
- `ce3a7c6` 6 H 级 skill SKILL.md 加风险 frontmatter
- `a4ef031` K3 an 批 12 skill 审计报告（落 Drafts）
- `d027d26` 11 an 批 MIT LICENSE
- `c435902` README 审计表更新（8 skill → active）

## 4. 验证清单（marx push 前可跑）

```bash
# 验证 link-check baseline
python3 scripts/check-links.py --json | python3 -c "import sys,json; s=json.load(sys.stdin)['summary']; print(f\"dangling={s['dangling_count']} health={s['health_pct']}%\")"
# 预期: dangling≈46  health≈99.5%

# 检查 CODEOWNERS 无 xingyuwu717
grep -c xingyuwu717 .github/CODEOWNERS || echo "✅ no xingyuwu717"

# 检查 12 占位 profile 全部 pending-confirmation
ls 20_Members/{1826570420-gif,1876039390djdhen-ctrl,DALU0914,damiao181210-cmyk,lcq24802023-art,lu-june,q283hc,wht666-for,xinxin052088-cpu,yangshuhan61,yujiexu081-lab,zhy1216}/README.md | wc -l
# 预期: 12

# 检查跑鞋归档
ls "4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/" | wc -l
# 预期: 4 (4 个 _v*_backup 目录)

# 检查 41 skill 有 LICENSE
ls .claude/skills/*/LICENSE | wc -l
# 预期: 39 (frontend-design 用 LICENSE.txt 不算;39 + 1 + 1=41)
```

## 5. 回滚方案（如 PR 出问题）

```bash
# 回滚到本次审查之前
git reset --hard backup/main-pre-pr-split-20260530   # ❌ AI 禁止
# marx 执行:
git checkout main
git reset --hard origin/main                          # 丢弃所有本地 ahead
# OR
git revert <commit-SHA-range>                         # 单 commit 反向
```

backup branch `backup/main-pre-pr-split-20260530` 是 c435902，等同当前 HEAD，安全网。

## 6. PR merge 后清理

```bash
git checkout main
git pull
git branch -d governance-cleanup-20260530    # 远程已合,本地清理
git branch -d backup/main-pre-pr-split-20260530   # 保留若干天再清
```

---

> **AI 已完成准备：22 commit 在 main，feature branch 已建，backup 已建。等 marx 执行 push + 开 PR。**

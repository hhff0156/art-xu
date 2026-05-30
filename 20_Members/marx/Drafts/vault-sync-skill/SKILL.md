---
name: vault-sync
description: 安全地把本地 vault 同步到团队最新版本（git pull）。自动处理本地未提交改动（stash → pull → pop）、检测 per-user 配置是否被覆盖、给出文件变更摘要、提示是否需要刷新 Obsidian。触发关键词："vault-sync / 同步 vault / 拉最新 vault / git pull vault / 更新 vault / 团队最新版本 / sync vault". 不适用：解决合并冲突（卡住时停下来让用户人工处理）；不做 push / 不开 PR；不动 .gitignore 之外的团队共享治理文件。
allowed-tools: Bash, Read
placeholder_links: true
---

# Vault Sync Skill

一键安全地把本地 Obsidian vault 同步到团队最新版本。

## 不适用场景

- ❌ 自动解决合并冲突（撞冲突就停下来报告，让用户人工 review）
- ❌ 执行 push / 开 PR / 推送本地 commit
- ❌ 改动 vault 内容本身（只跑 git 命令）
- ❌ 跨仓库同步（只针对当前 vault 的 git repo）

## 触发场景

- ✅ 用户说"同步 / 拉最新 / git pull / 更新 vault / vault-sync"
- ✅ 用户问"团队有没有更新"（先 fetch 看 behind 状态再决定要不要 pull）
- ✅ 团队公告说"新版本已 push，大家 pull 一下"

## 标准执行流程

按以下步骤**严格顺序**执行，**任何一步报错都立即停下来报告**，不要自作主张 force / reset / checkout：

### 步骤 1：fetch + 看落后情况（只读，安全）

```bash
git -C "$(git rev-parse --show-toplevel)" fetch origin
git -C "$(git rev-parse --show-toplevel)" status -sb
```

判断逻辑：
- `behind 0` → 已经是最新，**直接告诉用户"已是最新版本"并退出**，不要多余操作
- `behind N` → 继续步骤 2
- 不在 git repo → 报告"当前不是 git 仓库，无法 sync"并退出

### 步骤 2：检查本地工作区状态

```bash
git -C "$(git rev-parse --show-toplevel)" status --porcelain
```

判断逻辑：
- **输出为空**（工作区干净）→ 跳到步骤 4
- **有未追踪 / 已修改文件**：列出来给用户看，并告知"我会用 `git stash --include-untracked` 暂存这些，pull 完再恢复"，**等用户确认**后再进步骤 3

### 步骤 3（条件执行）：stash 本地改动

```bash
git -C "$(git rev-parse --show-toplevel)" stash push --include-untracked \
  -m "vault-sync-auto-stash-$(date +%Y%m%d-%H%M%S)"
```

stash 成功后记录 stash ref（通常是 `stash@{0}`），步骤 5 要用。

### 步骤 4：pull --rebase

```bash
git -C "$(git rev-parse --show-toplevel)" pull --rebase origin main
```

报错处理：
- **冲突**：立即停下来，运行 `git status` 列出冲突文件给用户，**绝对不要自动 rebase --abort 或 reset**，让用户人工解决
- **rebase 失败**：同上，停下来报告
- **成功**：继续步骤 5

### 步骤 5（条件执行）：恢复 stash

如果步骤 3 stash 过：

```bash
git -C "$(git rev-parse --show-toplevel)" stash pop
```

如果 pop 撞冲突 → 停下来报告，让用户人工处理（stash 还在，不会丢）。

### 步骤 6：变更摘要

```bash
# 列出本次 pull 拉进来的文件
git -C "$(git rev-parse --show-toplevel)" diff --name-status ORIG_HEAD..HEAD
# 看新进来的 commit
git -C "$(git rev-parse --show-toplevel)" log ORIG_HEAD..HEAD --oneline
```

报告给用户：
- 拉了多少个 commit
- 哪些文件变了（按类型分组：A 新增 / M 修改 / D 删除）
- **特别提示**：如果 `CLAUDE.md` / `.claude/skills/**` / `00_Team/**` 有变更，单独高亮（这些是治理类，影响全员）

### 步骤 7：per-user 配置完整性检查（提示性，不动手）

```bash
# 这两个文件在 .gitignore 里，pull 不会覆盖，但提醒用户确认还在
ls -la .claude/mcp.json .claudian/claudian-settings.json 2>/dev/null
```

- 文件还在 → 报告"per-user 配置完整 ✅"
- 文件丢了 → 报告"⚠️ 检测到 per-user 配置缺失，可能需要重新配置 vault-media MCP / Claudian 凭据"

### 步骤 8：Obsidian 刷新提示

最后告诉用户：

> 同步完成。如果当前 Obsidian 已经打开，按 **Cmd+R** 刷新一次，避免看到缓存的旧内容。

## 报告模板

跑完后用这个格式输出（中文、结构化，符合 CLAUDE.md §4）：

```
✅ Vault 已同步到最新

📊 拉取摘要
- 新进 commit：N 条
- 文件变更：X 个新增 / Y 个修改 / Z 个删除

📁 变更分布
（按 PARA 一级目录分组列出）

⚠️ 治理类变更（如有）
- [[CLAUDE.md]] 已更新
- .claude/skills/xxx 已更新

🔧 per-user 配置：完整 ✅

💡 下一步：按 Cmd+R 刷新 Obsidian
```

## 硬性约束

1. **绝不执行**：`git reset --hard` / `git checkout .` / `git clean -fd` / `git push --force`，即使用户口头同意（让用户自己手动跑）
2. **绝不跳过冲突**：撞冲突立即停手，不自动 `--abort` 或 `--skip`
3. **绝不动 .gitignore 列出的文件**：`.claude/mcp.json`、`.claudian/claudian-settings.json` 等本机凭据，pull 本来就不动它们，skill 也不去动
4. **每步报错都停**：报错后给用户看完整错误信息，让用户决定下一步，不要自作主张续跑
5. **只针对当前 vault**：用 `git rev-parse --show-toplevel` 锁定 vault 根，不跨仓库跑

## 边界情况

| 情况 | 处理 |
|---|---|
| 已是最新（behind 0） | 报告后直接退出，不做任何操作 |
| 本地有 commit 未 push | 用 `--rebase`，本地 commit 会排到远端 commit 后面 |
| stash pop 撞冲突 | 停手，告诉用户 stash 还在 `stash@{0}`，让用户人工 `git stash show -p` 看 |
| 网络问题 fetch 失败 | 报告网络错误，建议检查 VPN / 代理后重试 |
| 不在 main 分支 | 告诉用户当前分支名，让用户确认要不要 `pull origin <当前分支>` |

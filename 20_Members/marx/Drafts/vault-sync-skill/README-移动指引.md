---
placeholder_links: true
---

# vault-sync skill 草稿 — 移动指引

按 [[CLAUDE.md]] §"治理类改动的执行边界"，新增团队共享 skill 属治理类改动，由 AI 起草、由你执行 Move + commit。

## 草稿位置

```
20_Members/marx/Drafts/vault-sync-skill/
  └── SKILL.md
  └── README-移动指引.md  ← 本文件
```

## 目标位置

```
.claude/skills/vault-sync/
  └── SKILL.md
```

## 移动步骤（你来执行）

### 1. review 草稿

打开 [[20_Members/marx/Drafts/vault-sync-skill/SKILL.md]]，重点确认：

- [ ] 触发关键词覆盖到位（"同步 vault / 拉最新 / vault-sync"）
- [ ] 8 步流程逻辑没问题
- [ ] 硬性约束合理（不 reset hard / 不 force push / 撞冲突就停）
- [ ] 报告模板符合你想要的输出风格

### 2. 用 Obsidian 的 Move 移动文件

在 Obsidian 里：

1. 右键 `20_Members/marx/Drafts/vault-sync-skill/SKILL.md` → **Move file to another folder**
2. 目标输入：`.claude/skills/vault-sync/`（如果不存在，Obsidian 会问要不要创建，选是）
3. 移完后，本目录下的 `README-移动指引.md` 可以直接删掉（或归档）

> **为什么用 Obsidian Move 而不是 mv**：保留反向链接、符合 CLAUDE.md §1.1 "移动文件一律使用 Obsidian 的 fileManager API" 的规定。

### 3. 更新团队 skill 索引

打开 `.claude/skills/README.md`，按现有格式追加一行 `vault-sync` 的简介。

### 4. git commit + push（让队友能 pull 到）

```bash
git add .claude/skills/vault-sync/SKILL.md .claude/skills/README.md
git commit -m "feat(skills): add vault-sync skill for safe team git pull workflow"
git push
```

### 5. 验证

push 完后，自己跑一遍：在 Claudian 里说 **"同步 vault"** 或 **"/vault-sync"**，看 skill 是否被命中、流程是否符合预期。

## 队友怎么用

push 之后，队友本机第一次手动 pull：

```bash
git -C ~/Documents/Obsidian\ Vault pull --rebase
```

之后他们就能在自己的 Claudian 里直接说"同步 vault"触发 skill 了——**以后每次都不用手敲 git 命令**。

---
tags:
  - source
  - provenance
  - autonovel
created: 2026-05-28
source_repo: NousResearch/autonovel
source_url: https://github.com/NousResearch/autonovel
source_branch: master
source_commit: d165f267a0ffd34f3b0a70a8a72ac38cb8e4a542
downloaded: 2026-05-28
---

# 来源记录 · autonovel

本目录的 [[CRAFT.md]]、[[ANTI-SLOP.md]]、[[program.md]] 三份参考文档的上游出处与下载快照，便于日后核对更新。

## 仓库

- **Repo**：[NousResearch/autonovel](https://github.com/NousResearch/autonovel)
- **描述**：*An autonomous novel writing pipeline, **by Hermes Agent*** ← 署名判定依据
- **分支**：`master`
- **下载时上游最新 commit**：`d165f267a0ffd34f3b0a70a8a72ac38cb8e4a542`（短 `d165f26`，2026-03-20）
  - commit msg：`Merge pull request #2 from erhnysr/master — fix(run_pipeline): remove redundant f.close() and inline json import`
- **Stars**：1022（下载时）
- **License**：无（仓库未声明 LICENSE，引用/再分发前留意）
- **下载时间**：2026-05-28 22:41 CST

## 文件快照（git blob SHA）

| 文件 | 大小 | 行数 | blob SHA |
|---|---|---|---|
| [[CRAFT.md]] | 16492 B | 386 | `3c5d1309ab5280b251ad3f9617d2f8afb093c97f` |
| [[ANTI-SLOP.md]] | 17020 B | 345 | `5c20ec64d17f640dc6707779690d79ad5e16f94a` |
| [[program.md]] | 8535 B | 214 | `6927b53a7c718444591d3bc2a9735b64914539ba` |

> blob SHA 是 git 对文件内容的哈希。重新拉取时若上游某文件 blob SHA 与上表一致，即内容未变。

## 署名去重说明

GitHub 上有 30+ 个同名 / 仿写 "autonovel"。本次按硬条件「署名正是 **by Hermes Agent**」筛选：

- ✅ **NousResearch/autonovel** — 描述结尾正是 "by Hermes Agent"，原始仓库，三文件齐全在根目录。
- ✗ `perejaslav/hermes-autonovel` — 三文件与本仓库**逐字节相同**（fork），但描述是 "Powered by MiniMax"，不含 "by Hermes Agent"。
- ✗ `freemangemmy/autonovel-workflow` — 写的是 "**for** Hermes Agent"（for≠by），且只有 `anti-slop.md`。
- ✗ `gemmt/...`、`tchr-dev/...` 等 — 文件不全或署名不符。

## 核对上游更新

```bash
# 看上游 master 最新 commit（与本记录的 source_commit 比对）
gh api "repos/NousResearch/autonovel/commits?per_page=1" \
  --jq '.[0] | {sha: .sha, date: .commit.author.date, msg: .commit.message}'

# 逐文件比对 blob SHA（与上表比对；一致=未变）
for f in CRAFT.md ANTI-SLOP.md program.md; do
  printf "%-14s " "$f"
  gh api "repos/NousResearch/autonovel/contents/$f?ref=master" --jq '.sha'
done
```

---
type: governance-diff
batch: Batch-2
target_file: 3-资源 Resources/平台层-流程规范/平台-档-2026-LINKS 链接完整性治理.md
created: 2026-05-30
status: draft-for-marx-review
placeholder_links: true
---

# B2 · LINKS 链接治理文档基线重置草稿

> 起草草稿，**未执行**。marx review 后由 Claude Code 应用整篇 v1.3 替换。

## 0. 为什么要重置

v1.2 文档（2026-05-24）写的基线是 **23 dangling / 99.5%**。Phase 0 实测（2026-05-30）：

| 指标 | v1.2 文档 | 实测 2026-05-30 | 变化 |
|---|---|---|---|
| notes_indexed | 449 | 1129 | +680 |
| md_files_checked | 493 | 1283 | +790 |
| total_wikilinks | 4576 | 9707 | +5131 |
| dangling | 23 | **803** | **+780** |
| 健康度 | 99.5% | **91.73%** | -7.77pp |

6 天 vault 体量翻倍（主要来自 Mnemosyne IP 完整建仓 + AI Digest 大量入库），旧基线门槛完全失真。

## 1. dangling 分层（Phase 0 实测）

按一级目录聚合 803 条 dangling：

| 区域 | 条数 | 占比 | 性质 |
|---|---:|---:|---|
| `3-资源 Resources/` | 537 | 66.9% | 主要是 AI Digest / ai-course 知识图谱"待生长红链" |
| `20_Members/` | 205 | 25.5% | 主要 marx Drafts（草稿区） |
| `2-领域 Areas/` | 23 | 2.9% | IP / vault 治理活动区，**需 strict** |
| `Inbox/` | 17 | 2.1% | 待整理 |
| `00_Team/` | 11 | 1.4% | 团队活动区，**需 strict** |
| `1-项目 Projects/` | 5 | 0.6% | IP 项目活动区，**需 strict** |
| `AGENTS.md` | 3 | 0.4% | 治理，**需 strict** |
| `CLAUDE.md` | 2 | 0.2% | 治理，**需 strict** |

### `3-资源 Resources/` 内分布（537 条）

| 子区 | 条数 | 治理建议 |
|---|---:|---|
| AI Digest Items | 321 | report-only + 加 `placeholder_links: true` |
| AI Digest | 121 | report-only + 加 `placeholder_links: true` |
| AI Digest wiki | 44 | report-only + 加 `placeholder_links: true` + 高频实体补 stub |
| ai-course | 35 | report-only + 加 `placeholder_links: true` |
| 开发概念辨析 | 6 | strict |
| 平台层-人才库 | 3 | strict |
| 方法论 Methodology | 2 | strict |
| 平台层-skill进化-Hermes | 2 | strict |
| 平台层-审稿系统-Hermes | 1 | strict |
| 平台层-流程规范 | 1 | strict |
| LLMWiki | 1 | placeholder_links 区 |

### `20_Members/` 内分布（205 条）

| 子区 | 条数 | 治理建议 |
|---|---:|---|
| marx | 200 | Drafts 区 placeholder_links 豁免；非 Drafts 区 strict |
| xingdonghao | 3 | 默认 |
| ff4551987 | 2 | 决议 4 删除后自然清零 |

## 2. 三层治理（marx 决议 5 落地）

### 2.1 strict 区（必修，CI 拦门）

任何 PR 涉及以下区域**新增 dangling 即 CI 阻断**：

- `1-项目 Projects/`
- `2-领域 Areas/`
- `00_Team/`
- `CLAUDE.md`、`AGENTS.md`、`首页.md`
- `3-资源 Resources/平台层-*/`
- `3-资源 Resources/方法论*/`
- `3-资源 Resources/开发概念辨析/`
- `20_Members/{user}/`（不含 `20_Members/{user}/Drafts/`）

### 2.2 report-only 区（不拦门，但 CI 上报）

- `3-资源 Resources/AI Digest*/`
- `3-资源 Resources/ai-course/`
- `3-资源 Resources/LLMWiki/`
- `Inbox/`

### 2.3 placeholder 区（frontmatter 豁免，不计入 dangling）

策略：在区域内所有文件 frontmatter 加 `placeholder_links: true`，由脚本 v1.2 已有的 file-level 豁免机制处理。

候选区：
- `3-资源 Resources/AI Digest Items/**`（321 条）
- `3-资源 Resources/AI Digest/**`（121 条）
- `3-资源 Resources/AI Digest wiki/**`（44 条）
- `3-资源 Resources/ai-course/**`（35 条）
- `20_Members/marx/Drafts/**`（约 200 条）

加 `placeholder_links: true` 不等于"放弃"，而是**承认这是知识图谱生长中的红链**，主要价值不在被解析。

## 3. 高频实体 stub 补建（与决议 5 第三条）

按 dangling target 频次倒序，前 N 个高频实体补一行 stub note（最小 frontmatter + 一行说明）。Phase 1 暂不展开，待 Batch 2 落地后跑：

```bash
python3 scripts/check-links.py --json | \
  python3 -c "import sys,json; from collections import Counter;
d=json.load(sys.stdin)
c=Counter(x['target'] for x in d['dangling'])
for t,n in c.most_common(50): print(n,t)"
```

阈值建议：被引用 ≥ 5 次的红链补 stub。

## 4. CI workflow 改进（B5 联动）

当前 `.github/workflows/link-check.yml` 用 `git stash` + `git checkout origin/main -- .` 比较 main 基线，行为脆弱。B5 patch 把它改成：

```yaml
- name: compute main baseline
  run: |
    git fetch origin main
    git worktree add /tmp/main-baseline origin/main
    cd /tmp/main-baseline && python3 scripts/check-links.py --json > /tmp/main.json
    git worktree remove /tmp/main-baseline
```

worktree 不动当前工作区，比 stash 安全。

## 5. v1.3 新基线（草稿）

```yaml
version: v1.3
status: v1.3 · 2026-05-30 · 基线重置 / 分层治理 / 803 dangling / 91.73% 健康度
最后更新: 2026-05-30
maintainer: ["@marx"]
```

修订记录追加：

```markdown
| v1.3 | 2026-05-30 | 基线重置:vault 6 天体量翻倍(Mnemosyne 建仓 + AI Digest 入库),dangling 23→803,health 99.5%→91.73%;引入 strict / report-only / placeholder 三层治理;Batch 2 实施 | @marx |
```

## 6. 目标（分阶段更新）

| 阶段 | 目标 | 时间 |
|---|---|---|
| v1.3 当前 | 803 / 91.73%；新基线 + 三层落地 | 2026-05-30 |
| v1.3.1 | placeholder 区 frontmatter 注入完成（marx 决议 5 批量授权后） | +1 周 |
| v1.3.2 | strict 区清零（44 条）+ 高频 stub 补建 | +2 周 |
| v1.4 | strict 区 100% + 全 vault 健康度 ≥ 99%（与决议 5 目标对齐） | +1 月 |
| v2.0 | CI strict 模式落地，PR 拦门 | TBD |

## 7. 待 marx 拍板

1. **三层分区清单**：上 §2 是否照单全收？特别是 `20_Members/{他人}/` 是不是按 strict（影响他人区写盘策略）。
2. **placeholder 区批量注入策略**：是 (a) 一次性脚本批量注入 + commit / (b) 分批 ≤ 5 文件/次走 CLAUDE.md 硬性指令。
3. **CI 是否同步切到 strict 拦门**：本 PR 只更新文档，还是同 PR 把 workflow 也改为 strict 区 strict、report-only 区不拦？
4. **stub note 补建阈值**：≥ 5 次（保守）/ ≥ 3 次（积极）/ ≥ 10 次（最低介入）。

## 8. 影响范围 + 回滚

| 维度 | 评估 |
|---|---|
| 是否影响 Obsidian 反链 | 否（文档修订） |
| 是否影响 CI 行为 | 取决于 §7 Q3 选项；本 batch 默认只改文档不改 workflow |
| 回滚 | `git revert <commit>` |

## 9. 执行触发语

> "执行 B2"

独立 commit：

```
docs(links): reset baseline to 803/91.73% and introduce 3-tier governance
```

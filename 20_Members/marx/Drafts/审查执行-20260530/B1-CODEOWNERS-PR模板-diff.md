---
type: governance-diff
batch: Batch-1
target_files:
  - .github/CODEOWNERS
  - .github/PULL_REQUEST_TEMPLATE.md
created: 2026-05-30
status: draft-for-marx-review
placeholder_links: true
---

# B1 · CODEOWNERS + PR 模板治理 diff

> 起草草稿，**未执行**。marx review 后由 Claude Code 应用。

## 0. 背景

Phase 0 审计发现 5 个问题：

| # | 问题 | 文件:行 | 严重度 |
|---|---|---|---|
| 1 | `@xingyuwu717` 已出 org 仍在 CODEOWNERS reviewer 列 | `.github/CODEOWNERS:24-26` | P0 |
| 2 | IDB canon 实际路径 `canon/`（不是 `_canon/`），CODEOWNERS 写死 `_canon/` 不覆盖实际 canon | `.github/CODEOWNERS:29` | P0 |
| 3 | **Mnemosyne 整个 IP 没有任何单独 CODEOWNERS 规则**，只靠 `* @nbswgn100k-boop` 兜底，且无 canon/超canon/_canon-* 专项保护 | `.github/CODEOWNERS` 缺 | P0（方案中漏审） |
| 4 | PR 模板路由表残留 `@xingyuwu717` + `_canon` | `.github/PULL_REQUEST_TEMPLATE.md:51-52` | P1 |
| 5 | PR 自检 §自检 第一条笼统禁动 `.claude/`，与 `.claude/skills/` 团队共享治理流程矛盾 | `.github/PULL_REQUEST_TEMPLATE.md:36` | P1 |

## 1. CODEOWNERS diff（建议版）

```diff
--- a/.github/CODEOWNERS
+++ b/.github/CODEOWNERS
@@ -1,7 +1,7 @@
 # ======================================
 # Code Owners · company-brain vault
 # 创建:2026-05-23
-# 最后更新:2026-05-24(治理 pack v2 + Mnemosyne-银河遗纪 路径修正)
+# 最后更新:2026-05-30(移除已出 org 成员 xingyuwu717 + 补 Mnemosyne 红区保护 + 修 IDB canon 实际路径)
 # ======================================

@@ -21,18 +21,33 @@
 /3-资源\ Resources/方法论/             @nbswgn100k-boop

-# --- IDB 项目 / 银河遗纪项目 / IDB-IP 知识库:团队 member 可审 ---
-/1-项目\ Projects/IDB/         @dingan323424-dev @xingyuwu717
-/1-项目\ Projects/Mnemosyne-银河遗纪/    @dingan323424-dev @xingyuwu717
-/2-领域\ Areas/IDB-IP/         @dingan323424-dev @xingyuwu717
+# --- IDB 项目 / 银河遗纪项目 / IDB-IP 知识库:团队 member 可审 ---
+# 2026-05-30 移除 @xingyuwu717(已出 org);@dingan323424-dev 即成员 an
+/1-项目\ Projects/IDB/                  @dingan323424-dev
+/1-项目\ Projects/Mnemosyne-银河遗纪/    @dingan323424-dev
+/2-领域\ Areas/IDB-IP/                  @dingan323424-dev
+/2-领域\ Areas/Mnemosyne银河遗纪-IP/    @dingan323424-dev

-# --- IP 核心 _canon / _admin:仍由 marx 把关(覆盖上一段的 IDB-IP/) ---
-/2-领域\ Areas/IDB-IP/_canon/ @nbswgn100k-boop
-/2-领域\ Areas/IDB-IP/_admin/ @nbswgn100k-boop
+# --- IP 核心 canon / 超canon / _canon-* / _admin:仍由 marx 把关(覆盖上一段) ---
+# IDB:实际 canon 路径为 canon/(不是 _canon/);保留 _canon/ 兼容历史
+/2-领域\ Areas/IDB-IP/canon/                          @nbswgn100k-boop
+/2-领域\ Areas/IDB-IP/_canon/                         @nbswgn100k-boop
+/2-领域\ Areas/IDB-IP/_admin/                         @nbswgn100k-boop
+# Mnemosyne:canon 模式 B(超canon/ + 各纪元 _canon-{X}特定/)
+/2-领域\ Areas/Mnemosyne银河遗纪-IP/超canon/           @nbswgn100k-boop
+/2-领域\ Areas/Mnemosyne银河遗纪-IP/_admin/            @nbswgn100k-boop
+# Mnemosyne 各纪元 _canon-* 子单元(任何路径段以 _canon- 开头都属红区)
+/2-领域\ Areas/Mnemosyne银河遗纪-IP/**/_canon-*/       @nbswgn100k-boop
+# 任意 IP 的 task/lessons 与方法论银行(按 vault CLAUDE.md §0 红区清单)
+/1-项目\ Projects/IDB/task/lessons/                   @nbswgn100k-boop
+/2-领域\ Areas/IDB-IP/方法论银行/                     @nbswgn100k-boop
+/2-领域\ Areas/Mnemosyne银河遗纪-IP/方法论银行/       @nbswgn100k-boop

 # --- 治理与协议:必须 marx 审 ---
 /CLAUDE.md   @nbswgn100k-boop
+/AGENTS.md   @nbswgn100k-boop
+/首页.md     @nbswgn100k-boop
-/首页.md     @nbswgn100k-boop
 /.gitignore  @nbswgn100k-boop
+/.gitattributes @nbswgn100k-boop
 /.github/    @nbswgn100k-boop
+
+# --- 团队共享 Claude skill 资产:必须 marx 审 ---
+/.claude/skills/ @nbswgn100k-boop

 # --- 模板:必须 marx 审(改了影响全员) ---
 /_templates/ @nbswgn100k-boop
```

### 1.1 决策点（需 marx 拍板）

| Q | 选项 | 推荐 |
|---|---|---|
| **Q1**：Mnemosyne IP 的项目层 / 领域层是否也让 `@dingan323424-dev`（an）当 reviewer？ | (a) 是，与 IDB 对齐 / (b) 否，Mnemosyne 只 marx | **(a)**，方案上"Mnemosyne 不该比 IDB 弱保护" |
| **Q2**：是否一并加 `AGENTS.md` 到红区？ | (a) 加 / (b) 不加（沿用现状） | **(a)**，AGENTS.md 是治理类 |
| **Q3**：是否保留 `_canon/`（兼容）+ 新增 `canon/`（实际） | (a) 都保留 / (b) 只留实际 | **(a)**，红区宁可多保护 |
| **Q4**：是否加 `/.claude/skills/ @nbswgn100k-boop` 强保护？ | (a) 加 / (b) 不加（沿用 PR 自检靠人审） | **(a)**，与决议 6 "marx 审核后才能进团队共享" 对齐 |

### 1.2 校验 checklist

- [ ] `git diff --check` 通过（无空格/tab 问题）
- [ ] `gh api repos/swgn100k/company-brain/branches/main/protection` 确认 `require_code_owner_reviews=true` 仍开
- [ ] 改完后开一个 dummy PR 测路由是否 @ 到对的人

## 2. PR 模板 diff

```diff
--- a/.github/PULL_REQUEST_TEMPLATE.md
+++ b/.github/PULL_REQUEST_TEMPLATE.md
@@ -33,7 +33,7 @@ ## 自检

-- [ ] 不在 marx 明确禁动的目录(`.obsidian/`、`.claude/`、`.claudian/`、附件、`.canvas`、`.base`)
+- [ ] 不在 marx 明确禁动的目录(`.obsidian/`、`.claudian/`、附件、`.canvas`、`.base`)
+      ⚠ `.claude/skills/` 例外:团队共享 skill 资产,改动按治理流程走 review(见 [[.claude/skills/README]] §改这个目录的规则)
+      ⚠ `.claude/` 其他子目录(mcp.json/settings.local.json 等)仍属本机配置,不进 git
 - [ ] frontmatter 完整(team lesson 必填:status / 阶段 / submitter / submit_date / severity)
 - [ ] 与 [[CLAUDE]] §1 工作规范一致(双链优先、命名规范)
 - [ ] 没有破坏现有 wikilink 关系
 - [ ] 大文件已走 Git LFS 或独立云存储(>50MB)
@@ -48,7 +48,12 @@ ## 给 reviewer 的话
 <!-- 给 reviewer 看的快速路由参考(GitHub 自动 @,但你心里可以有数)
 | 改的路径 | 自动 @ 谁 |
 |---|---|
-| 1-项目 Projects/IDB/、银河遗纪/、2-领域 Areas/IDB-IP/(非 _canon、_admin) | @dingan323424-dev @xingyuwu717 |
-| 2-领域 Areas/IDB-IP/_canon/、_admin/ | @nbswgn100k-boop |
-| CLAUDE.md、首页.md、.gitignore、.github/、_templates/ | @nbswgn100k-boop |
+| 1-项目 Projects/{IDB,Mnemosyne-银河遗纪}/、2-领域 Areas/{IDB-IP,Mnemosyne银河遗纪-IP}/(非 canon/超canon/_canon-*/_admin/方法论银行/task/lessons) | @dingan323424-dev |
+| 任意 IP 下 canon/、超canon/、_canon-*/、_admin/、方法论银行/、task/lessons/ | @nbswgn100k-boop |
+| CLAUDE.md、AGENTS.md、首页.md、.gitignore、.gitattributes、.github/、_templates/、.claude/skills/ | @nbswgn100k-boop |
 | 团队 lessons/、平台层-* | @nbswgn100k-boop |
 | 其他 | @nbswgn100k-boop |
 -->
```

## 3. 影响范围 + 回滚

| 维度 | 评估 |
|---|---|
| 是否影响 Obsidian 反链 | 否（纯 git/Github 配置） |
| 是否影响 CI workflow | 否（CODEOWNERS 只影响 review 路由） |
| 是否影响现有 open PR | 是（已 open PR 的 reviewer 列会随之变） |
| 回滚方式 | `git revert <commit>` 单 commit 回退 |
| 测试方式 | 改完后开一个仅触碰 `2-领域 Areas/IDB-IP/canon/test.md` 的 dummy PR，看 GitHub 是否自动 @ `@nbswgn100k-boop` |

## 4. 执行触发语（marx 拍板后）

> "执行 B1"（或 "执行 Batch 1"）

执行方：Claude Code
独立 commit message：

```
fix(governance): update codeowners and PR template

- remove @xingyuwu717 (out of org)
- protect IDB canon/ (actual path) alongside _canon/ (compat)
- add Mnemosyne IP red-zone protection (超canon/ + _canon-*/)
- protect task/lessons/ and 方法论银行/ in both IPs
- add .claude/skills/ to marx-owned governance
- add AGENTS.md, .gitattributes
- align PR template routing table with new CODEOWNERS
- clarify .claude/skills/ exception in PR self-check
```

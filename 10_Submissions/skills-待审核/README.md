# skills 待审核区（提交 → 审核 → 上线）

> 团队成员把想共享的 Claude Code skill **先放这里待审核**，由 marx（`@nbswgn100k-boop`）review 通过后，才手动 Move 进 `.claude/skills/` 正式上线。

---

## ⚠️ 为什么不直接放进 `.claude/skills/`

`.claude/skills/` 里的 skill 会被 Claude Code **自动加载、被全队成员的 AI 触发**。未经审核的 skill 直接进去 = 错误或恶意代码立刻对全队生效。

所以**待审核的 skill 必须暂存在这里**（`10_Submissions/` 提交区，Claude Code 不会自动加载），审核通过后才由 maintainer 移入。

---

## 怎么提交（GitHub PR 流程）

1. **复制模板**：把 `_提交模板/` 整个目录复制一份，重命名为你的 skill 名，例如 `10_Submissions/skills-待审核/my-cool-skill/`。
2. **放 skill 文件**：把你的 skill 文件（`SKILL.md`、脚本、`LICENSE` 等）放进这个目录。
3. **填提交说明**：打开目录里的 `提交说明.md`，把 frontmatter 和正文按真实情况填完（**skill 名 / 提交人 / 功能 / 触发词** 是必填）。
4. **开 PR**：提交到一个分支并开 Pull Request。
   - CODEOWNERS 的默认规则 `* @nbswgn100k-boop` 会**自动请求 marx review**（无需手动 @）。
   - GitHub Action 会在 PR 一开时**自动给 marx 发飞书提醒**（含 skill 名 / 提交人 / 功能）。
5. **等审核**：marx 在 [[_待审核看板]] 看到你的提交，review 后给出结论（见下）。

> 不走 GitHub 的话：先在你自己的 `20_Members/{你}/Drafts/` 起草，再请 marx 帮你 Move 进本区。

---

## 提交说明必填字段（frontmatter）

| 字段 | 含义 | 示例 |
|---|---|---|
| `skill` | skill 名（= 目录名） | `my-cool-skill` |
| `submitter` | 提交人（名字 / GitHub） | `linchen` |
| `submit_date` | 提交日期 | `2026-05-29` |
| `function` | 一句话功能 | `把笔记一键转成播客脚本` |
| `triggers` | 触发词（逗号分隔） | `转播客, podcast script, 播客脚本` |
| `license` | 许可证 | `MIT` |
| `has_scripts` | 是否含可执行脚本 | `是` / `否` |
| `platform` | 运行平台 | `跨平台` / `macOS only` |
| `status` | 审核状态（你提交时填 `待审核`） | `待审核` |

> `status` 流转：`待审核` → `审核中` → `已通过` / `需修改` / `已驳回`。

---

## 审核结论（marx 维护 `status`）

| status | 含义 | 后续 |
|---|---|---|
| `待审核` | 刚提交，排队中 | marx 待处理 |
| `审核中` | marx 正在看 | — |
| `已通过` | 通过 | marx 手动 Move 到 `.claude/skills/` + 在 `.claude/skills/README.md` 加一行 + skill-board 登记 |
| `需修改` | 有问题，需提交人改 | 见 PR comment，改完重新提交 |
| `已驳回` | 不收 | 关 PR，目录可删 |

---

## 提交前自检（参考 `.claude/skills/README.md` checklist）

- [ ] 目录至少含 `SKILL.md`（frontmatter 有 `name` + `description`）
- [ ] 有 `LICENSE`（推荐 MIT）
- [ ] 第三方代码保留原 LICENSE + 标注来源
- [ ] **无 secrets / token / 绝对路径 / 个人 cache**
- [ ] 脚本满足 [[CLAUDE.md]] §5.x 跨平台基线（团队脚本用 Python 3 标准库 / Node；mac-only 能力在 SKILL.md 顶部标 `Platform: macOS only`）
- [ ] `提交说明.md` 必填字段已填

---

## 关联

- 待审核总览：[[_待审核看板]]
- 提交模板：`_提交模板/提交说明.md`
- 正式 skill 清单 + 添加 checklist：`.claude/skills/README.md`
- 治理规则：[[CLAUDE.md]] §0 / §2.1 / §5

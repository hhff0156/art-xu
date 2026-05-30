## Summary

Codex 副审 → marx 拍板 → Claude Code 落地的一次全 vault 治理整理。22 commits (+3 marx 自带 pre-existing) 落 governance / link / IDB / members / skills 五条线。

## Highlights

- 🔒 **治理**: CODEOWNERS 清掉已出 org 的 reviewer，补 Mnemosyne 红区保护，`.claude/skills/` / `AGENTS.md` 加红区
- 🔗 **链接**: dangling 23(失真) → 803(实测) → **46** (99.53% 健康度) · 三层治理 (strict / report-only / placeholder)
- 📂 **IDB**: README 修旧 `剧本/{故事}/` → `1-项目 Projects/IDB/{故事}/`；4 个 _admin 文档加别名 banner（保留 AI 触发语约定）
- 📦 **归档**: 跑鞋 4 个 `_v*_backup` (48 文件) → `4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/`
- 👥 **成员**: ff4551987 退场归档 + onboarding PROPOSAL marx 接手；12 个 GitHub org 成员建占位 profile
- 🛠️ **Skills**: 41 skill 全审计 (active 22→30，pending-license 5→0，pending-review 12→1)；6 H 级 SKILL.md 加 risk frontmatter；16 个新 MIT LICENSE

## Health metrics

| 指标 | 审计前 | 本 PR 后 |
|---|---:|---:|
| 链接 dangling (健康度) | 803 (91.73%) | 46 (**99.53%**) |
| Skills 有 LICENSE | 25/41 | **39/41** (frontend-design 已有内部声明) |
| H 级 skill 有 risk frontmatter | 0/6 | **6/6** |
| 12 名无 profile 成员 | 12 | **0** |
| 4 个跑鞋 backup 污染 active 区 | 是 | **否** |

## Commits (sorted by theme)

### 治理基础
- `6c79cd1` `fix(governance): update CODEOWNERS, PR template, and team-baseline ownership`
- `b2e35d3` `docs(governance): add template map MOC (平台-档-2026-TEMPLATES v1.0)`
- `099d575` `docs(onboarding): inherit ff4551987 onboarding-refactor proposal to marx`
- `7bb9c69` `chore(members): archive ff4551987 profile (out of org as of 2026-05-30)`

### 链接治理 v1.3.1 (99.5% target)
- `07084f0` `fix(check-links): v1.3 raw docstring + inline placeholder exemption + worktree-based CI baseline`
- `1ebe396` `docs(links): reset baseline to 803/91.75% and introduce 3-tier governance (v1.3)`
- `3c77e90` `feat(scripts): add inject-placeholder-links cross-platform helper`
- `5a91cd5` `chore(links): inject placeholder_links:true into AI Digest / ai-course / marx Drafts (508 files)`
- `10933d3` `fix(check-links): v1.3.1 stop skipping attachments/ in target index`
- `1597b8f` `docs(stubs): add 4 high-frequency dangling-target stubs (决议 5 §3 落地)`
- `5bc640a` `fix(links): clear 14 source-side false-positive dangling (lesson 标题 / 文件名 / mcp.example.json)`

### IDB 路径 + 归档
- `803fe6b` `docs(idb): fix legacy 剧本/{故事} path references in _admin/README-IDB.md`
- `8f3ec8b` `docs(idb): add path-alias banner to 4 operator-facing _admin docs`
- `9e07830` `chore(idb): archive 跑鞋 _v*_backup directories to 4-归档 Archives/`

### 成员管理
- `b1e4d3c` `feat(templates,scripts): add member-profile template + cross-platform init script`
- `f344f44` `chore(members): init 12 placeholder profiles for unmapped org members`

### Skills 治理
- `2297ff3` `chore(skills): add audit ledger with status/risk classification per skill`
- `b5f8588` `chore(skills): add MIT LICENSE to 5 marx-batch skills (pending-license → active)`
- `ce3a7c6` `chore(skills): add risk/writes_paths/needs_user_confirmation frontmatter to 6 H-skills`
- `a4ef031` `docs(skills-audit): draft K3 audit report for an batch 12 skills`
- `d027d26` `chore(skills): add MIT LICENSE to 11 an-batch skills (Copyright an)`
- `c435902` `chore(skills): K3 P2 promote 8 skills to active in audit ledger`

### Pre-existing (marx 自带)
- `902cd8b` `feat(mnm-logo): 入库 C1 基因飞升三子派徽记 → 视觉资产库 §4.4`
- `04e7b4c` `vault backup: 2026-05-30 09:51:42`
- `4a7b187` `vault backup: 2026-05-30 03:51:40`

## Test plan

- [x] `python3 scripts/check-links.py --json` → dangling=46 / health=99.53%
- [x] `grep xingyuwu717 .github/CODEOWNERS` → 无匹配
- [x] `ls 20_Members/{12 handles}/README.md` → 12 个全在
- [x] `ls "4-归档 Archives/IDB-跑鞋-历史版本-2026-05-30/"` → 4 个 backup
- [x] `ls .claude/skills/*/LICENSE | wc -l` → 39 (frontend-design 用 LICENSE.txt)
- [x] 跑 `python3 -W error::SyntaxWarning scripts/check-links.py --json` 无 warning
- [ ] CI link-check workflow 跑通 (push 后 GitHub Actions 自动跑)
- [ ] marx 抽样 read 4 个 stub 笔记，确认内容合理
- [ ] marx 抽样 read 1-2 个新 12 占位 profile 确认格式 OK

## Source documents

完整审计/起草文档在 [20_Members/marx/Drafts/审查执行-20260530/](../tree/main/20_Members/marx/Drafts/审查执行-20260530/) (B0-B9 + K3 + PR-计划)。

## Notes

- 22 commits 全部按 CLAUDE.md "治理预授权" 走精确 `git add` + 语义 commit；零 `git add -A` / 零 `--amend` / 零 `reset`
- 链接治理 v1.3.1 引入「strict / report-only / placeholder」三层；CI workflow 仍维持 report-only 拦门（marx 后续决议是否切 strict）
- `readme-updater` skill 是唯一剩余 pending-review（等 marx 把"默认只可改 owner 自己 README"写入 SKILL.md 正文后转 active）
- `tencent-cvm-deploy` skill 被锁 dev-incomplete（marx K3 Q2 决定后续处置）
- 业务参考类 `alipay-web-payment` / `apikey-platformize` 维持 active 但 marx 后续 K3 Q3 可重新评估

## Co-Authored-By

Codex (副审) · Claude Code Sonnet 4.5 (执行) · marx (决策 + 红区拍板)

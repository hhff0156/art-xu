<!--
完整 Git 工作流见:
3-资源 Resources/平台层-流程规范/平台-档-2026-GIT 团队 Git 协作流程.md

CODEOWNERS 会根据你改的路径自动 @ 对应 reviewer,不用手动指定。
-->

# PR 类型

- [ ] 📚 提交新的 team lesson
- [ ] 📝 修订已发布 lesson
- [ ] 🔧 vault 治理 / 工作流改动
- [ ] 🎬 创作内容(具体 IP)
- [ ] 🐛 修笔记错误(typo / 链接断了 / frontmatter)
- [ ] 其他:

---

## 改了什么

(用一句话说明)

## 为什么

(背景 / 触发原因)

## 影响范围

- 影响哪些笔记:
- 影响哪些 IP:
- 是否涉及 wikilink 重命名 / 移动:[ ] 是 / [ ] 否
  - 若是,反向链接是否已处理:[ ] 已 / [ ] N/A

## 自检

- [ ] 不在 marx 明确禁动的目录(`.obsidian/`、`.claude/`、`.claudian/`、附件、`.canvas`、`.base`)
- [ ] frontmatter 完整(team lesson 必填:status / 阶段 / submitter / submit_date / severity)
- [ ] 与 [[CLAUDE]] §1 工作规范一致(双链优先、命名规范)
- [ ] 没有破坏现有 wikilink 关系
- [ ] 大文件已走 Git LFS 或独立云存储(>50MB)

## 给 reviewer 的话

(可选:有什么特别想让 marx 看的?)

---

<!-- 给 reviewer 看的快速路由参考(GitHub 自动 @,但你心里可以有数)
| 改的路径 | 自动 @ 谁 |
|---|---|
| 1-项目 Projects/IDB/、银河遗纪/、2-领域 Areas/IDB-IP/(非 _canon、_admin) | @dingan323424-dev @xingyuwu717 |
| 2-领域 Areas/IDB-IP/_canon/、_admin/ | @nbswgn100k-boop |
| CLAUDE.md、首页.md、.gitignore、.github/、_templates/ | @nbswgn100k-boop |
| 团队 lessons/、平台层-* | @nbswgn100k-boop |
| 其他 | @nbswgn100k-boop |
-->


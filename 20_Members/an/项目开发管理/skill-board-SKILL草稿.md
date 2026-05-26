---
tags: [skill-board, skill-spec, draft]
---
# 「看板 skill」设计草稿（skill-board）

> 这是 skill 的**设计规格**。确认后再安装到 `.claude/skills/skill-board/SKILL.md`(那是受限目录,需你点头)。

## 触发场景

用户说到「登记 skill / 扫描 skills / 给某 skill 升版 / 改状态 / 刷新看板」时启用。

## 数据约定

- 单一数据源:`20_Members/an/项目开发管理/skills/<name>.md`
- 每个笔记按 README 的 frontmatter 规范;统一打 `#skill-registry` 标签。

## 能力（operations）

1. **scan-register｜扫描登记**
   扫 `.claude/skills/*/` 目录,对每个尚未登记的 skill,在 `skills/` 下新建笔记(status 默认「开发中」),已登记的跳过。报告新增了哪些。

2. **bump-version｜升版**
   输入「<skill> 升到 vX.Y,改了 <说明>」→ 改对应笔记 frontmatter 的 `version`、`updated`;在「## 版本日志」顶部追加 `- **vX.Y** (今天) <说明>`。

3. **set-status｜改状态**
   输入「<skill> 状态改为 <想法/开发中/已上线/待优化/已弃用>」→ 改 frontmatter `status` + `updated`。

4. **set-next｜记优化项**
   输入「<skill> 下一步做 <事>」→ 改 frontmatter `next`。

5. **refresh-html｜刷新仪表盘**
   读全部 `#skill-registry` 笔记 → 重新生成 `exports/skill-dashboard.html`(按状态分栏的卡片仪表盘)。

## 约束

- 每次只改单个 skill 笔记的 frontmatter / 版本日志,改完报告 diff。
- 不动 `skills/` 以外的内容;HTML 只写 `exports/`。
- Dataview / Bases 视图**无需 skill 维护**(它们自动读 frontmatter)。

## 版本

- v0.1（草稿）— 定义数据约定与 5 个 operation

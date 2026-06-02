---
type: member-profile
name: 谭雯禹
role: 兼任
portfolio: 人事板块
phase: production
joined: 2026-05-27
status: active
aliases: []
---

# tanwy

## 自我介绍

负责团队 **人事板块**（人员档案、入职 onboarding、岗位编排等）。详细个人介绍待本人补。

> [!note] 关于 frontmatter `role`
> 字段值 `兼任` 是 `_template` 默认枚举之一，实际职能 = 人事。[[00_Team/Onboarding/一键接入提示词]] 当前 role 枚举（编剧 / 导演 / 兼任）尚未覆盖职能岗，可作为后续进化项反馈给维护者。

## 我在做的项目

- （待本人补充——人事板块通常跨 IP 服务，按需挂接相关项目目录）

## 个人空间入口

- `Lessons/` — 个人 lesson 收集（私有，不进 Git）
- `Memory/` — 个人创作直觉 / 灵感卡片（私有，不进 Git）
- `Drafts/` — 草稿区（AI 默认把生成内容放这里）

## 接入进度 checklist

按 [[00_Team/Onboarding/一键接入提示词]] 步骤映射，截图（Obsidian 文件树 `tanwy/{Drafts,Lessons,Memory,README}`）体现的实际进度：

- [x] 步骤 0 · 环境自检
- [x] 步骤 1 · `handle = tanwy`，`joined = 2026-05-27`（中文真名 / 联系方式待本人补）
- [x] 步骤 2 · 冲突检查（无冲突）
- [x] 步骤 4 · `cp _template → tanwy/`（`Drafts` / `Lessons` / `Memory` / `README.md` 见 Obsidian 文件树）
- [x] 步骤 5 · `.claudian/claudian-settings.json` `userName` 已配为 `wy`（建议改齐成 `tanwy`，但属本机 gitignore 配置，本人决定是否改）
- [x] 步骤 6 · `_Index.md` Dataview 按 `type: member-profile` 抓取，刷新后可见
- [ ] 步骤 3 / 7 / 8 · 当前分支 `wy` 未符合 [[00_Team/Onboarding/ONBOARDING]] §4.2 命名标准（首次入职应为 `member/tanwy-init`）；working tree 不干净（100+ `.claudian/sessions/*.meta.json` 待 commit）；commit + push + PR 待走 §4.2 流程
- [ ] 正文 3 段（自我介绍 / 项目 / 联系方式）继续完善

## 个人偏好（给 Claudian 看）

> 仅 tanwy 个人默认，不覆盖 CLAUDE.md §5 团队规则；其他成员不受影响。

- **HTML 默认格式 = reveal.js 幻灯片**：当 tanwy 让我"做个 HTML / 转 HTML / 导出 HTML"且**没明确说"要可打印 / 邮件分享 / 阅读版"**时，默认走 `obsidian-md-to-revealjs` skill，输出 `*.reveal.js.html`。
- **何时走静态 HTML**：tanwy 明确点名"可打印 / 阅读版 / 静态网页 / 邮件分享"时，才回退到 `obsidian-md-to-html`，输出 `*.html`。
- **不要手写 HTML**：与 CLAUDE.md §5 一致——一律走 skill，不直接 Write 手写 HTML。

## 联系方式

- IM:（待补）
- 邮箱:（待补，原 `tfcf67409@gmail.com` 已废）
- GitHub:（待补，原 `tfcf67409-source` 已废）
- 时区: Asia/Shanghai（如不对自己改）

---
type: registry
title: 本机 skill localhost 端口分配表
status: active
created: 2026-05-28
updated: 2026-06-01
tags: [skill-registry, port-registry]
---

# 本机 skill localhost 端口分配表(单一数据源)

> [!important] 为什么要这张表
> 多个 skill 都会在本机起 localhost 服务。以前各 skill 的源码默认全是 `npm run dev → :3000`,
> 谁先起占谁、后起的撞端口或被路由到错的 app(串台)。本表是**唯一权威**:
> 每个会起本机服务的 skill 固定一个**互不重叠**的端口,源码 / 启动器 / 文档都以本表为准。
>
> 改端口 = 改本表 + 同步对应 skill 源(`.claude/skills/{skill}` 属团队共享,走治理类 review)。

## 分配规则

- **工作台 / 看板家族**:`30xx` 段,每个间隔 10(3000 / 3010 / 3020 / 3030 …),给热重载/子服务留余量。Next.js 工作台 + skills-board 看板自身都放这段(浏览器里长期开着、要好记)
- **其它 Python 单文件 server**:`78xx` / `87xx` 段(如 concept-designer 7878、skills-frontend 8731)
- 新增本机 web skill → 在本表领取下一个空位,**不要**复用 `npm run dev` 默认的 3000

## 当前分配

<!-- machine-readable: 列顺序固定 port | skill | stack | role | 启动 | 备注 -->

| port | skill | stack | role | 启动方式 | 备注 |
|------|-------|-------|------|----------|------|
| 3000 | transmodal-workstation | Next.js | 网页版 Claudian 聊天工作台 | `npm run dev` | 锚点端口,不动 |
| 3010 | poster-studio-web | Next.js | 海报工作台 | `启动海报工作台.command` / `npm run dev` | 源码 package.json 已固定 -p 3010 |
| 3020 | video-studio-web | Next.js | 视频生成工作台 | `npm run dev` | 源码 package.json 已固定 -p 3020 |
| 3030 | skill-board | Python(可选) | 本看板自身的可选 live server | `python serve.py` | skill 名是 `skill-board`(`.claude/skills/skill-board/`);看板脚本本体在 `20_Members/marx/skills-board/`,看板 HTML 也可直接 file:// 打开,无需起服务;2026-05-29 从 8740 迁来,与工作台家族同段、好记 |
| 7878 | concept-designer | Python | 概念设计 webapp | `scripts/server.py`(`PORT=` 可覆盖) | 已隔离 |
| 8731 | skills-frontend | Python | 文案工作台 / IP 创作 dry-run 面板 | `WORKSTATION_USER=<你> python .claude/skills/skills-frontend/server.py` | 团队 skill(user/IP 自适应);8731 被占自动顺延到 8740(skills-board 迁走后 8740 已空) |
| 8765 | 工作技能沉淀-工作台 | Python | 工作技能沉淀 campaign 操作台(实时扫卡/按人进度/维度盲区/评审队列/催办) | `python3 server.py`(在 `20_Members/marx/工作技能沉淀-工作台/`;`PORT=` 可覆盖) | marx 自由区个人工具,非团队 skill;只读 vault 不写盘;2026-06-01 领位 |
| 8766 | 提报审阅台 | Python | 审阅成员经 PR 提报的工作技能沉淀/lessons(只读拉 PR 分支渲染全文 + Approve/评论/Request changes/Merge 入库) | `python3 server.py`(在 `20_Members/marx/提报审阅台/`;`PORT=` 可覆盖) | marx 自由区个人工具,非团队 skill;git fetch+show 只读 PR 分支,不切 HEAD/不动工作树;2026-06-01 领位 |

## 非本机 app 的端口引用(不在隔离范围,仅备注)

这些是**部署教程 / 服务端示例**里出现的端口,不是本机 skill app,无需隔离:

| 端口 | 出处 | 性质 |
|------|------|------|
| 3001 / 5432 | tencent-cvm-deploy | 远程 CVM 部署示例(Node backend / Postgres) |
| 3001 | apikey-platformize | B2B API 服务端示例 |

## 关联

- 看板:`skills-board.html`(由 `build_board.py` 生成,含实时占用探测)
- 跨平台约束:见 [[CLAUDE.md]] §5.x — 本目录脚本均为 Python 3 标准库,0 依赖

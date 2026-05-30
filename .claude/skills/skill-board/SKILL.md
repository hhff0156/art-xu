---
name: skill-board
description: 管理 marx 的 skills 台账与版本看板。当用户提到「登记 / 扫描 skills」「给某 skill 升版」「改某 skill 状态」「记优化项」「刷新看板 / 刷新仪表盘」时使用。台账入口在 `20_Members/marx/skills-board/`, 端口分配 SSOT 是 `PORT-REGISTRY.md`。
owner: marx
version: 0.1.0
license: MIT
---

# skill-board

管理 marx 的 skills 台账 + 端口隔离看板。**核心原则:单一数据源 + 看板由脚本生成,人不手改 HTML。**

## 数据约定

单一数据源(全部进 git,团队共享):

- **每个 skill 自己的 `SKILL.md` frontmatter** —— `name` / `version` / `owner` / `license`(可选:`risk` / `writes_paths` / `needs_user_confirmation` / `writes_external`)是 build_board.py 读的字段
- **`20_Members/marx/skills-board/PORT-REGISTRY.md`** —— 本机会起 localhost 服务的 skill 的端口 SSOT,改端口必须改这里
- **每个 skill 自己的 `LICENSE` 文件** —— 看板里"license"列以 LICENSE 第一行是否含 `MIT License` 判定

**不再**维护 `20_Members/an/项目开发管理/skills/<name>.md` 那种"每 skill 一笔记 + #skill-registry 标签"的旧模型(2026-05-30 决议:旧 dataview 模型与本目录已不再同步,统一改读 frontmatter)。

## 入口脚本

全部在 `20_Members/marx/skills-board/`,纯 Python 3 标准库,0 依赖,跨平台(CLAUDE.md §5.x)。

| 入口 | 用途 |
|---|---|
| `python 20_Members/marx/skills-board/build_board.py` | 扫描 `.claude/skills/` 全部 SKILL.md frontmatter + 解析 PORT-REGISTRY,生成 `skills-board.html`(原子写入 `.html.tmp` 后 `os.replace`),同时跑串台检测 |
| `python 20_Members/marx/skills-board/build_board.py --check` | 漂移检测模式。检测重复端口(DUP)/源码端口与登记端口不一致(DRIFT)/SKILL.md `version` 占位符(PLACEHOLDER)/PORT-REGISTRY 登记但 SKILL.md 不存在(UNKNOWN)。有任一问题 exit 1 并列清单,无问题 exit 0 `OK: no port drift` |
| `python 20_Members/marx/skills-board/serve.py` | 启动本机 live server,**只绑 `127.0.0.1:3030`**(无外网暴露,无 auth)。每次请求重新生成,实时看占用状态。可选;直接 `file://` 打开 `skills-board.html` 也行 |
| `20_Members/marx/skills-board/skills-board.html` | 看板产物。打开方式二选一:浏览器双击(file://);或先跑 `serve.py` 走 `http://127.0.0.1:3030/` |

`build_board.py` 输出的 HTML 列含:skill 名 / port / source file / version / license / setup_type / risk_markers / 一句话描述。

## 端口分配

权威源:`20_Members/marx/skills-board/PORT-REGISTRY.md`(改这里 = 改源 = 改各 skill 源)。当前分配(快照,以 PORT-REGISTRY 为准):

| port | skill | stack | role | 启动方式 |
|------|-------|-------|------|----------|
| 3000 | transmodal-workstation | Next.js | 网页版 Claudian 聊天工作台 | `npm run dev` |
| 3010 | poster-studio-web | Next.js | 海报工作台 | `bash setup.sh` 后 `npm run dev` |
| 3020 | video-studio-web | Next.js | 视频生成工作台 | `bash setup.sh` 后 `npm run dev` |
| 3030 | skills-board | Python | 本看板可选 live server | `python serve.py` |
| 7878 | concept-designer | Python | 概念设计 webapp | `python scripts/server.py` |
| 8731 | skills-frontend | Python | 文案工作台 / IP 创作 dry-run 面板 | `WORKSTATION_USER=<你> python .claude/skills/skills-frontend/server.py`(8731 被占自动顺延 8740) |

## 触发词与行为

| 用户说 | Claude 做 |
|---|---|
| 「扫描登记 skills / 登记 skills」 | 跑 `python 20_Members/marx/skills-board/build_board.py`,在回复里报告新增/漂移情况 |
| 「{skill} 升到 vX.Y,改了 ZZ」 | 编辑该 skill 的 `SKILL.md` frontmatter `version: X.Y`(及对应 `source/package.json` 如有),不再写 dataview 笔记 |
| 「{skill} 状态改为 …」 | 不再自动改;状态由 `.claude/skills/README.md` 的审计台账人工维护,Claude 仅起草 diff |
| 「{skill} 下一步做 …」 | 起草一条短 note 给用户(以前是 frontmatter `next` 字段;新模型下用 SKILL.md 末尾的 `## 后续 / Backlog` 章节,Claude 起草不直接改) |
| 「刷新看板 / 刷新仪表盘」 | 跑 `python build_board.py`,然后提示用户用 `file://` 打开 `skills-board.html`(或 `python serve.py` 起 live server) |
| 「检查端口漂移 / 看有没有串台」 | 跑 `python build_board.py --check`,把 exit code + 输出贴回 |

## 改动规则(治理)

- PORT-REGISTRY.md 修改属**治理类**改动(CLAUDE.md「治理类改动的执行边界」)—— AI 只能起草 diff,marx 手动 merge。
- `build_board.py` / `serve.py` 自身的修改同样治理类。
- skill-board 不写其他 skill 的内容;只读 frontmatter + 渲染。

## 约束

- 单一数据源就是各 skill 自己的 `SKILL.md` frontmatter + PORT-REGISTRY,不要建并行登记本。
- 看板 HTML 是脚本产物,**不要手改**;改了 build_board.py 才会持久。
- serve.py 必须绑 `127.0.0.1`(不是 `0.0.0.0`),这是本机工具不是公网服务。

## 更新日志

- v0.1.0 (2026-05-30) — SKILL.md 重写以对齐 marx 的 `build_board.py` / `serve.py` 体系(弃用 `20_Members/an/项目开发管理/skills/` + #skill-registry 旧 dataview 模型);同步 build_board.py 新增 `--check` 漂移检测模式 + frontmatter-driven 字段(license / setup_type / risk_markers);serve.py 绑定 `127.0.0.1` 并 `allow_reuse_address`;`__pycache__/` 入 `.gitignore`。

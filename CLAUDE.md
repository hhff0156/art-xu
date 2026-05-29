# AI 助手写盘边界（团队协作规则）

适用范围：本 vault 内所有 AI 写盘类插件（Claudian / Copilot / Smart Connections 等）。

## 默认写权限

- ✅ 自由写入：`20_Members/{当前用户}/**`
- ⚠️ 需人工确认后才写：`10_Submissions/{当前用户}/**`、`2-领域 Areas/{IP}-IP/**`（含 task/、README、草稿。**例外**：canon 路径、`{IP}-IP/task/lessons/**`、`{IP}-IP/方法论银行/**` 仍按"默认禁止"）
- ❌ 默认禁止写入：`00_Team/**`、`3-资源 Resources/**`、`2-领域 Areas` 下不属于任何 `{IP}-IP` 的目录、`4-归档 Archives/**`、`_templates/**`、其他成员 `20_Members/{他人}/**`、canon 路径（见下）、任意 IP 下 `task/lessons/**`、任意 IP 下 `方法论银行/**`（核心资产，须人工 review 后由用户移入）

## 写入团队区的标准流程

1. AI 在 `20_Members/{当前用户}/Drafts/` 生成草稿
2. 用户人工 review
3. 用户用 Obsidian Move file 移到目标位置（保留反向链接）

## 硬性指令

- 任何 create / write / rename 前，先检查目标路径是否在允许范围
- 不在允许范围的写操作，必须先向用户确认，等明确"可以"才执行
- 不批量写团队区。一次涉及 >5 个团队区文件，停下来请求分批确认
- 移动文件一律用 Obsidian fileManager API，禁止文件系统层面 rename

## Canon 路径的特殊保护

Canon 物理位置因 IP 而异（模式 A：`{IP}/canon/`；模式 B / Mnemosyne：`{IP}/超canon/` + `{IP}/{sub-unit}/_canon-{sub-unit}特定/`）。路径段匹配以下任一即视为 canon，按"默认禁止"处理：

- 路径段名 = `canon`
- 路径段名 = `超canon`
- 路径段名以 `_canon-` 开头（含 `_canon-XX特定`）

（canon 是 IP 根基，AI 误写会污染所有依赖它的剧本/分镜/世界观，恢复成本极高。）

## 治理类改动的执行边界（决策 / 执行 / 起草三权分离）

**治理类**改动（影响他人或团队规则），AI **只能起草建议**，不得代为执行编辑器/git 操作。**决策权和执行权都在改动发起人手里**。

**什么算"治理类"**：本 `CLAUDE.md`、各成员 `SOUL.md`、`canon/`/`超canon/`/`_canon-*`；项目根 `.gitignore`/`.gitattributes` 等团队共享配置；`.obsidian/`/`.claude/`/`.claudian/` 下团队共享配置（除 `.gitignore` 列出的本机 per-user 项）；影响多成员的命名约定/PARA 结构/wikilink 约定；任何改变现有反向链接的批量重命名/移动；host 上多 agent 共用的全局配置（如 `~/.claude/skills/` 团队共享 skill）。

| 角色 | AI 可以做的 | AI 不可以做的 |
|---|---|---|
| **起草** | 写 proposal 草稿（放发起人自由区如 `20_Members/{当前用户}/Drafts/`）；给精确到字符的 diff/patch/commit message；列影响范围与回滚方案 | — |
| **决策** | — | ❌ 替发起人决定"该不该改" |
| **执行** | — | ❌ 直接 Edit/Write 治理文件；❌ 自动 `git add`/`commit`/`push` 治理改动 |

**例外（已显式授权）**：发起人本人**当次会话**明确说"执行/改/写"，AI 才可执行**该次明确指定的**改动；默认状态等同"未授权"，按起草走。

**不算治理类（AI 在已授权场景下可执行）**：

| 类型 | 例子 | AI 行为 |
|---|---|---|
| 发起人自由区写盘 | `20_Members/{当前用户}/Drafts/` 任何文件 | 按"默认写权限"默认允许 |
| 发起人本机配置 | `~/.openclaw/`、`~/.claude/settings.local.json` | 发起人授权后可执行（非团队共享） |
| 发起人主导的内容创作 | IDB 剧本 / 鱼骨图 / 笔记内容 | 按常规白名单 |

### 治理改动的语义 commit 预授权（AI 边做边提交）

**为什么**：Obsidian Git 每 30 min auto-commit（`vault: auto-sync`）会把 AI 未提交的成体系改动打包进无语义 backup commit，本地历史不可追溯。pre-push hook 已拦治理 push，故**本地 commit 无对外风险**。

**预授权（对上表「执行：❌ 自动 git commit 治理改动」的有限松绑）**：AI 做治理类 / `.claude/skills/` / 多文件成体系改动时，**每完成一个逻辑单元，可自主 `git commit` 一个语义 commit**，无需逐次征求授权——条件全部满足：

1. **只 commit，绝不 push**。治理 push 仍一律人工 `GOVERNANCE_PUSH_OK=1`，pre-push gate 不变。
2. **精确 add**：只 `git add` 本逻辑单元涉及的文件（改前已在对话里列过路径），**禁止 `git add -A` / `git add .`**（避免卷入 Obsidian Git 待备份的其他散改动 / 他人素材）。
3. **语义 message**：走 `git-commit-helper` 规范（`type(scope): ≤72 字 subject` + 空行 + body 说明 why + `Co-Authored-By` 尾注）。
4. **抢周期**：逻辑单元一完成立即 commit（抢在 30 min auto-commit 前）；长任务分多个 commit；auto-commit 仅兜底未提交的散改动。
5. **canon / 超canon / `_canon-` 仍默认禁止 AI 写**；本预授权不含 canon 内容的创建或提交。
6. **仍禁止**：改 git config、`--amend`、`reset`、`push`、`--no-verify`。

**回滚**：删除本节即恢复「治理改动需逐次授权 commit」。

### 治理改动 push 优先走 PR

治理类改动（`CLAUDE.md` / `AGENTS.md` / 各成员 `SOUL.md` / canon / 团队共享配置）即便能用 `GOVERNANCE_PUSH_OK=1` 直接 push main，也**优先开 PR 走评审**，不缺省 bypass 仓库「改动须经 PR」的分支保护。直接 push 仅限发起人明确决定 / 紧急场景，事后补 PR 说明。

---

# 图片 / 视频生成工作流（Claudian 行为规则）

`vault-media` MCP（团队服务器 `mcp.swgn100k.com`）已是「生成 → 自动传腾讯云 COS → 返回公读 URL」。媒体**不落本地、不进 git**：笔记只放一行 URL、内联从 COS 显示。

## 硬性规则

1. **生成媒体 = 调 `vault-media` 工具，用返回的 COS 公读 URL**（`generate_image`/`image_to_video`/`text_to_video`，URL 形如 `https://trbucket-….cos.ap-shanghai.myqcloud.com/obsidian-media/...`）。**不要再 base64 解码、不要下载到本地 `attachments/`**（旧流程已废弃，会占盘、撑大仓库）。
2. **内联嵌入**：图片 `![](COS_URL)`；视频 `<video controls src="COS_URL" width="640"></video>`（阅读模式才渲染播放器）。
3. **登记 URL**：每次生成后追加进当前用户记录本（不存在按模板新建，表头 `日期 | 描述 | 模型 | COS URL` + 预览区）：图片 → `20_Members/{当前用户}/attachments/图片URL.md`；视频 → `20_Members/{当前用户}/attachments/视频URL.md`。**只记用户主动让生成的；测试/废弃不进表。**
4. **标注模型**：`generate_image`→**GPT-image-2**；`image_to_video`/`text_to_video`→**Seedance 2.0**（经 `api.apiyi.com`/火山方舟，返回数据不带模型字段，以工具定义为准）。
5. **不要改 `.claude/mcp.json` 的 `contextSaving`**（省 context 模式，与存图无关）。
6. **图生视频参考图须先压缩**（避免 nginx 413，上限约 1MB）：跨平台 Python（需 Pillow），最长边 640、JPEG q60；输出路径打印在 stdout，下游 base64 读该路径。否则被 nginx 413 拦。
7. **视频 `poster=` 规则**：唯一合法来源是「本次 `image_to_video` 入参的那张源图 URL」。跨会话引用旧视频、或拿不到当时入参源图时**一律不加 `poster=`**（让浏览器用 mp4 首帧——宁可没封面也不要错封面）；`text_to_video` 没有入参源图，**永远不加 `poster=`**。

> 完整 HTTP 调用 SOP（initialize 握手 → `generate_image` / `image_to_video` → 提取 COS URL，含参考图压缩与 base64 一行命令、视频参数）→ 见 [[平台层-MCP操作SOP]]。

---

# 成稿打分工作流 · gate2 三模型评委会（Claudian 行为规则）

小说**成稿**打分（gate2）走共享 MCP `score-mcp`（团队服务器 `mcp.swgn100k.com`，与 vault-media 同机、同一套 Bearer 鉴权）。三模型 **Opus 4.8 / GPT-5.5 / Gemini 3.1 Pro** 经 apiyi 各自独立按统一 rubric 打分、**互不通气、不聚合**，返回三份 scorecard。系统见 [[审稿系统-Hermes]]，流程见 [[打分loop-SOP]]，rubric 见 [[成稿打分-rubric-v1]]。


## 硬性规则

1. **成稿打分 = 调 `score-mcp` 的 `score_draft`**，不在本地手搓三次模型调用。服务器握 apiyi key、并行三模型、返回三份独立 scorecard（六维分 + Top3 改稿优先级 + 一句话总评 + 该模型自判）。
2. **三家各打各的，不聚合**：放行与否由**人工**看三份分 + 稿子签字。Claude/服务都不得自动签 verdict。
3. **服务 stateless，记忆/记录留 git**：三份 scorecard 套 `打分记录.md.template` 写进 `1-项目 Projects/{IP}/{故事名}/审稿/{故事名}打分-v{N}.md`（写 project 属「需人工确认」，先点头）；跨故事「反复弱项/校准」记忆维护在 `3-资源 Resources/平台层-审稿系统-Hermes/Hermes成稿打分层/记忆/scorer-{IP}.MEMORY.md`（Hermes 格式，随 git 全队共享，谁打分谁 commit）。
4. **模型版本不焊死**：以 apiyi 当前最强推理档为准（勿用 Flash/mini 速度档）。换版改服务器 `score_mcp.py` 的 `PANEL`，源在仓库 `Hermes成稿打分层/server/score_mcp.py`。
5. **密钥铁律**：apiyi key 只在服务器 `.env`；成员只在自己 `.claude/mcp.json` 放 `vmcp_` token，绝不进 git。

> 成员一次性接入（`.claude/mcp.json` 加 `score-mcp` 块）+ 完整 `score_draft` 调用 SOP（端点 `https://mcp.swgn100k.com/score`、arguments 字段、约 2 分钟、`health` 探活）→ 见 [[平台层-MCP操作SOP]]。

---

# Skill 自我进化工作流 · 三模型逼问（Claudian 行为规则）

skill 用真实使用反馈 + 三模型评委会持续进化（配方源自 [[人物_Garry_Tan]]，见 [[概念_Evals]]）。系统见 [[skill进化-Hermes]]，流程见 [[skill进化-SOP]]，测试规范见 [[evals规范]]。评委会复用 `score-mcp` 的 `improve_skill`。

## 硬性规则

1. **用完任意团队 skill，主动写 field report**：按 `field-report模板.md.template` 写带「真实输入 + skill 实际输出 + 哪里不对 + 期望」的报告（只写一句抽象抱怨没用——评委会要看真实 I/O 才能"尝菜"），然后 `python3 平台层-skill进化-Hermes/scripts/collect_report.py {skill} <报告>` 入队。敏感信息先脱敏。
2. **进化是批量 + 人审，不是 per-report 自动改**：攒够（默认≥3）或维护者说"进化 X"才跑 `evolve.py {skill}`，只产出**提案**（skill diff + 回归测试），**绝不自动改 skill**。skill 是团队共享资产（治理类），落地由维护者 review 后手动执行。
3. **改进必须落两层测试**：每条采纳的改法配一条**确定性回归断言**（进 `队列/{skill}/evals/`，`run_eval.py` 跑）+ 必要时 LLM-judge 语义判据。只靠 LLM-judge 会漂移、会被刷分。
4. **被修复的 field report → 永久 eval 用例**，`source` 指回原报告；以后谁改坏，`run_eval.py` 立刻红。
5. **triage**：不是所有"问题"都改 skill——分清 skill 的锅 / 用户输入问题 / 模型能力天花板。
6. **落地后**：skill-board 该 skill 版本号 +1 记一条日志，对应 report `status` 改 `resolved`。

| 用户说 | Claudian 动作 |
|---|---|
| 「记一下我用 {skill} 遇到的问题」/「我用完 {skill} 了」 | 按模板写 field report（带真实 I/O）→ collect_report 入队 |
| 「进化 {skill}」/「{skill} 攒够了跑一轮」 | `evolve.py {skill}` → 三模型提案 → 提示维护者 review，**不自动改 skill** |
| 「跑 {skill} 的回归」 | `run_eval.py {skill}` → 确定性断言全绿才算没回归 |

---

# Lesson 工作流指令映射（Claudian 行为规则）

用户说出下列任意自然语言指令时，按对应的精确操作执行。

## 指令：推进评审队列
**句式**：含"推进评审 / 提交评审 / 提名 / promote to candidate"任一。
**前置**：① 当前活动笔记存在；② frontmatter 含 `lesson` 标签和 `scope: project`，否则停下报告"这不是一条项目层 lesson"。
**操作**：`tags` 追加 `candidate-team`（已存在则跳过，报告"已经在队列里了"）。**权限**：任意用户。

## 指令：撤回评审
**句式**：含"撤回评审 / 退出评审 / withdraw from candidate"任一。
**前置**：当前笔记 `tags` 含 `candidate-team`，否则报告"这条不在评审队列里"。
**操作**：`tags` 移除 `candidate-team`。**权限**：任意用户。

## 指令：通过晋升
**句式**：含"晋升 / 通过 / approve and promote"任一。
**前置**：① 用户必须用 `[[标题]]` 明确给出目标，不接受"当前笔记"作隐式目标；② 目标须有 `#lesson` 和 `candidate-team`，否则停下报告；③ **honor-system 确认**：先复述"我理解你想把 [[X]] 晋升到团队层，请确认你被授权做这个决定"，用户回"确认/yes/可以"才执行（无法验证身份是已知限制，git commit 留操作者记录）。
**操作**：① `scope` 改 `team`；② `tags` 移除 `candidate-team`；③ `tags` 追加 `team-lesson`。

## 指令：驳回评审
**句式**：含"驳回 / 拒绝晋升 / reject"任一。
**前置**：同"通过晋升"①②③。
**操作**：`tags` 移除 `candidate-team`（`scope` 保持 `project`，不动文件位置）。

## 指令：查询评审队列
**句式**：含"评审队列 / 候选 / candidate queue / 待评审"任一。
**操作**：扫全 vault，过滤同时有 `#lesson` 和 `#candidate-team` 的笔记，按 `file.mtime` 降序，每行 `标题 | 源项目 | 作者 | 最后更新日期`。**权限**：任意用户（只读）。

## 通用规则
1. 上述写入目标都在 `1-项目 Projects/{IP}/task/lessons/`（按写权限属"默认禁止 AI 写入"）。但用户明确发起本节指令即构成 explicit user instruction，可执行——**严格限定本节指令范围、只改 frontmatter、每次单文件**。超范围仍走"先向用户确认"。
2. 句式接近但不完全匹配时，先复述理解的意图让用户确认（"我理解你想把当前这条 lesson 推进评审队列，对吗？"）。
3. 操作后简短报告：动了哪个文件、frontmatter diff、有无警告。
4. 用户说"撤销/undo"时，回滚刚才那步 frontmatter 改动。

---

# CLAUDE.md — Obsidian Vault 工作约定

约束 Claude 在本目录的所有行为。与本文件冲突的默认习惯，均以本文件为准。

## 0. 仓库性质
- 当前目录是 **Obsidian Vault**，不是普通代码仓库。
- 所有 `.md` 按 **Obsidian Flavored Markdown (OFM)** 处理，非 GitHub Flavored。
- 仓库根：`/Users/marx13738460375/Documents/Obsidian Vault`

## 1. Obsidian 工作规范
### 1.1 链接与引用
- **优先双链** `[[笔记名]]`，而非 `[文本](路径.md)`；不要把已有 wikilink 改写成普通 Markdown 链接。
- 不破坏已有链接关系：重命名/移动文件前先排查反向链接。
- 嵌入 `![[笔记名]]`、块引用 `[[笔记名#^块ID]]`、标题引用 `[[笔记名#标题]]` 均保留原样。
### 1.2 笔记命名
- 新建笔记优先清晰中文标题；文件名即标题，避免 `/ \ : * ? " < > |` 等破坏跨平台兼容的字符。
- 同主题多篇用前缀分组（如 `Obsidian-插件清单.md`、`Obsidian-快捷键.md`）。
### 1.3 Obsidian 专有语法（保留并正确使用 OFM）
- **Frontmatter**（YAML）：`tags` / `created` / `aliases` 等字段。
- **标签**：行内 `#标签` 与 frontmatter `tags:`。
- **Callout**：`> [!type] 标题` + `> 内容`，type 常用 `note`/`tip`/`warning`/`important`/`quote`/`todo`。
- **任务列表**：`- [ ]` 未完成 / `- [x]` 已完成。
- **内链**：`[[笔记]]` / `[[笔记|显示文本]]` / `[[笔记#标题]]` / `[[笔记#^块ID]]`。
- **嵌入**：`![[图片.png]]` / `![[笔记]]` / `![[笔记#标题]]`。

## 2. Vault 安全规则
### 2.1 隐藏目录（默认禁止改动）
未经我明确要求，**不得修改或删除** `.obsidian/`、`.claude/`、`.claudian/` 及其他 `.` 开头目录中的任何内容。
- **例外**：`.claude/skills/` 是团队共享 skill 资产（2026-05-26 commit `d410b8f` 起）。允许 AI **读 + 触发使用**；但**写改动**（新增 skill / 改 SKILL.md / 删 skill）仍按"默认禁止"，走治理类起草-review-Move 流程。索引见 `.claude/skills/README.md`。
### 2.2 文件操作前必须确认
- **删除/移动/重命名前**，先：① 说明影响范围（反向链接、嵌入引用、Canvas 引用）；② 列受影响文件清单；③ 明确征求确认，得到"确认/同意/执行"才动手。
- **批量修改前**，先给：完整计划 + 文件清单（精确到路径）+ 预期变更（摘要级）。
### 2.3 默认不动（除非明确要求）
- 附件（`.png`/`.jpg`/`.jpeg`/`.gif`/`.webp`/`.svg`/`.pdf`/`.mp4`/`.mp3` 等）、Canvas（`.canvas`）、Bases（`.base`）、模板目录（`Templates/` 或 `模板/`）、Daily Notes 目录。

## 3. PARA 组织规则
| 目录 | 含义 | 收录 |
|---|---|---|
| `1-项目 Projects/` | 项目 | 有明确目标和截止时间的事项 |
| `2-领域 Areas/` | 领域 | 长期承担的责任（健康/财务/家庭/职业发展/习惯） |
| `3-资源 Resources/` | 资源 | 感兴趣的主题与参考资料（教程/读书笔记/技术参考） |
| `4-归档 Archives/` | 归档 | 已完成或不再活跃的内容 |

归位：学习/教程/参考 → 资源；长期责任/习惯/健康/财务 → 领域；有目标和截止时间 → 项目；已完成/不活跃 → 归档。每个一级目录下按主题再分子目录（中英混合可，风格一致）。

## 4. 执行习惯
1. **先只读分析再提建议**：模糊请求默认先扫描/阅读，不直接动手改文件。
2. **改前列文件清单**：即使改一个文件也说明路径。
3. **改后给变更摘要**：列新增/修改/删除项。
4. **输出风格**：简洁、结构化、中文为主；能用表格/列表就不用大段散文。
5. **不主动总结闲聊**：仅在实质变更或回答问题时输出必要内容。

## 5. 工具偏好（本 vault 制作 HTML / 演示文稿）
"做 HTML"先判断目的（演示 or 阅读），走对应 Python skill，**不允许手写 HTML**。

| 场景 | 走哪个 skill | 后缀 |
|---|---|---|
| 演示/给团队展示/投屏/幻灯片 | `~/.claude/skills/obsidian-md-to-revealjs/convert.py` | `*.reveal.js.html` |
| 阅读/打印/邮件分享静态网页 | `~/.claude/skills/obsidian-md-to-html/convert.py` | `*.html` |

**硬性约定**：
1. 演示类文件名必须 `.reveal.js.html` 结尾，普通静态 HTML 用 `.html`，便于一眼区分。
2. 两 skill 零外部依赖（Python 3 标准库 + jsdelivr CDN），vault 内任意位置可执行。
3. revealjs 依赖 html 的 parser（改 parser 两边都受益），不要复制 parser 代码。
4. 不直接 Write 手写 HTML——先确认目的、选 skill、跑 skill。
5. 输出位置遵守 §0 写权限：落 `00_Team/`、`3-资源 Resources/` 等"默认禁止"区须先确认。
6. 两 skill 已通过 `.claude/skills/` 团队共享（2026-05-26 commit `d410b8f` 起，索引见 `.claude/skills/README.md`）；队友 pull 后按 skill name 自动加载，无需各自装。触发只看 skill name，host 或 vault 路径均可命中。
7. **团队共享脚本一律跨平台**（见 §5.x）：进 git 且队友会执行的脚本只用 **Python 3 标准库** 或 **Node.js**；禁止把 mac-only 命令（`sips`/`pbcopy`/`pbpaste`/`open`/`osascript`/`say`/`afplay`/bash heredoc 等）写进 CLAUDE.md、`.claude/skills/`、`.claude/settings.json` 等团队共享路径。Mac 限定能力封装进 mac-only skill，SKILL.md 顶部标 `Platform: macOS only`。

**触发关键词**：演示（revealjs）"演示文稿/幻灯片/slide deck/给团队展示/投屏/reveal.js/演讲用"；阅读（html）"转 html/导出 HTML/可分享网页/可打印版本/做个小站"。

### §5.x 跨平台脚本基线（团队共享脚本的硬约束）
团队成员混用 mac/Windows。**任何会进 git、被队友 Claude Code 加载/执行的脚本**必须满足以下基线，否则不许合入：

| 维度 | 允许 | 禁止 |
|---|---|---|
| 语言 | Python 3（优先标准库；依赖列 `requirements.txt`）、Node.js（列 `package.json`） | bash/zsh/PowerShell 专属脚本进团队共享路径 |
| 命令 | `python`/`node`/`git`/`curl`（三平台都有） | `sips`/`pbcopy`/`pbpaste`/`open`/`osascript`/`say`/`afplay`/`launchctl`/bash heredoc（`<<EOF`）等 mac/Unix 专属 |
| 路径 | `pathlib.Path`、相对路径、`{当前用户}` 占位符 | 硬编码 `/Users/...`、`C:\Users\...` |
| 行尾 | 仓库根 `.gitattributes` 统一 `eol=lf` | 提交 CRLF/混合行尾 |
| 入口 | `python convert.py`（mac 同学自己 `alias python=python3`） | 写死 `python3`（Windows 默认只装 `python`） |

**适用范围**：CLAUDE.md 所有可执行代码块、`.claude/skills/**`、`.claude/settings.json` 的 hook 命令、`00_Team/**` 下 `.sh`/`.py`/`.js`、CLAUDE.md 中被引用为"团队默认走的"工具脚本。
**例外（显式标注后可保留）**：mac 限定 GUI 驱动类 skill（如 `claudian-bridge`/`feishu-cc-bridge-deploy`，SKILL.md 首行 `Platform: macOS only`，Windows 同学跳过）；个人 host `~/.claude/skills/` 脚本（不进 git，纯本机）。
**违规处理**：团队共享路径发现 mac-only 片段，起草 Python/Node 等价实现走治理类 review。

> 待整改：① ✅ 2026-05-27 媒体工作流 `sips` 压图已换 Python(Pillow) 跨平台实现；② 媒体 SOP（已抽离至 [[平台层-MCP操作SOP]]）剩余 bash/heredoc/`/tmp` 硬编码路径待整改，需单独提案。

## 6. 备忘
- 本文件是「领域」级长期文件，任何修改遵循 §2.2 确认流程。
- 发现本文件规则与 Obsidian 默认行为或某插件冲突，先告知，不擅自调整。

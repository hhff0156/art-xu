---
name: transmodal-workstation
description: 给团队成员搭一个本机网页版工作台,在浏览器里跟 Claudian 一样跟 Claude 聊,自动用本人 Claude Code 凭据,自动接 vault tools + vault-media MCP(出图/出视频)。触发关键词:"搭一个我自己的工作台 / 装个本机 dashboard / transmodal workstation / 网页版 claudian / 浏览器里跑 claude code". 不适用:服务器/远程部署(本 skill 只为单机 localhost)。
owner: marx
version: 0.2.3
cross-tool: false
last-verified-against-source: "v0.2.3 (2026-05-30) · 同步 source/ 时必须更新"
platform: macOS + Linux (bash setup)
risk: H
writes_paths: []
writes_external:
  - 本机 ~/work/transmodal-workstation/ (Next.js 项目源 + node_modules)
  - 起 localhost:3000 服务,spawn 本地 claude CLI 进程
  - 继承所有本机 Claude Code 凭据(MCP / tools / skills 全部可调)
needs_user_confirmation: true
can_touch_canon: false
rollback: "kill node 进程 + mv ~/work/transmodal-workstation ~/work/transmodal-workstation.backup-<ts>(或人工 rm)"
audit_status: active            # marx 自己,LICENSE 已补(commit ?)
---

# Transmodal Workstation —— 本机网页版 Claudian

> 一个跑在 `localhost:3000` 的 Next.js 小站,聊天 UI 跟 Obsidian 里 Claudian 一致,后端 spawn 本机 `claude` CLI。
> **零额外凭据** —— 你 Claude Code 已经登录 + 装好的所有 MCP / tool / skill 全部继承。
> 视觉:warm minimal,工具调用走可折叠卡片,媒体走 thumbnail + lightbox,markdown 完整渲染。

## 适用 / 不适用

✅ **适合用本 Skill**:
- 你已经装好 Claude Code(`claude` CLI 可用,会话已登录)
- 你想要"打开浏览器就能跟 Claude 聊"而不是每次开 Obsidian 边栏
- 你想在多个屏幕/平铺窗口里用 Claude(浏览器窗口可随便摆,Obsidian 边栏不行)
- macOS / Linux 都行(只测过 macOS,Linux 应该也成,Windows 没测)

❌ **不适合**:
- 远程访问 / 多人共用一个实例(没做 auth,纯 localhost 单机)
- 没装过 Claude Code(本 skill 不负责装 claude CLI,先 `npm i -g @anthropic-ai/claude-code` 再来)
- 想绕开 Claude Code 直接调 Anthropic API 省钱(走的就是 claude CLI 这条路,计费跟 Claude Code 用法一致)

## 一键部署

```bash
# 在 vault 根目录(因为 setup.sh 在 .claude/skills/transmodal-workstation/ 下)
bash .claude/skills/transmodal-workstation/setup.sh
```

（底层调用跨平台 `setup.py`(Python 3 标准库,0 依赖);Windows 用户请用 WSL。）

脚本会做:
1. 检测 `claude` CLI 存在
2. 用 vault 根目录作为 `VAULT_ROOT`(从当前 cwd 推)
3. 把 `source/` 拷到 `~/work/transmodal-workstation/`(已存在则报错让你手动决定)
4. 写 `.env.local`(只填 `VAULT_ROOT` 一项)
5. `npm install`(约 1-2 分钟)
6. 打印怎么启动 + 怎么进浏览器

启动:

```bash
cd ~/work/transmodal-workstation
npm run dev          # → http://localhost:3000
```

## 首次使用须知(Read Before First Open)

> 本 skill 加入 vault 后 2-3 天内连出 7 个体验 hotfix(per-user 身份 / 多 tab / 跨会话引用 / ESC 中断 / sparkle 反馈)。下面 5 条是它们的**最终态**,首次打开浏览器前读完,少踩一周的坑:

1. **每个浏览器 tab = 一个独立对话**。要并行多个任务(策划 / 写作 / 调试)就点 header 的 **+ 新会话** 开新 tab,各 tab 互不干扰、各自独立 `--resume` session。别让两个 tab 都停在 `#conv=default`(会撞 storage)。详见下方「多会话」节。
2. **历史自动落盘 + 可跨 tab 引用**。当前对话会自动写到 `20_Members/{WORKSTATION_USER}/.workstation/convs/{convId}.md`(已在 `.gitignore`,不污染 git)。在另一个 tab 里说 `conv=<前 8 位>` 或贴完整 URL,模型会 Read 出那段历史。详见下方「跨会话引用」节。
3. **思考态看 sparkle**。右上角 sparkle 图标**金色慢转**就是 Claude 正在工作——**不要重复点发送**。看不到视觉反馈多半是旧 bundle,`Cmd+Shift+R` 硬刷。
4. **ESC / 停止 中断**。pending 时按 **ESC** 或点红色 **停止** 按钮即杀掉 claude 子进程,中断不丢上下文,下条消息接着聊。详见下方「中断当前 turn」节。
5. **身份是 per-user**。`setup.sh` 已把你写进 `.env.local` 的 `WORKSTATION_USER`(= 你在 `20_Members/` 下的目录名);要换人改这行重启即可。首次打开可先问一句「我是谁 / 当前 vault 是哪个 / 能看到 vault-media MCP 吗」做冒烟测试。

## 自定义 brand(可选)

部署后,改 `~/work/transmodal-workstation/.env.local` 加两行:

```bash
NEXT_PUBLIC_TITLE=我自己的工作台
NEXT_PUBLIC_VAULT_NAME=Obsidian Vault   # 如果你 vault 文件夹名不是默认这个
```

然后 `Ctrl+C` 重启 `npm run dev` 生效(env 是启动时读的)。

## UI 行为开关

| 环境变量 | 默认 | 作用 |
|---|---|---|
| `NEXT_PUBLIC_HIDE_TOOLCALLS` | **隐藏**(任何非 `"false"` 的值都隐藏) | `=false` 才显示工具调用气泡(Read / Glob / Bash / MCP …)。默认状态下你只会看到 "思考中…" pulse + 最终文本,跟 Claudian 加 CSS 片段后是同一种观感 |

改完同样要 `Ctrl+C` 重启 `npm run dev` 才生效——`NEXT_PUBLIC_*` 是 Next.js 在 client bundle build 时静态注入的,运行时改 env 不会热更。

## 工作原理(给好奇的人)

每条用户消息进来,后端 spawn 一个新的 `claude -p` 子进程:

```
claude -p
  --input-format stream-json
  --output-format stream-json
  --include-partial-messages
  --verbose
  --permission-mode bypassPermissions   # YOLO toggle 关掉时切 acceptEdits
  --add-dir <VAULT_ROOT>
  --mcp-config <VAULT_ROOT>/.claude/mcp.json   # ★ 强制加载 vault 级 MCP
  --resume <session_id>                 # 多轮记忆
  --model <opus|sonnet|haiku>
  --effort <low|medium|high|xhigh|max>
  --append-system-prompt <prefer-mcp-tools-nudge>
```

stdin 喂用户消息(text + 可选 base64 图);stdout 是 NDJSON,parser 把 `assistant.tool_use` / `user.tool_result` / `stream_event.content_block_delta` / `result.usage` 抽出来转成 dashboard 自家的 NDJSON 推给浏览器。

UI 端的渲染:
- 文本 → react-markdown + remark-gfm(粗体/列表/表格/代码块/blockquote/wikilinks)
- 工具调用 → 可折叠 `ToolCallCard`(脉冲点+名字+一行摘要)
- 图片 / 视频 → `MediaThumb`(48% 宽 16:10 缩略卡片,2 个一行)→ 点击 `MediaLightbox`(全屏+ESC 关闭)

## 多会话(同浏览器 N 个独立)

URL hash 当会话 ID。打开 `localhost:3000` 自动跳到 `#conv=default`;header 右上点 **"+ 新会话"** 会开一个新 tab、URL 形如 `#conv=550e8400-e29b-41d4-a716-446655440000`(UUID v4),每个 tab 独立的消息历史 + 独立的 claude `--resume` session。Header 上 conv 标签只显示前 8 位,完整 ID 在 URL 里。

| 操作 | 怎么做 |
|---|---|
| 开新独立会话 | header 点 **+ 新会话** |
| 切换会话 | 各 tab 切换;或手动改 URL `#conv=xxx`(改完页面会自动 reload) |
| 收藏某会话 | 直接收藏 URL,关 tab 后重开同 URL 历史还在 |
| 清空当前 | 点 **清空当前**,只清这个 tab 的会话,不影响其他 |

**老用户升级**:第一次打开 `#conv=default` 时,旧版的 `transmodal.chat.v1` localStorage 会自动迁移到 `transmodal.chat.v1:default`,**历史不会丢**。settings(模型 / effort / yolo)始终全局,不按会话隔离——本来就是用户偏好。

**陷阱**:如果两个 tab 都停在 `#conv=default`,它们仍然共用 storage 会撞;**总是用 "+ 新会话" 按钮**就不会掉进这个坑。

## 跨会话引用(让 tab A 读 tab B 的历史)

每个 tab 的完整消息历史会**自动落盘**(200ms debounce)到 vault:

```
20_Members/{你 WORKSTATION_USER}/.workstation/convs/{convId}.md
```

`.workstation/` 由仓库根 `.gitignore` 排除(`20_Members/*/.workstation/`),纯本机 runtime,不污染 git、不会被同事 pull 到。

落盘格式是带 YAML frontmatter 的 markdown,每条消息一段 `## 用户` / `## 工作台`,模型 Read 出来直接是人类可读对话稿。只存 text content,不存 tool_use 块(噪音太大)。

**使用方式**:在 tab A 里直接说

> "为 `http://localhost:3000/#conv=4f3a8b21-...` 那段对话里的词写首完整的歌曲"

或者直接说 `conv=4f3a8b21`——`route.ts` 的 system prompt 已经教过模型:看到这种引用就 `Read 20_Members/{你}/.workstation/convs/<convId>.md`。模型读到后基于 tab B 的内容在 tab A 里回答。

**前提**:`.env.local` 必须设了 `WORKSTATION_USER=<你在 20_Members/ 下的目录名>`(`setup.sh` 默认会写)。没设的话 persist endpoint 返回 400,跨会话引用失效——退化到只能手动复制粘贴。

**对比 Obsidian 直接打开 vault 文件**:你也可以在 Obsidian 里打开 `20_Members/你/.workstation/convs/` 翻所有对话稿——但因为它在 `.gitignore` 里,Obsidian 不会被搜索结果污染。

**清空一个 conv 的 vault 文件**:`清空当前` 按钮只清 localStorage,vault 文件不会自动删。要彻底删:手动 `rm` 那个 `.md`,或下次发新消息时会被覆盖(empty messages 会跳过写盘,所以纯清空 + 不发消息的话,旧文件留在原地)。

**迁移**:换机器只需要 `rsync 20_Members/你/.workstation/ → 新机:20_Members/你/.workstation/`,所有历史带走。

**与"多会话"的关系**:多会话讲的是 *N 个独立会话* 怎么各自跑;跨会话引用讲的是 *会话之间怎么互相看到对方*。两者正交,共同支撑"同浏览器里跑多个并行任务,需要时拿过来用"的使用方式。

## 中断当前 turn(停止 / ESC)

> TL;DR:pending 时右上 sparkle 图标金色慢转 = 正在工作;按 **ESC** 或点 **停止** 即中断。

模型回得太慢、跑歪了、或你只是想换个问法,不想等它写完整段:

| 操作 | 效果 |
|---|---|
| 点输入框旁边的 **停止** 按钮(红色,只在 pending 时出现) | 客户端 `AbortController` abort fetch → 后端 `req.signal` 监听到 → SIGTERM 杀 claude 子进程 → 2 秒后 SIGKILL 兜底 |
| 按 **ESC** 键(等价于点停止) | 同上;只在 `pending` 时挂键盘监听,IME 输入法的 ESC 取消候选词不会被误判 |

中断后会在助手气泡尾部追加一行 `⏹ 已停止`(非 `❌` 错误);该 turn 的会话上下文已落在 claude `--resume` session 里,下条消息继续会沿用。

**idle watchdog**(无输出自动 kill):防 claude 或下游 MCP 卡死成"17 分钟僵尸进程"。

- **普通回合**:`180s` 无任何 stdout 输出即 kill(默认值)。
- **出图 / 出视频在途时自动放宽**:一旦检测到 `mcp__vault-media__*`(generate_image / image_to_video / text_to_video / edit_image)工具在途,静默窗口临时放宽到 `480s`(8min)——因为生成期间 claude 本来就没有 stdout,不该被误杀;对应 `tool_result` 一回来就恢复 180s。
- 命中时报 `aborted: no output for <N>s`(N 取当时生效的窗口)。直接发新消息再来即可。
- **两个窗口都可用环境变量调**(写进 `~/work/transmodal-workstation/.env.local`,重启 `npm run dev` 生效):`WORKSTATION_IDLE_MS`(默认 180000)、`WORKSTATION_MEDIA_IDLE_MS`(默认 480000,须 < `maxDuration` 的 600s 上限)。

## 几个坑 & 工程笔记

| 现象 | 原因 | 处理 |
|---|---|---|
| 浏览器看不到新代码 | Next dev HMR 偶尔接不上,旧 JS 一直在跑 | `Cmd+Shift+R` 硬刷 |
| backend: unknown | 浏览器拉 `/api/chat/backend` 失败,通常因为 `claude` 不在 PATH | 在 `.env.local` 设 `CLAUDE_BIN=/abs/path/claude` |
| 视频生成等很久(>2min)| vault-media MCP 上游 Seedance 排队/算力 | watchdog 在媒体在途时已放宽到 8min,正常等即可;>8min 还没回再手动 `kill` 重来 |
| 模型走 Bash 手工 curl 出图 | 模型读到 vault `CLAUDE.md §媒体工作流` 里的 shell 脚本,把它当标准路径 | 本 skill 已经 `--append-system-prompt` 把它纠正过来。如果未来 CLAUDE.md 改了脚本,这条 nudge 可能要同步更新 |
| `image_to_video` 把一张图分拆成 5+ 次 Bash 调用磨蹭 | 模型习惯了多步 curl + base64 + 压缩拆开走 | 本 skill 已在 system prompt 写死 `[image_to_video FAST PATH]`:**一条 Python 一行命令完成下载+压缩+base64,然后直接调 MCP image_to_video**。硬上限 3 次 Bash 调用,超了自动报错 |
| 上传图大于 ~1MB | vault-media nginx 413 | 客户端 base64 直接传 claude CLI,大图它会自己用 sips 压;一般无感 |
| 长时间无输出忽然报 `aborted: no output for <N>s` | 服务端 idle watchdog 触发(claude / MCP 卡死)。普通回合 180s、出图/出视频在途 480s | 直接发新消息;频繁出现 → 检查 vault-media MCP 服务器健康,或调大 `WORKSTATION_MEDIA_IDLE_MS` |
| 出图/出视频被 `no output for 180s` 杀掉(旧 bug)| 旧版 watchdog 不区分"卡死"和"正在生成",180s 一刀切 | v0.2.1 起媒体在途自动放宽到 8min,已修复;旧实例重跑 setup.sh 或单文件 cp `route.ts` |
| 看到 sparkle 没动 / 思考态没视觉反馈 | 旧 bundle 没刷新(Next dev HMR 没热替换 module 级常量) | `Cmd+Shift+R` 硬刷;sparkle 金色慢转行为见 commit 0d2ff9d / 482ee5a |

## 升级 / 重新部署

```bash
# 升级:--force 自动把旧目录备份到 ~/work/transmodal-workstation.backup-YYYYMMDD-HHMMSS
bash .claude/skills/transmodal-workstation/setup.sh --force
```

`.env.local` 不会被默默吞掉;备份目录里还在,新装完按提示把 `WORKSTATION_USER` 等值拷过去。

`localStorage` 里的对话历史和 session_id 不会被 setup.sh 动(那在浏览器里,不在文件系统)。
要清历史:浏览器顶栏点 **清空当前**(只清当前会话)。

> 如果只是想拿到某个具体文件的更新(如 `ChatView.tsx`),也可以单文件 cp,不重新 setup:
> ```bash
> cp .claude/skills/transmodal-workstation/source/app/components/ChatView.tsx \
>    ~/work/transmodal-workstation/app/components/ChatView.tsx
> ```
> `.env.local` 不会被覆盖。Next dev HMR 通常会自动捕获新文件;没生效就浏览器 `Cmd+Shift+R` 硬刷。

## 更新日志

- **v0.2.3（2026-05-30）** —— 安全收口 + 端口对齐 + 跨平台 setup（codex 副审落地）
  - **安全收口 `/api/open-folder`**（`source/app/api/open-folder/route.ts`）：旧版用 `exec()` + 字符串拼接打开路径，输入里含 `$(...)` / 反引号 / 双引号即可在 shell 里执行任意命令。现改 `execFile('open', [abs])`（argv,不过 shell），且强制 resolve-then-containment-check 限定在 `<vault>/.claude/skills/` 内，且必须是已存在的目录，方法改 POST，杜绝注入面。
  - **端口对齐 PORT-REGISTRY**（`source/lib/workstations.ts` / `source/lib/launchers.ts`）：`skills-board` 旧绑 3040、`song-master` 旧绑 3030,与单一数据源 `20_Members/marx/skills-board/PORT-REGISTRY.md` 不一致。现 `skills-board` 校正到 3030(用 `python serve.py` 启动)、`song-master` 与 `marx-dashboard`(3040)从 SEED / launchers 移除,等 PORT-REGISTRY 正式分配后再回归。
  - **媒体 star 校验 + 写锁**（`source/app/api/media/star/route.ts`）：`WORKSTATION_USER` 用 `SAFE_USER` 正则(`^[A-Za-z0-9_-]{1,32}$`)挡 `..` / 斜杠 / 空格;`desc` / `model` 去掉 `\r\n\t|` 并 clamp 长度;`removeUrl × 2 + appendRow` 套进 per-file Promise lock,并发 star 不再交错破坏 markdown 表。
  - **vault-file 重名不再静默选最短路径**（`source/app/api/vault-file/route.ts`）：旧版 `pick(arr) = 排序后第一个`,basename 撞名时悄悄返回错的文件。现 ambiguous → 409 `{ ok: false, error: "ambiguous", candidates: [...] }`,让调用方按完整路径再来。SVG / PDF 加 `X-Content-Type-Options: nosniff` + 严 CSP(`default-src 'none'; img-src 'self' data:; sandbox`),拦阻 SVG 内联脚本 / PDF 顶层文档化。
  - **setup 安装器跨平台 + `--force` 改为备份不删除**：新增 `setup.py`(Python 3 stdlib,Linux/macOS 跨平台),`setup.sh` 退化为 1 行 wrapper(`exec python setup.py "$@"`)。`--force` 不再 `rm -rf` DEST,而是 `mv DEST DEST.backup-YYYYMMDD-HHMMSS`,旧 `.env.local` 仍在备份目录里、按提示拷回新装。Windows 路径直接给"请用 WSL"并 exit 1。
  - **LICENSE 已补 MIT**(本仓库 `.claude/skills/transmodal-workstation/LICENSE`,Copyright 2026 marx),版本/许可证三处对齐(`package.json` 0.2.3 / SKILL.md frontmatter v0.2.3 / README 审计表 pending-license 去掉本 skill)。
  - **老用户升级**：`bash .claude/skills/transmodal-workstation/setup.sh --force`(旧目录会自动备份)。
- **v0.2.2（2026-05-29）** —— 前端 watchdog 媒体感知 + 重复图修复 + 本机改动回灌源
  - **前端 idle watchdog 也媒体感知**（`source/app/components/ChatView.tsx`）：前端静默 watchdog 旧版固定 240s（= 后端 180s + 60s 缓冲）。后端媒体窗口抬到 480s 后，240s 的前端反而先 abort、把还在出图/题诗（`edit_image`）的后端一起 SIGTERM 掉（症状：`⚠️ 连接静默超过 240s 无数据`）。现前端也按 `mcp__vault-media__*` 在途放宽到 540s（= 后端 480s + 60s），保住"健康连接下后端先报、前端只兜底"的不变量。中断提示同步改为显示实际生效窗口（240/540）。
  - **同一张图重复渲染两次修复**（`source/app/components/MessageBody.tsx`）：`parseSegments` 旧版在原始文本上抓 `![](url)`，连代码块里的也抓 —— 模型给的"可粘贴保存"代码片段被渲成第二张缩略图，还残留一个空代码块。现 `parseSegments` 代码块 / 行内代码感知，里面的媒体语法保持字面量、只渲染真正的内联图。
  - **本机领先改动回灌源**：把本机实例领先于源的 `ChatView.tsx`（前端 watchdog、`skill` prop、重置会话等 5/28 功能）、`MessageBody.tsx`（obsidian:// 链接处理）、`app/s/[skill]/page.tsx`（skill 专属页路由）一并回灌进 `source/`，消除"重跑 `setup.sh` 会丢本机修复"的漂移。现 `source/` 与本机实例逐字节一致。
  - **老用户升级**：重跑 `setup.sh`，或单文件 cp `ChatView.tsx` + `MessageBody.tsx`；客户端组件改动需浏览器 `Cmd+Shift+R` 硬刷才生效（Next dev HMR 不一定热替换 module 级常量）。
- **v0.2.1（2026-05-29）** —— watchdog 修两个 bug（`source/app/api/chat/route.ts`）
  - **出图/出视频不再被误杀**:idle watchdog 旧版 180s 一刀切,出图(GPT-image-2)/出视频(Seedance)生成期间 claude 无 stdout,>180s 就被当"卡死"杀掉(症状:`aborted: no output for 180s`)。现改为**媒体感知**:检测到 `mcp__vault-media__*` 工具在途时静默窗口放宽到 480s(8min),`tool_result` 回来即恢复 180s;普通回合的卡死检测不变。两窗口可用 `WORKSTATION_IDLE_MS` / `WORKSTATION_MEDIA_IDLE_MS` 调。
  - **修 `Controller is already closed` 未捕获异常**:客户端断开后 `proc.on("close")` 仍 `emit` → `controller.enqueue` 抛 `ERR_INVALID_STATE` uncaughtException。现 `emit()` 加 `streamClosed` 标志 + `try/catch`,`controller.close()` 收进 `closeStream()` 守护,彻底消除。
  - **老用户升级**:重跑 `setup.sh`,或单文件 cp `route.ts`(见「升级 / 重新部署」)。
- **v0.2（2026-05-28）**
  - **opt1 冷启动 profile 服务端预注入**：`source/app/api/chat/route.ts` 在 Node 端直接读 `20_Members/{member}/README.md` + `hermes-workspace/SOUL.md` + `Memory/` 文件名，拼进 `--append-system-prompt`；新 session 不再让模型自己 Read 这些文件（省 2–3 次工具往返 + 一轮"读你档案"的回合）。
  - **opt3 🔄 重置会话按钮**：`source/app/components/ChatView.tsx` header 新增按钮，断开 claude `--resume` 的 session（下一条消息从空上下文重开）但**保留当前对话显示**，context% 飙高时一键清场，不必开新 tab。
  - **老用户升级**：重跑 `setup.sh`，或按上节「升级 / 重新部署」单文件 cp `route.ts` + `ChatView.tsx`。
- **v0.1** —— 初版。

## 谁可以改 / 谁可以提 PR

- skill 本体(`.claude/skills/transmodal-workstation/`)按 vault `CLAUDE.md §"治理类改动"` —— AI 起草,人 review,人 merge
- 你自己的本机实例(`~/work/transmodal-workstation/`)随便改,改坏了就重跑 setup.sh

## 相关

- vault `CLAUDE.md §5 工具偏好` —— 本工作台属于"本机工具"档次,不和"做 HTML"那两个 skill(`obsidian-md-to-html` / `obsidian-md-to-revealjs`)冲突
- `claudian-bridge` skill —— 在终端里把内容塞给 Claudian。本 skill 更偏向"反过来,把 Claudian 体验搬到浏览器"
- `claudian-media-mcp-setup` skill —— 装 vault-media MCP。本 skill **不会重复装**,假设你已经装好(看 `.claude/mcp.json` 里有没有 vault-media)

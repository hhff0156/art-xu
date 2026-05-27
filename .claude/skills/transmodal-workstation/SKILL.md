---
name: transmodal-workstation
description: 给团队成员搭一个本机网页版工作台,在浏览器里跟 Claudian 一样跟 Claude 聊,自动用本人 Claude Code 凭据,自动接 vault tools + vault-media MCP(出图/出视频)。触发关键词:"搭一个我自己的工作台 / 装个本机 dashboard / transmodal workstation / 网页版 claudian / 浏览器里跑 claude code". 不适用:服务器/远程部署(本 skill 只为单机 localhost)。
owner: marx
version: 0.1
cross-tool: false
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

## 自定义 brand(可选)

部署后,改 `~/work/transmodal-workstation/.env.local` 加两行:

```bash
NEXT_PUBLIC_TITLE=我自己的工作台
NEXT_PUBLIC_VAULT_NAME=Obsidian Vault   # 如果你 vault 文件夹名不是默认这个
```

然后 `Ctrl+C` 重启 `npm run dev` 生效(env 是启动时读的)。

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

## 几个坑 & 工程笔记

| 现象 | 原因 | 处理 |
|---|---|---|
| 浏览器看不到新代码 | Next dev HMR 偶尔接不上,旧 JS 一直在跑 | `Cmd+Shift+R` 硬刷 |
| backend: unknown | 浏览器拉 `/api/chat/backend` 失败,通常因为 `claude` 不在 PATH | 在 `.env.local` 设 `CLAUDE_BIN=/abs/path/claude` |
| 视频生成等很久(>2min)| vault-media MCP 上游 Seedance 排队/算力 | 多等几分钟;5min 还没回手动 `kill` 重来 |
| 模型走 Bash 手工 curl 出图 | 模型读到 vault `CLAUDE.md §媒体工作流` 里的 shell 脚本,把它当标准路径 | 本 skill 已经 `--append-system-prompt` 把它纠正过来。如果未来 CLAUDE.md 改了脚本,这条 nudge 可能要同步更新 |
| 上传图大于 ~1MB | vault-media nginx 413 | 客户端 base64 直接传 claude CLI,大图它会自己用 sips 压;一般无感 |

## 升级 / 重新部署

```bash
# 拉新版 vault → 重跑 setup
rm -rf ~/work/transmodal-workstation       # ⚠️ 会清掉 localStorage 之外的本地状态
bash .claude/skills/transmodal-workstation/setup.sh
```

`localStorage` 里的对话历史和 session_id 不会被 setup.sh 动(那在浏览器里,不在文件系统)。
要清历史:浏览器顶栏点 **清空历史**。

## 谁可以改 / 谁可以提 PR

- skill 本体(`.claude/skills/transmodal-workstation/`)按 vault `CLAUDE.md §"治理类改动"` —— AI 起草,人 review,人 merge
- 你自己的本机实例(`~/work/transmodal-workstation/`)随便改,改坏了就重跑 setup.sh

## 相关

- vault `CLAUDE.md §5 工具偏好` —— 本工作台属于"本机工具"档次,不和"做 HTML"那两个 skill(`obsidian-md-to-html` / `obsidian-md-to-revealjs`)冲突
- `claudian-bridge` skill —— 在终端里把内容塞给 Claudian。本 skill 更偏向"反过来,把 Claudian 体验搬到浏览器"
- `claudian-media-mcp-setup` skill —— 装 vault-media MCP。本 skill **不会重复装**,假设你已经装好(看 `.claude/mcp.json` 里有没有 vault-media)

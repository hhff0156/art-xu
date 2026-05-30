---
name: video-studio-web
description: 给团队成员搭一个本机网页版视频生成工作台。一键 setup 到 ~/work/video-studio,在浏览器里跑 Seedance 2.0(文/图生视频)+ Veo 3.1(8s 强音轨)+ GPT-image-2(出图/参考图),自动连本人 vault 的 vault-media MCP,生成结果落 COS + 入画廊 + 可一键内联到笔记。视觉:Mercury warm minimal。触发关键词:"搭一个视频生成工作台 / video studio / 网页版生视频 / 浏览器里跑 Seedance / 视频生成 GUI / 本机视频生成站点". 不适用:服务器/远程部署(只为单机 localhost);不教如何装 vault-media MCP(看 claudian-media-mcp-setup)。
owner: marx
version: 0.1.2
license: MIT
cross-tool: false
---

# Video Studio — 本机网页版视频生成工作台

> 一个跑在 `localhost:3020` 的 Next.js 小站,GUI 调你 vault 的 `vault-media` MCP,把"出图 → 出视频 → 入画廊"做成 30 秒能上手的工作流。
> 视觉:warm minimal,跟 [[transmodal-workstation]] 同一色系。
> **依赖前置**:你 vault 的 `.claude/mcp.json` 里得有 `vault-media` 条目(看 [[claudian-media-mcp-setup]])。

## 适用 / 不适用

✅ **适合用本 skill**:
- 你已经装好 vault-media MCP(`.claude/mcp.json` 里有 `vault-media` 条目),想用 GUI 而不是聊天调它
- 你想批量出几张图 + 几段视频,需要画廊浏览 + 一键复制内联代码
- 你想用"角色卡"管多主角,跨镜头复用描述
- macOS / Linux 都行,Windows 需要手动 setup(脚本里 bash 部分让 Windows 同学走手动流程)

❌ **不适合**:
- 远程访问 / 多人共用(没做 auth,纯 localhost)
- 没装 vault-media MCP(先走 [[claudian-media-mcp-setup]] skill 装一次)
- 想绕开 vault-media 直接调火山 / Veo API(那不是本工具的范畴,本工具就是 MCP 的 GUI)

## 一键部署

**推荐(跨平台)** —— Python 3 stdlib,macOS / Linux 直接跑;Windows 用 WSL:

```bash
# 在 vault 根目录
python .claude/skills/video-studio-web/setup.py
# 选项:--force(备份旧装,绝不 rm -rf)  --dest /path(改部署位置)  --skip-npm-install(只拷不装)
```

`setup.sh` 现在是 thin wrapper,底层 `exec python setup.py`,与 setup.py 完全等价:

```bash
bash .claude/skills/video-studio-web/setup.sh
```

按 vault [[CLAUDE.md]] §5.x 跨平台脚本基线,团队共享安装器只走 Python/Node;mac 同学需要把 `python` 指向 Python 3(或自己 `alias python=python3`)。

脚本会做:
1. 检测 `node ≥ 20` + `npm`
2. 检测 vault 根目录(从 `$PWD/CLAUDE.md` 推)
3. 检测 `<vault>/.claude/mcp.json` 里有 `vault-media` 条目(warn-only,即使没有也继续)
4. 把 `source/` 拷到 `~/work/video-studio/`(已存在则报错,加 `--force` 强删)
5. 自动检测你在 `20_Members/` 下的目录名(用 git user.name 猜,不行就问)
6. 写 `.env.local`(VAULT_ROOT + STUDIO_USER)
7. `npm install`(约 1-2 分钟)
8. 打印怎么启动

启动:

```bash
cd ~/work/video-studio
npm run dev          # → http://localhost:3020
```

## 主要功能

| 功能 | 说明 |
|---|---|
| **5 个 tab** | 文生视频(Seedance) / 图生视频(Seedance) / Veo 8s / 文生图(GPT-image-2) / **✂️ 合成拼接(系统 ffmpeg)** |
| **镜头语言 pills** | 一键加 `dolly in / pan left / handheld / golden hour / 35mm` 等 token |
| **角色卡** | 一次定义角色描述 + 参考图,后续生成自动拼进 prompt(LTX Studio 范式) |
| **乐观占位** | 点开始立即出 skeleton + 倒计时;后台 polling,完成填入缩略图 |
| **桌面通知** | 完成时浏览器原生 Notification,不用盯着 tab |
| **画廊** | 全部生成历史落 `20_Members/{你}/.video-studio/gallery.jsonl`,可筛选图/视频 |
| **复制内联** | 一键 copy `![](URL)` 或 `<video controls src=URL>` 直接粘进笔记 |
| **图 → 视频** | 出完图直接点"→ 用作参考图",自动切 tab + 压缩载入 |
| **登记表自动写入** | 按 vault CLAUDE.md §媒体工作流,默认追加到 `图片URL.md`/`视频URL.md` |
| **✂️ 合成拼接** | 选画廊里 2-30 段视频,顺序排列(▲▼ 重排),系统 ffmpeg concat 出一个 mp4 落 `~/work/video-studio/public/composed/`,本机播放 |

### 关于合成拼接(剪辑维度的雏形)

借 [Auto-Editor](https://github.com/WyattBlue/auto-editor) 的"系统 ffmpeg 而非 WASM"思路:浏览器 ffmpeg.wasm 慢 10-20×,且要 COOP/COEP 头;系统 ffmpeg 是 native 硬件解编,性能压倒性。代价:用户得先装一次 ffmpeg。

- 后端在 `lib/compose.ts` 探活,本机有 ffmpeg 就走;没有 → UI 显示三平台安装命令(brew/apt/winget),不阻塞主功能
- 默认 `-c copy`(秒拼,不重编码);失败自动回退到 libx264 veryfast crf 23(慢但兼容)
- **可循环拼接**:`/composed/foo.mp4` 也能作为输入(自动 copyFile,跳过 fetch)
- 拼接产物 URL 是相对路径(`/composed/<id>.mp4`),**只能本机播放**;想分享给团队需另外上传到 COS / 任意图床

## 工作原理(给好奇的人)

浏览器永远不直接访问 vault-media。所有 MCP 调用经 Next.js API route 代理:

```
浏览器 (Studio.tsx)
  │ fetch /api/generate {tool, prompt, params, image_base64?}
  ▼
Next.js (route.ts)
  │ 1. 创建 task_id,立即返回给浏览器
  │ 2. 后台 async fn:callMcpTool(tool, args)
  ▼
vault-media MCP HTTP (mcp.swgn100k.com)
  │ Seedance 2.0 / Veo 3.1 / GPT-image-2
  │ 30-180s 后返回 COS 公读 URL
  ▼
Next.js update tasks Map
浏览器轮询 /api/tasks/[id] 每 2s 一次
拿到 url 后更新 UI + 写入 gallery.jsonl + (可选)追加 视频URL.md
```

**乐观队列的意义**:HTTP 调用 vault-media 真的会 block 30-180s。如果让浏览器直接 await,任何 HMR / 刷新 / 网络抖都会丢掉结果。task model + polling 把"长时同步"模拟成"短时异步 + 状态查询",体验稳得多。

## 自定义 brand(可选)

部署后,改 `~/work/video-studio/.env.local` 加:

```bash
NEXT_PUBLIC_TITLE=我的视频工作室
```

然后 `Ctrl+C` 重启 `npm run dev` 生效(`NEXT_PUBLIC_*` 是启动时静态注入)。

## 几个坑 & 工程笔记

| 现象 | 原因 | 处理 |
|---|---|---|
| MCP 不通 / health 报红 | `.claude/mcp.json` 没有 vault-media,或 token 失效 | 跑 [[claudian-media-mcp-setup]] 重装一次,或问 marx 续 token |
| 图生视频上传后报压缩失败 | 浏览器 canvas 跨域(CORS)拒绝读 | 用本地文件上传代替 URL,或让源图所在域允许 cross-origin |
| Seedance 视频卡 >5 分钟 | 上游火山方舟队列拥堵 | 等;或点"停止"取消,换个时间 |
| 桌面通知不弹 | 没授权 / 系统勿扰 | 浏览器地址栏 → 网站设置 → 允许通知 |
| 角色卡没保存 | `STUDIO_USER` 没设 | 改 `.env.local` 加 `STUDIO_USER=<你 20_Members 下的目录名>` 重启 |
| 跑完发现 `视频URL.md` 没追加 | "登记到 .md" toggle 关掉了,或 attachments/ 目录权限不对 | 表单底下勾上;或手动 `mkdir 20_Members/你/attachments/` |
| Next.js 编译报 .next 权限 | macOS 偶发文件 watcher 问题 | 先停 dev server(Ctrl+C),再 `rm -rf .next` 清缓存,然后 `npm run dev`。⚠️ 这是 destructive 操作,只在 HMR 真的卡死时用 |
| 浏览器看不到新代码 | HMR 接不上 | `Cmd+Shift+R` 硬刷 |
| ✂️ 合成 tab 显示"⚠️ 需要安装 ffmpeg" | 本机没装 system ffmpeg | mac: `brew install ffmpeg` / linux: `sudo apt install ffmpeg` / windows: `winget install ffmpeg`,装完点 UI 上的"⟳ 重试检测"(后端会重新探 PATH + 常见路径,不用重启 dev server) |
| 合成报"Failed to parse URL from /composed/..." | 旧版 bug(v0.1 已修):后端 fetch 接相对 URL 失败 | 升级 `lib/compose.ts` 到 v0.1+;关键 patch:`downloadTo()` 开头加 `if (url.startsWith("/"))` 走 copyFile |
| 拼接产物只能本机看 | URL 是相对路径,落 `~/work/video-studio/public/composed/` | 想跨设备分享请手动上传到 COS / 图床(本工具不做云上传) |

## 升级 / 重新部署

```bash
# 推荐:--force 把旧装备份成 ~/work/video-studio.backup-<时间戳>,绝不 rm -rf
python .claude/skills/video-studio-web/setup.py --force
# 等价:bash .claude/skills/video-studio-web/setup.sh --force
```

`20_Members/你/.video-studio/` 下的画廊和角色卡不会被 setup 动(它们在 vault 里,不在 `~/work/`)。

> 想拿单文件更新而不重 setup:
> ```bash
> cp .claude/skills/video-studio-web/source/app/components/Studio.tsx \
>    ~/work/video-studio/app/components/Studio.tsx
> ```
> HMR 通常会自动捕获;没生效就 `Cmd+Shift+R`。

## 与其它 skill 的关系

| skill | 关系 |
|---|---|
| [[claudian-media-mcp-setup]] | **上游依赖**:负责把 vault-media MCP 装出来,本 skill 假设你已经装好 |
| [[transmodal-workstation]] | **姐妹站**:同样的"本机网页工具"档次,共享 warm minimal 视觉。transmodal 是通用聊天,本工具专做视频 |
| [[video-prompt-craft]] | **数据源**:本工具的"镜头语言 pills"和"风格 pills"是该 skill 的 token 库摘出来的可点版 |
| [[video-storyboard-helper]] | **正交配套**:本工具做单镜快速生成 + 画廊浏览;故事板分镜 / 笔记反写 走 Claudian + 该 skill。两者共享 characters.json / gallery.jsonl 数据 |
| vault CLAUDE.md §媒体工作流 | **硬性规则源**:本工具内联格式、登记表追加、模型标注全部按它来 |

## 谁可以改 / 谁可以提 PR

- skill 本体(`.claude/skills/video-studio-web/`):按 vault CLAUDE.md §治理类改动 —— AI 起草,人 review,人 merge
- 你自己的本机实例(`~/work/video-studio/`):随便改,改坏了重跑 setup.sh

## 跨平台

按 vault CLAUDE.md §5.x 跨平台基线:

- ✅ Web app 本身是 Next.js,三平台跑得动
- ✅ **`setup.py`(推荐)**:Python 3 stdlib,跨平台 mac/Linux/Windows 一行 `python3 setup.py`
- ⚠️ `setup.sh` 现在是 thin wrapper(`exec python setup.py`),保留仅为兼容旧文档
- ⚠️ **合成拼接需要系统 ffmpeg**(可选依赖,不影响其他 4 个 tab):
  - mac: `brew install ffmpeg`
  - linux: `sudo apt install ffmpeg`
  - windows: `winget install ffmpeg`
  - 没装时 UI 直接显示安装命令 + "⟳ 重试检测" 按钮,装完点一下即可,不用重启 dev server
- ~~v0.2 计划:出一份 `setup.py`(Python 跨平台版)替代 bash~~ —— **已交付**,见上方

## 更新日志

- v0.1.2 (2026-05-30) — ESLint: 迁移到 flat-config-only,移除 FlatCompat 循环 JSON bug 源。
- v0.1.1 (2026-05-30) — `setup.sh` 退为 thin wrapper(`exec python setup.py`);`setup.py --force` 改为备份(`~/work/video-studio.backup-<ts>`)而非 `rm -rf`;文档命令统一 `python`(去 `python3` 硬编码,符合 §5.x);`.next` 清缓存说明加 destructive 注释。
- v0.1 (2026-05-28) — 首版起草。

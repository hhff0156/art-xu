---
name: poster-studio-web
description: Deploy a local web app (Next.js, http://localhost:3010) for generating cinematic movie / TV / story posters via vault-media MCP. Form-based UI for logline + genre × director picker + typography + aspect ratio → calls GPT-image-2 → renders preview → "pin to vault" writes URL into 图片URL.md. Supports one-brief-four-deliverables (2:3 / 16:9 / 1:1 / 9:16) and motion posters via Seedance image_to_video with 5 named presets. Use this skill WHEN the user wants a GUI for poster generation (not a chat conversation), wants to share a tool with non-prompt-engineer teammates (美术 / 制片 / 编剧), or says "搭一个海报工具 / 网页版海报 / poster studio / 浏览器里出海报 / 海报 GUI / poster maker web app / 装个海报站 / 用网页生成海报". 不适用:服务器/远程部署(本 skill 只为单机 localhost);视频内容生成(用 video-studio);通用聊天(用 transmodal-workstation)。Platform:macOS / Linux(Windows 同学走手动步骤,setup.sh 是 bash)。
owner: marx
version: 0.1.2
license: MIT
cross-tool: false
---

# Poster Studio Web —— 本机网页版电影海报工作台

> 一个跑在 `localhost:3010` 的 Next.js 小站,把 [[../02-skill-A-movie-poster-maker]] 的 7 段式骨架 + 类型 × 导演 enum + 文字渲染规则 全部做成表单。后端直连 vault-media MCP HTTP,出图 / 出运动海报。
> 视觉:warm minimal(Mercury-design palette,与 transmodal / video-studio 同源)。

## 适用 / 不适用

✅ **适合用本 Skill**:
- 你已经装好 vault-media MCP(参考 `claudian-media-mcp-setup` skill,或 vault `.claude/mcp.json` 里有 `vault-media` 条目)
- 你想给团队成员(美术 / 制片 / 不熟 prompt 的同事)一个"无需学 prompt 工程"的海报工具
- 你要批量做海报(一稿四出、多个 IP、多种调性),命令行 / Claudian 对话方式太慢
- macOS / Linux 都行(只测过 macOS,Linux 应该可以)

❌ **不适合**:
- 远程访问 / 多人共用(没做 auth,纯 localhost 单机)
- 没装过 vault-media MCP(先按 `claudian-media-mcp-setup` 装,确认 `.claude/mcp.json` 里有 `vault-media` 条目再来)
- 想做视频内容(去 `video-studio`,本 skill 只做海报 + 运动海报)
- 想做通用对话(去 `transmodal-workstation`)
- Windows 直接 setup.sh —— 见下方"Windows 用户备选路径"

## 一键部署

```bash
# 在 vault 根目录
bash .claude/skills/poster-studio-web/setup.sh
# 等价跨平台入口(setup.sh 是 thin wrapper,底层调用 setup.py;Windows 用户请用 WSL)
python .claude/skills/poster-studio-web/setup.py
```

> 媒体生成由 vault-media MCP 执行(GPT-image-2 / Seedance),本 skill 只负责
> prompt 拼装、UI 编排、URL 登记、本机预览。**不在本进程内调用模型 API。**

脚本会做:
1. 检测 `node >= 20`,`npm`,vault `.claude/mcp.json` 里有 `vault-media` 条目
2. 用 vault 根目录作为 `VAULT_ROOT`(从 cwd 推)
3. 自动识别 `20_Members/{你}/` —— 优先 git config user.name,识别不到就交互问
4. 把 `source/` 拷到 `~/work/poster-studio/`(已存在则报错让你手动决定,加 `--force` 才删)
5. 写 `.env.local`(`VAULT_ROOT` + `STUDIO_USER`)
6. `npm install`(约 1-2 分钟)
7. 打印怎么启动 + 怎么进浏览器

启动:

```bash
cd ~/work/poster-studio
npm run dev          # → http://localhost:3010
```

第一次打开浏览器:

- 顶部 health pill 应该绿色 `vault-media · 5 工具 · @{用户}`
- 红色 = MCP 不通,检查 `.claude/mcp.json`(看 `claudian-media-mcp-setup` skill)

## Windows 用户备选路径

```powershell
# setup.sh 是 bash,Windows 不直接跑。手动:
cd <vault>\.claude\skills\poster-studio-web\source     # 或 Drafts 路径
copy . %USERPROFILE%\work\poster-studio /E
cd %USERPROFILE%\work\poster-studio
echo VAULT_ROOT=<vault 绝对路径> > .env.local
echo STUDIO_USER=<你的 20_Members 文件夹名> >> .env.local
npm install
npm run dev
```

## 自定义 brand(可选)

部署后改 `~/work/poster-studio/.env.local`:

```bash
NEXT_PUBLIC_TITLE=老张海报工作台
NEXT_PUBLIC_VAULT_NAME=Obsidian Vault
```

`Ctrl+C` 重启 `npm run dev` 生效。

## 功能 tour

### Tab 1:单稿生成

主界面。表单从上到下:

1. **故事标题 / 主标题文本**(渲染进图的)
2. **logline** —— 一句话(中文 OK,后端会翻成英文喂模型)
3. **类型 × 导演锚 picker** —— 两个下拉,有联动建议(选了"古装-武侠"会高亮"徐克 / 张艺谋"作为推荐导演锚)
4. **关键道具 / 物体崇拜对象** —— 一句话写出主角手里 / 旁边那个让人记住故事的物件
5. **字体 / 标题位置** —— 字体风格下拉 + 位置(bottom-center / top-third / left-vertical 等)
6. **比例** —— 1:1 / 2:3 / 16:9 / 9:16(选一个,默认 2:3)
7. **质量** —— high(默认) / medium / low
8. **预览 prompt** 按钮 —— 实时显示 7 段式展开,出图前可以校对
9. **生成海报** 按钮 —— 调 MCP,占位卡 → 完成

### Tab 2:一稿四出

同 Tab 1 的表单,但忽略"比例",一键串行生成 4 张(2:3 / 16:9 / 1:1 / 9:16)。后台**最多并发 2**(防 apiyi 429)。4 张同时占位 → 完成后一并显示。

### Tab 3:运动海报

从画廊选一张图(或粘贴 COS URL)→ 选 5 个预设之一(静止呼吸 / 轻推近 / 烟雾粒子 / 光斑游移 / 镜头拉远) → 一键生成 5s mp4。

- 后端自动 fetch 源图 → Pillow 压缩到 longest 640 / JPEG q=60 → base64 → 调 `image_to_video`
- 大约 30-180s 等待,占位卡 + "已等 N 秒"
- 完成后 `<video controls poster="源图" src="新视频">` 内联
- 一键 "📌 钉到视频URL.md"

### 左侧 sidebar:画廊

- 默认显示 20_Members/{你}/.poster-studio/gallery.jsonl 全部,时间倒序
- 按 IP / 类型 / 比例 筛选(顶部 pill 切换)
- 每项可以:点开 → Lightbox 看大图;点 "📌 钉" → 追加进 `图片URL.md`;点 "→ 用作运动海报源" → 跳 Tab 3 并预填

### 右上 Vault Styles 抽屉(v0.2)

扫 vault 找所有 `视觉风格.md`,列出来。点一条 → 后端 POST `/api/styles?path=...` 读文件 → 抽取字段(导演锚 / 色温 / 物体崇拜) → 填回表单。

## 工作原理(给好奇的人)

```
Browser → POST /api/generate → Next.js spawns task → MCP HTTP → COS URL
   ↓                                                        ↓
   ← 200 {task_id}                                          ↓
   ↓                                                        ↓
   GET /api/tasks/[id]    polled every 2s    ←──────────────┘
   ← {status, url?}
```

后端架构:

```
lib/
├── config.ts          # 从 vault .claude/mcp.json 读 MCP 凭据
├── vault-media.ts     # MCP HTTP client(SSE 解析 / session-id)
├── tasks.ts           # In-memory task store(queued / running / done / error)
├── vault.ts           # gallery.jsonl + 图片URL.md / 视频URL.md 写盘
└── poster-prompt.ts   # ★ 本 skill 核心 —— 7 段式 builder + 类型 × 导演表 + 字体规则

app/api/
├── health/            # GET 探活 + 返回工具列表 + studioUser
├── generate/          # POST 启动任务,返回 task_id;后台 fire-and-forget 调 MCP
├── tasks/[id]/        # GET 轮询任务状态
├── gallery/           # GET 读 gallery.jsonl + POST 删除 / 隐藏
├── styles/            # GET 扫 vault 找 视觉风格.md;POST 抽取字段
└── promote/           # POST "钉到登记表":写 图片URL.md / 视频URL.md

app/components/
├── TopBar.tsx         # 标题 + health pill
├── Studio.tsx         # 主容器,管理 tab 状态 + 表单状态 + 任务列表
├── PosterForm.tsx     # 表单(8 个字段)
├── GenrePicker.tsx    # 类型 × 导演 联动 picker
├── PromptPreview.tsx  # 7 段式展开 + 总 token 数
├── ResultGrid.tsx     # 结果卡片网格
├── MediaCard.tsx      # 单张图卡(running / done / error)
├── MediaLightbox.tsx  # 全屏查看
└── GalleryDrawer.tsx  # 左侧画廊抽屉
```

## 几个坑 & 工程笔记

| 现象 | 原因 | 处理 |
|---|---|---|
| 浏览器看不到新代码 | Next dev HMR 接不上 | `Cmd+Shift+R` 硬刷 |
| Health pill 红 `MCP 不通` | `.claude/mcp.json` 没 `vault-media` 条目 / token 失效 | 检查 vault 根 `.claude/mcp.json`;参考 `claudian-media-mcp-setup` skill |
| 一稿四出有 1-2 张 429 失败 | apiyi 上游 rate-limit | UI 上点单张 "重试"(只 retry 失败那张) |
| image_to_video 等很久(>3min) | Seedance 异步排队 | 等;5 min 还没回 → 任务 abort 重来 |
| image_to_video 失败 `InputImageSensitiveContentDetected.PrivacyInformation` | Seedance 拒绝生成"含真人脸"的视频(上游策略) | 用风景 / 背影 / 剪影 / 动画风源图。详见 [[../02-skill-A-movie-poster-maker/references/motion-poster-presets#已知上游限制]] |
| 中文标题渲染成乱码 | GPT-image-2 中文识别有限 | 标题 ≤4 字最稳;加 Latin 副标做 anchor;接受少量错字,后期 PS |
| 生成的图比例不对 | GPT-image-2 不支持任意 aspect | 用 `1024×1024` / `1024×1536` / `1536×1024` 最稳 |
| 上传源图 > 1MB 失败 | nginx 413 | 后端已自动用 sharp(Node.js)压缩到 longest 640 |

## 升级 / 重新部署

```bash
# 推荐:--force 会把旧装备份成 ~/work/poster-studio.backup-<时间戳>,绝不 rm -rf
bash .claude/skills/poster-studio-web/setup.sh --force
# 等价:python .claude/skills/poster-studio-web/setup.py --force
```

`localStorage` 里的设置不会被 setup 动(那在浏览器里)。
要清画廊:`rm 20_Members/{你}/.poster-studio/gallery.jsonl`(或在 UI 上点 "清空画廊")。

> 单文件 cp 升级:
> ```bash
> cp .claude/skills/poster-studio-web/source/app/components/Studio.tsx \
>    ~/work/poster-studio/app/components/Studio.tsx
> ```

## 谁可以改 / 谁可以提 PR

- skill 本体(`.claude/skills/poster-studio-web/`)按 vault `CLAUDE.md §"治理类改动"` —— AI 起草,人 review,人 merge
- 你自己的本机实例(`~/work/poster-studio/`)随便改,改坏了 setup 重来
- 本 skill 已落盘到 `.claude/skills/poster-studio-web/`(2026-05-28,团队共享,git pull 后自动加载)

## 相关

- [[../02-skill-A-movie-poster-maker]] —— 本套件的 Markdown skill 件,本 web app 把它的 references 做成 UI
- [[../00-总体设计]] —— 套件全貌
- `transmodal-workstation` —— 网页版 Claude(通用聊天),本 skill 借用其 Mercury-design palette
- `video-studio-双件套` —— 同套路的 video 工坊(同一日设计),共享 `lib/vault-media.ts` 思路
- `claudian-media-mcp-setup` —— 上游 MCP 部署指南
- vault `CLAUDE.md` §媒体工作流 —— 媒体生成的硬性规则

## 历史 / 来源

| 日期 | 改动 | 操作人 |
|---|---|---|
| 2026-05-28 | v0.1 首版起草(完整 source/ + setup.sh) | marx(AI 起草) |
| 2026-05-30 | v0.1.1 跨平台 setup.py(`setup.sh` 退为 thin wrapper) + `--force` 改备份不删除 + 端口/文档跨平台基线对齐(CLAUDE.md §5.x) | marx |
| 2026-05-30 | v0.1.2 TS: Studio.tsx t.kind → taskKind(t) (poster only); ESLint: 迁移到 flat-config-only,移除 FlatCompat 循环 JSON bug 源 | marx |

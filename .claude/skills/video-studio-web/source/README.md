# Video Studio · 本机网页版视频生成应用

一个本机 `localhost` Next.js 小站,直接调 vault-media MCP HTTP,用 GUI 跑 Seedance 2.0 / Veo 3.1 / GPT-image-2 出图出视频。

## 五个 tab

| Tab | 工具 | 模型 | 说明 |
|---|---|---|---|
| 文生视频 | `text_to_video` | Seedance 2.0 | 灵活时长 4-15s、480/720/1080p、6 种比例 |
| 图生视频 | `image_to_video` | Seedance 2.0 | 上传 / URL → 自动压缩 + base64,客户端干完 |
| Veo 8s | `veo_text_to_video` | Veo 3.1 | 固定 8s,带强同步音轨,Fast 档省钱 |
| 文生图 | `generate_image` | GPT-image-2 | 出图,直接 → 用作图生视频参考图 |
| ✂️ 合成拼接 | `compose` | 系统 ffmpeg | 选画廊里 2-30 段视频,顺序拼成一段 mp4 落 `~/work/video-studio/public/composed/`,本机播放 |

## 一键开跑

```bash
# 1. 进项目根:
cd ~/work/video-studio

# 2. 装依赖:
npm install

# 3. 写 .env.local(setup.sh 帮你写好;手动改路径即可):
cp .env.local.example .env.local
# 然后改 VAULT_ROOT + STUDIO_USER

# 4. 跑:
npm run dev          # → http://localhost:3000
```

## 必填环境变量

| 变量 | 说明 |
|---|---|
| `VAULT_ROOT` | 你的 Obsidian vault 绝对路径(用来读 `.claude/mcp.json` 的 token) |
| `STUDIO_USER` | 你在 `20_Members/` 下的目录名(画廊 / 角色卡落盘到这里) |

可选:`MCP_URL` / `MCP_AUTH` 直接 override 凭据(否则自动从 `<VAULT_ROOT>/.claude/mcp.json` 解析)。

## 数据落在哪

```
20_Members/{你}/.video-studio/
├── characters.json          # 角色卡列表
└── gallery.jsonl            # 每行一条生成记录

20_Members/{你}/attachments/
├── 图片URL.md               # 按 vault CLAUDE.md §媒体工作流约定
└── 视频URL.md
```

`.video-studio/` 已在 vault 仓库根 `.gitignore` 里(沿用 `.workstation/` 同模式),纯本机 runtime,不污染 git。

## UI 行为

- **等待**:不显示假百分比;显示「已等 42s · 平均 75s」
- **乐观占位**:点开始后立即出现 skeleton 卡片,任务后台跑,完成后填入
- **桌面通知**:首次点开始时会请求权限,完成时弹通知(浏览器在后台也通)
- **复制内联**:画廊每张图/视频右下"复制内联",拷的是 `![](URL)` 或 `<video controls src=URL>`
- **图 → 视频**:任意已生成图片右下"→ 用作参考图",自动切到图生视频 tab + 把图压缩载入
- **角色卡**:右侧面板新建一次,后续生成在勾选时自动把描述拼进英文 prompt

## 凭据安全

- vault-media token 从 `.claude/mcp.json` 读,**全程驻留 Node 进程内存**
- 浏览器永远拿不到 token(所有 MCP 调用都经 `/api/*` Next 路由代理)
- `.env.local` 在 `.gitignore`,但仍只放路径,不放 token —— token 留在 vault 的 mcp.json(已 .gitignore)

## 已知限制 / v0.2 路线

- ❌ 故事板模式(用 Claudian + `video-storyboard-helper` skill 跑)
- ❌ 多镜拼接成单片(用任何剪辑软件)
- ❌ 真实进度百分比(后端给不出,这是 anti-pattern)
- ❌ 多用户 / 远程访问(localhost 单人)

## 相关 skill

- [[video-prompt-craft]] — 教 Claude 写好视频 prompt 的工程手册
- [[video-storyboard-helper]] — 故事板分镜 / 批量任务管理 / 反写笔记
- [[claudian-media-mcp-setup]] — vault-media MCP 部署(本 web app 假设你已装好)
- [[transmodal-workstation]] — 通用版聊天工作台(本工具的"姐妹站")

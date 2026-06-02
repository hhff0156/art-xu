---
type: workstation-guide
owner: tanwy
created: 2026-06-02
status: active
tags: [workstation, transmodal, hr]
---

# HR Workstation 启动指南

> 部署位置：`C:\Users\Administrator\work\transmodal-workstation`
> 访问地址：<http://localhost:3000>
> 主题：HR Workstation（人事板块专用工作台）

## 一行启动

打开**任意 PowerShell 或 Git Bash 终端**，跑：

```powershell
cd C:\Users\Administrator\work\transmodal-workstation
npm run dev
```

看到 `✓ Ready in ...ms` 就成功，浏览器打开 <http://localhost:3000>。

> 关闭工作台：在那个终端按 `Ctrl + C`。终端窗口关了 = 工作台停了，下次要用再 `npm run dev` 一遍。
> 想常驻：让那个终端窗口一直开着（最小化也行），不要关。

## 一键启动脚本（可选）

如果嫌每次输命令烦，桌面新建一个 `HR-Workstation.bat`，内容：

```bat
@echo off
cd /d C:\Users\Administrator\work\transmodal-workstation
npm run dev
pause
```

双击就启动，按任意键关闭。

## 你现在能做什么

| 场景 | 怎么说 |
|---|---|
| 跟 Claude 聊天 | 直接输入框打字，跟 Obsidian 里 Claudian 一样 |
| 读 vault 文件 | "把 `20_Members/tanwy/README.md` 念给我" / "找一下所有人的 onboarding 记录" |
| 写草稿到自己区 | "在 `20_Members/tanwy/Drafts/` 起一份 onboarding checklist 模板" |
| 跨 tab 引用 | 打开新 tab `+ 新会话`，让 tab A 引用 tab B：`"看下 conv=xxxxxxxx 那段对话再回答"` |
| 多任务并行 | 同浏览器开 N 个 `+ 新会话`，各干各的 |

## 当前缺口（等 token 补）

❌ **生图 / 生视频**：现在喊"生张图"会失败——vault-media MCP 没接上。
✅ 等你拿到 `vmcp_` 开头的 token，把它告诉我，我帮你写进 `.claude/mcp.json`，重启工作台就有了。

详细说明见 [[README#个人偏好（给 Claudian 看）]] 和 vault `CLAUDE.md` 里的"图片/视频生成工作流"一节。

## 工作台 vs Obsidian 内 Claudian

| 维度 | Obsidian 内 Claudian | HR Workstation（本机网页） |
|---|---|---|
| 入口 | Obsidian 侧边栏 | 浏览器 `localhost:3000` |
| 窗口管理 | 只能贴在 Obsidian 里 | 浏览器窗口随便摆、多屏分屏都行 |
| 多会话 | 一个 panel 一个 | URL `#conv=xxx` 多 tab 并行 |
| 凭据 | 用 Claudian 自己的配置 | **共用**你 Claude Code 的 OAuth 登录，无需重配 |
| 读写 vault | ✅ | ✅（已配 `VAULT_ROOT`）|
| 生图/生视频 | 需 MCP 配置 | 需 MCP 配置（暂缺）|
| 适合场景 | 边写笔记边问 | 把 Claude "钉"在另一块屏，长期对话不影响 Obsidian |

## 工作台是怎么搭起来的（备查）

| 文件 | 作用 |
|---|---|
| `C:\Users\Administrator\work\transmodal-workstation\` | 工作台代码 + node_modules（**不在 vault 里**，不进 git）|
| `...\.env.local` | 个人配置（VAULT_ROOT / WORKSTATION_USER=tanwy / 标题）|
| vault 内 `.claude/skills/transmodal-workstation/` | skill 源代码（团队共享，进 git）|

## 帮其他同事装一个属于他自己的工作台（onboarding 话术）

人事板块经常要带新同事入职。**完整流程以 skill 自身的 SKILL.md 为准**（避免漂移）：

📖 **单一来源**：[[.claude/skills/transmodal-workstation/SKILL.md]]

让新同事在 Obsidian 的 Claudian 里说这一句即可触发整套部署：

> "搭一个我自己的工作台"

或 ta 自己开终端：

```bash
cd "$(your vault root)"
bash .claude/skills/transmodal-workstation/setup.sh
```

### tanwy onboarding 时额外要提的两件 SKILL.md 没覆盖的事

> SKILL.md 写明"Windows 没测过"。下面两条是 tanwy 2026-06-02 实装时踩出来的 Windows 适配补丁，ta 装完务必检查。

**Windows 同事专项补丁**（mac 同事跳过）：

1. **VAULT_ROOT 改原生 Windows 路径**：`setup.sh` 在 Git Bash 下推出来的是 `/c/Users/...`，会导致 Next.js spawn `claude.cmd` 时路径解析错。打开 `~/work/transmodal-workstation/.env.local`，把 `VAULT_ROOT=/c/...` 改成 `VAULT_ROOT=C:\...`
2. **CLAUDE_BIN 钉全路径**：在 `.env.local` 取消注释那行，填全路径
   ```
   CLAUDE_BIN=C:\Users\<用户>\AppData\Roaming\npm\claude.cmd
   ```
   不钉的话 backend 会显示 `claude CLI not found`

**通用 onboarding 提醒**（mac / Windows 都适用）：

- `vmcp_` token 才能用生图/生视频。token 找团队维护者要，**一人一把，绝不进 git**
- token 拿到后让 Claudian 帮 ta 写进 `.claude/mcp.json` 的 `vault-media` 段

## Windows 专用补丁（已写进 .env.local，记一下原因）

```
CLAUDE_BIN=C:\Users\Administrator\AppData\Roaming\npm\claude.cmd
```

**为什么需要**：Next.js 在 Windows 下 spawn 子进程时，PATH 不一定继承用户级 `%APPDATA%\npm`，导致它找不到 `claude`。直接钉死全路径最稳。

**症状**：header 显示 `backend: claude CLI not found` → 检查这行是否还在 `.env.local` 里。

## 排坑速查

| 现象 | 怎么办 |
|---|---|
| `npm run dev` 报 "port 3000 in use" | 之前那个还开着；找到原窗口 `Ctrl+C`，或换端口 `npm run dev -- -p 3001` |
| 浏览器一直转圈 / 看不到回复 | 终端窗口被关了；重开终端 `npm run dev` |
| Header 显示 "backend: unknown" | `claude` CLI 不在 PATH。Windows 下确认 `C:\Users\Administrator\AppData\Roaming\npm\claude.cmd` 还在 |
| 想换主题 / 标题 | 改 `.env.local` 的 `NEXT_PUBLIC_TITLE=...`，`Ctrl+C` 重启 |
| 改了 `.env.local` 没生效 | `NEXT_PUBLIC_*` 是启动时读的，必须重启 dev server |

## 升级 / 重装

vault 拉到新版 skill 后：

```powershell
# Git Bash 里
cd "C:/Users/Administrator/Documents/Obsidian Vault/company-brain"
bash .claude/skills/transmodal-workstation/setup.sh --force
```

`--force` 会清掉旧目录重装。`.env.local` 会被重写，记得提前备份你的自定义项。

---

**部署日期**：2026-06-02
**部署人**：Claudian（AI）
**下一步**：拿 `vmcp_` token → 补 `.claude/mcp.json` → 解锁生图/生视频

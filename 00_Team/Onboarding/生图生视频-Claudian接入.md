---
type: onboarding
tags:
  - team
  - 工具
  - claudian
  - 生图
  - 生视频
status: active
---

# 在 Claudian 接入「生图 / 生视频」(vault-media)

> 公司自建的 **生图（GPT-image-2）/ 生视频（Seedance 2.0）** 能力，已部署在公司服务器上。
> 你**不用装任何东西、不用申请 API Key**——只要 Claudian 能正常用，连上远程服务、填入你的专属令牌即可。
> API 密钥由公司在服务器统一保管，你看不到也不用管。

---

## 0. 前提

1. Claudian 已能正常对话（见 [[ONBOARDING]]）。
2. 找 **@marx** 要一个**你专属的访问令牌**（形如 `vmcp_xxxxxxxx`，每人一个）。⚠️ 别外传、别提交进 git。

---

## 1. 在 Claudian 添加远程 MCP 服务器

Claudian 设置 → **MCP 服务器** → 点 `+`，按下表填：

| 字段 | 填写 |
|---|---|
| Server name | `vault-media` |
| **Type** | **HTTP / Streamable HTTP**（**不是** Stdio）|
| **URL** | `https://mcp.swgn100k.com/mcp` |
| **鉴权头 / Header** | `Authorization: Bearer 你的令牌` |
| Enabled | 开 |
| Context-saving mode | 关（这样直接说话就能用，不必 @ 提及）|

> 如果界面里没有"请求头 / Header"输入框，改为编辑**本库**的 `.claude/mcp.json`。
> 完整模板与字段说明见 `00_Team/工具基线/mcp.example.json` 和 [[00_Team/工具基线/MCP-配置同步指南]]。
> 速查（mac/Linux/git-bash；Windows 看指南内分平台版本）：
>
> ```bash
> mkdir -p .claude && cp 00_Team/工具基线/mcp.example.json .claude/mcp.json
> # 然后用编辑器把 <YOUR_VAULT_MEDIA_TOKEN> 换成 @marx 发给你的令牌
> ```

---

## 2. 重载 Obsidian

`Cmd/Ctrl + P` → 输入 `reload` → 选 **Reload app without saving**。

---

## 3. 直接用（说人话即可）

| 你说 | 结果 |
|---|---|
| `帮我生成一张极简风格的封面图` | 图片传腾讯云 COS，笔记里以 `![](COS_URL)` 内联显示，并登记到 `attachments/图片URL.md` |
| `生成一个 5 秒的产品短视频` | 视频传 COS，以 `<video controls src="COS_URL">` 内联嵌入，登记到 `attachments/视频URL.md` |
| `把我笔记里的 logo.png 背景改成白色` | 改图 |
| `把 cover.png 做成一个 5 秒动画` | 图生视频 |

> 媒体不落本地、不进 git：笔记只放一行 COS URL、从云端内联显示（详见 CLAUDE.md「图片 / 视频生成工作流」）。服务跑在公司服务器，偶发繁忙时生视频可能等 1–3 分钟，属正常。

---

## 4. 注意事项

- **令牌是你专属的：别提交进 git、别发群、别外传。** 本库已把 `.claude/mcp.json` 加入忽略，正常不会被提交；但仍请留意，不要把令牌写进任何会提交的笔记。详细令牌申领流程见 [[00_Team/工具基线/MCP-配置同步指南#三、token 怎么来]]。
- 令牌丢失 / 人员变动，找 **@marx** 重发或吊销（不影响其他人）。
- 服务跑在公司服务器，偶发繁忙时生视频可能要等 1–3 分钟，属正常。

---

## 相关
- [[00_Team/工具基线/MCP-配置同步指南]] — token 申领 + 升级流程
- `00_Team/工具基线/mcp.example.json` — 配置模板
- [[Claudian 常用指令]]
- [[ONBOARDING]]

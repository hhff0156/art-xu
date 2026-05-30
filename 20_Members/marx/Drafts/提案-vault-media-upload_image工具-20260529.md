---
tags: [提案, draft, 平台层, vault-media, 治理类]
status: draft
created: 2026-05-29
author: marx (via Claudian)
type: 平台层/治理类（团队共享 MCP 服务端）
placeholder_links: true
---

# 提案：给 vault-media MCP 增加 `upload_image` 直传工具

> ⚠️ 本文件仅为**草稿**。涉及团队共享 MCP 服务端 = 治理类改动，按 CLAUDE.md「决策/执行/起草三权分离」，Claudian **只起草，未触碰任何服务端代码**。落地由 maintainer review 后手动执行。

## 1. 背景与动机
- 现状：vault-media 只有 `generate_image` / `edit_image`，两者都**经 GPT-image-2 模型**再上 COS。要把图弄上 COS，**必须过一次模型**。
- 痛点：当我们用本地 Pillow 精确合成图（题画诗、字幕、信息图、水印、二维码……），文字/像素 100% 准确，但**没有任何工具能把这张"成品图"原样推上 COS**——`edit_image` 会让模型重画（破坏精确像素与中文文字），`generate_image` 是文生图。
- 结果：精确合成图只能落本地，逆「媒体只放 COS」硬规约，且无法接 `image_to_video`（图生视频需要 COS/可达源图）。
- 本次「芒种题画诗」正是被这一点卡住：Pillow 出的字准且美，却只能当本地文件。

## 2. 目标
加一个**不过模型、纯直传**的工具：

```
upload_image(image_base64: str, ext: str = "png") -> "![](<COS_URL>)"
```

解码 base64 → 按现有 `obsidian-media/img/{hash}.{ext}` 规则起名 → 上传 COS → 返回可内联 markdown。一次性补齐：**字准（本地合成）+ 公链 + 团队合规 + 可接动图**。

## 3. ⚠️ 重要前提：仓库源码与线上已漂移
- 仓库里的 `.claude/skills/claudian-media-mcp-setup/scripts/vault_media_mcp.py` 是**旧/本地版**：`generate_image(prompt, save_to, ...)`、`edit_image(image_path, ...)` 都**存本地、不传 COS**，签名也和线上不同。
- 线上（`mcp.swgn100k.com`）实际是**新版**：`generate_image(prompt, ...)`、`edit_image(image_base64, ...)`，**上传 COS 返回 `![](URL)`**（以实际工具 schema 为准）。
- 即：**线上的 COS 上传函数根本没进 git**。本提案的 `upload_image` 必须落在**线上服务端真正在维护的那份源码**里（请 maintainer 确认其位置），并顺手把仓库副本与线上对齐——否则下次有人照 git 改服务端会改到错的版本。

## 4. 参考实现（FastMCP 风格）
> 基于线上契约 + 仓库 FastMCP 结构推断。COS 上传请**复用线上已有的那个 helper**——它既然能让 `generate_image` 返回 COS URL，上传函数必然已存在，本工具只是把它直接暴露出来，别新写一套鉴权。

```python
import base64, hashlib

@mcp.tool()
def upload_image(image_base64: str, ext: str = "png") -> str:
    """把一张已经做好的图(base64)直接传到 COS,不经过任何模型。
    用于本地合成图(题画诗/字幕/信息图)上云。返回可内联的 ![](COS_URL)。"""
    raw = base64.b64decode(image_base64)
    if len(raw) > 8 * 1024 * 1024:
        raise ValueError("图片超过 8MB,请先压缩")
    ext = ext.lower().lstrip(".")
    if ext not in ("png", "jpg", "jpeg", "webp"):
        raise ValueError("仅支持 png/jpg/jpeg/webp")
    key = f"obsidian-media/img/{hashlib.md5(raw).hexdigest()[:24]}.{ext}"
    ctype = "image/jpeg" if ext == "jpg" else f"image/{ext}"
    url = _upload_to_cos(raw, key, content_type=ctype)   # ← 复用线上现成 COS helper
    return f"![]({url})"
```

要点：① 复用线上已有 COS 上传函数；② 文件名沿用 `img/{24hex}.{ext}`；③ 体积上限（与 nginx body 上限对齐，建议服务端 client_max_body_size 也放够）；④ 鉴权沿用同一 Bearer（`vmcp_` token）。

## 5. 客户端 / 工作流闭环（Claudian 侧，落地后）
1. Claudian 本地 Pillow 合成 → 得到 PNG。
2. 读图 → base64（>1MB 先压）→ 调 `upload_image` → 拿 COS URL。
3. 笔记里插 `![](COS_URL)`；登记进 `20_Members/{用户}/attachments/图片URL.md`（模型一栏标注：**本地合成 + upload_image 直传**，非 GPT-image-2 生成）。
4. 需要动图：直接拿该 COS URL 走 `image_to_video`。

→ 落地后，本次「芒种题画诗」即可从本地文件升级为合规 COS 资产。

## 6. 安全 / 风险
- 直传 = 任意图片上云：保留体积上限 + 类型白名单；鉴权不变。
- 纯新增工具，不改 `generate_image`/`edit_image` 行为，向后兼容。
- 部署：服务端加一处 + 重启；先 `health` 探活再用。

## 7. 待确认（给 maintainer）
1. 线上 vault-media 真实源码位置？（仓库副本已过期）
2. 线上 COS 上传 helper 的函数名/签名（以便 `upload_image` 直接复用）。
3. 是否同时把仓库 `vault_media_mcp.py` 与线上对齐（消除漂移）。

## 8. MCP 调用契约（参考，来自 video-studio 客户端）
- HTTP：`POST initialize` → 取响应头 `mcp-session-id` → `POST notifications/initialized` → `POST tools/call`（SSE 返回最终 message）。
- 鉴权：`Authorization: Bearer <vmcp_…>`。
- 返回：text content 内含 `![](https://trbucket-….myqcloud.com/obsidian-media/...)`。

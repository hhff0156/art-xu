---
type: draft
status: mvp-skeleton
created: 2026-05-30
owner: marx
related:
  - "[[CLAUDE.md]] §媒体工作流"
  - "[[平台层-MCP操作SOP]]"
  - "[[vault-media MCP]]"
---

# comfyui-mcp MVP — 本地 5+1 ComfyUI 集群接入 vault 的 MCP 服务

> 把 5×5060Ti 8GB + 1×3090 24GB 包装成一个**标准 MCP 服务**（FastMCP / Streamable HTTP），让 Claudian 用与 `vault-media` 同样的标准 MCP 方式调用；工具名统一带 `comfyui_` 前缀（`comfyui_generate_image` 等），与云端 `vault-media` 的 `generate_image` 区分、**不撞名**。

## 一、目录速览

```
comfyui-mcp-mvp/
├── README.md                       (本文)
├── server/                         (跑在 3090 核心机)
│   ├── comfyui_mcp.py              ← FastMCP（MCP Streamable HTTP）服务主入口
│   ├── worker_pool.py              ← 5+1 worker 负载均衡
│   ├── comfyui_client.py           ← 调 ComfyUI 原生 API
│   ├── cos_uploader.py             ← 上传到现有 trbucket COS
│   ├── workflow_builder.py         ← 动态构建 SDXL/FLUX 工作流 JSON
│   ├── config.example.yaml         ← 配置模板（worker IP、COS、auth token）
│   ├── requirements.txt
│   └── run.py                      ← uvicorn 启动器
├── workers/
│   ├── install_comfyui.py          ← 跨平台 ComfyUI 安装脚本
│   ├── required_custom_nodes.txt   ← 必装节点清单
│   └── start_worker_service.md     ← Windows / Linux service 启动指南
├── client/
│   └── mcp.json.snippet            ← 加进 .claude/mcp.json 的那段
├── templates/
│   ├── character_card.md           ← 角色卡 Obsidian 模板
│   ├── scene_card.md               ← 场景卡 Obsidian 模板
│   └── lora_metadata.md            ← LoRA 元数据卡
└── docs/
    ├── 部署指南.md                  ← 一步步从零到出第一张图
    └── 角色卡填写指南.md             ← Claudian 怎么读、字段含义
```

## 二、架构（一图回顾）

```
[ Mac · Obsidian + Claudian ]
        │
        │ HTTP MCP (Bearer auth, port 9000)
        │  ┌─────────────────────────────────────┐
        ▼  │ comfyui-mcp（3090 核心机 .50）        │
   ┌───────┴──────────────────────┐               │
   │ MCP 协议 + tool dispatcher    │               │
   │ Worker pool 调度              │               │
   │ COS 上传（复用 vault-media bucket）│           │
   └───┬───────────────────────────┘               │
       │                                            │
       │ ComfyUI HTTP API (port 8188)              │
       ▼                                            │
   ┌──────────┬──────────┬──────────┬─────────────┴─┐
   │ W1 .51   │ W2 .52   │ W3 .53   │ W4 .54  │ W5 .55  │
   │ 5060Ti   │ 5060Ti   │ 5060Ti   │ 5060Ti  │ 5060Ti  │
   │ SDXL池   │ SDXL池   │ +CN重活  │ +IPAdpt │ FLUX-Q4 │
   └──────────┴──────────┴──────────┴─────────┴─────────┘
   ┌──────────┐
   │ CORE .50 │ ← 3090 24GB：FLUX fp16 + LoRA 训练 + MCP server 同机
   └──────────┘
```

## 三、关键约定（vault 一侧）

### 3.1 接入 .claude/mcp.json

参 `client/mcp.json.snippet`，加一段 `"comfyui-mcp"` 块。LAN 阶段用内网 IP：

```json
"comfyui-mcp": {
  "type": "http",
  "url": "http://192.168.1.50:9000/mcp",
  "headers": { "Authorization": "Bearer vmcp_xxxxx" }
}
```

### 3.2 角色卡 / 场景卡放哪

按 [[CLAUDE.md]] PARA + IP 结构：

| 类型 | 路径 |
|---|---|
| 角色卡 | `1-项目 Projects/{IP}/{故事}/角色/{角色名}.md` |
| 场景卡 | `1-项目 Projects/{IP}/{故事}/场景/{场景名}.md` |
| LoRA 元数据 | `2-领域 Areas/{IP}-IP/制作资源/LoRA/{lora-name}.md` |

注意：路径在团队区，**新建必须按规则人工 review 后放入**。模板在 `templates/`。

### 3.3 谁负责把生成 URL 写进 vault

按你定的：**Claudian 在调用人的自由区写**，落点 `20_Members/{user}/attachments/图片URL.md`（同现有 vault-media 流程，append 一行）。**MCP 服务本身不碰 vault**。

### 3.4 调用流程（Claudian 视角）

1. 用户在 Obsidian 说"用林子瑶 + 邮局场景出 4 张"
2. Claudian 读 `角色/林子瑶.md` + `场景/邮局.md` → 提取 prompt / LoRA URL / ControlNet URL
3. Claudian 调 `comfyui_generate_image(prompt=..., lora_urls=[...], controlnet=[...], count=4)`
4. MCP 服务派任务 → worker 生成 → 上 COS → 返回 URL 数组
5. Claudian 内联到当前笔记 + append `20_Members/marx/attachments/图片URL.md`

**MCP 服务对 vault 是无状态的**，所有上下文由 Claudian 拼好后传入。传输层是标准 MCP Streamable HTTP（FastMCP 实现，含 `mcp-session-id` + SSE 分帧），因此 studio 的 `vault-media.ts` 客户端与 Claudian 自带的 MCP http client 都能直接调用——与 vault-media 走同一套 MCP 客户端路径。

## 四、最小可用清单

- [ ] **W1**：5+1 装好 ComfyUI（参 `workers/install_comfyui.py` + `required_custom_nodes.txt`）
- [ ] **W2**：核心机装好 MCP 服务（参 `docs/部署指南.md`）
- [ ] **W3**：配 `config.yaml` 填 worker IP / COS 凭据 / Bearer token
- [ ] **W4**：本地验证一次 `tools/call comfyui_generate_image`（真 MCP 需带 `Accept: text/event-stream` + 回传 `mcp-session-id`，见部署指南；或直接用 Claudian/studio 客户端跑）
- [ ] **W5**：把 `client/mcp.json.snippet` 合并进 marx 的 `.claude/mcp.json`，Claudian 端到端跑通
- [ ] **W6**：用 Mnemosyne 训第一个角色 LoRA PoC

## 五、与现有系统的边界

| 工具 | 责任 | 不做 |
|---|---|---|
| **comfyui-mcp** | 本地 SDXL/FLUX 推理 + LoRA 训练 + 上 COS | 不读 vault；不写 vault；不接 IM |
| **vault-media MCP** | 云端 GPT-image-2 / Seedance 2.0 | （保持现状）|
| **score-mcp** | 成稿打分 | （保持现状）|
| **Claudian** | 唯一与 vault 交互的角色：读角色卡/场景卡、拼参数、调 MCP、写 URL | 不直接调 ComfyUI |
| **Hermes** | 跨会话记忆、cron、长任务 | 不写 vault（含本 MCP 的产物）|

## 六、安全 / 权限

- **LAN-only**：MCP 端口 9000 不暴露公网。Worker ComfyUI 8188 也 LAN-only。
- **Bearer token**：MCP 入口校验 `Authorization: Bearer vmcp_*`，写在 `.claude/mcp.json`，**不进 git**。
- **COS 凭据**：只在核心机 `config.yaml`（`chmod 600`），**不进 git**。
- **LoRA 文件**：作为 IP 资产，COS 存 + 角色卡里指 URL；**生 LoRA 不进 git**（大文件）。

## 七、后续演进

| 阶段 | 触发条件 | 动作 |
|---|---|---|
| LAN | 现在 | 内网 IP 直连 |
| Tailscale Mesh | 有成员远程办公 | 装 Tailscale，URL 换 `100.x.x.x` |
| 公网 + 域名 | 多 IP 同时跑、对外协作 | 上 Cloudflare Tunnel + 域名 `comfy.swgn100k.com`，跟 mcp.swgn100k.com 同模式 |

---

> 本文件落在 `20_Members/marx/Drafts/`，按 [[CLAUDE.md]] §0 是 marx 自由区。
> 后续如要把模板（character_card.md / scene_card.md）合入团队 `1-项目`/`2-领域` 路径，须人工 review + Obsidian Move file，**不由 AI 直接落盘**。

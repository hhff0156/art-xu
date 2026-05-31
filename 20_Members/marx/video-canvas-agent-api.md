---
tags: [video-studio, agent-api, openclaw, canvas]
created: 2026-05-30
---

# 视频画布 · Agent API（LibTV 式）接入说明

把「跑整张节点工作流」开放成 HTTP 接口，让 **OpenClaw / cron / curl 不开浏览器**就能驱动 video-studio 出图出片。服务端 headless 跑、复用同一套 vault-media MCP + 画廊 + **每日 $100 预算闸**。

> 状态：✅ 已实测打通（2026-05-30，curl 一发跑出完整 Seedance 视频）。落在 `video-studio-web`，跑在本机 `localhost:3020`。

## 端点

| 方法 | 路径 | 作用 |
|---|---|---|
| `POST` | `/api/canvas/run` | 跑一张工作流图，返回各节点 COS URL |
| `GET` | `/api/budget` | 查今日花费 / 上限 / 余额 |

## 请求体（`/api/canvas/run`）

```jsonc
{
  "source": "openclaw",           // 任意标签，进预算台账
  "workflow": {
    "nodes": [
      {"id":"p1","variant":"prompt","prompt":"赛博朋克雨夜，霓虹倒映积水路面，35mm"},
      {"id":"img","variant":"t2i","params":{"size":"1536x1024"}},
      {"id":"vid","variant":"i2v","prompt":"缓慢推近，雨丝飘落","params":{"duration":5,"resolution":"720p","ratio":"16:9"}}
    ],
    "edges": [
      {"source":"p1","target":"img"},
      {"source":"img","target":"vid"}
    ]
  }
}
```

- `variant`：`prompt`（纯文本，顺边流向下游）· `t2i`（GPT-image-2）· `i2v`（Seedance：若上游连了图节点→图生视频，否则文生视频）· `veo`（Veo 3.1）。
- 图→视频自动桥接：上游图节点的 COS URL，由**服务端** fetch + sharp 压缩成 base64 喂给 Seedance（绕开浏览器 CORS）。

## 响应

```jsonc
{
  "ok": true,
  "ran": [ {"nodeId":"img","tool":"generate_image","kind":"image","url":"https://…png","costUsd":0.04},
           {"nodeId":"vid","tool":"image_to_video","kind":"video","url":"https://…mp4","costUsd":0.30} ],
  "results": [ /* 同上，含 model */ ],
  "stoppedReason": null,           // 预算超限 / 某节点失败时给原因，并返回已完成的部分
  "budget": {"date":"2026-05-30","capUsd":100,"spentUsd":0.34,"remainingUsd":99.66,"calls":[…]}
}
```

## 三种调用方式

**1. curl**
```bash
curl -s --max-time 380 -X POST http://localhost:3020/api/canvas/run \
  -H "Content-Type: application/json" -d @workflow.json
```

**2. Python 调用器**（跨平台，stdlib，见 `scripts/run_video_workflow.py`）
```bash
python 20_Members/marx/scripts/run_video_workflow.py --demo            # 内置示例
python 20_Members/marx/scripts/run_video_workflow.py my-workflow.json  # 自定义图
```

**3. OpenClaw**：让它 shell out 调上面的 Python，或直接 POST。把生成的 URL 写回笔记即可（内联：图 `![](url)`、视频 `<video controls src="url" width="640"></video>`）。

## 预算闸（$100/天）

- 每个付费节点生成**前**按 `lib/budget.ts` 估价检查；当天累计触顶即拒绝并返回 `stoppedReason`。
- 台账落 `20_Members/marx/.video-studio/budget/YYYY-MM-DD.json`（含每笔 tool / usd / source）。
- 改上限：`~/work/video-studio/.env.local` 的 `STUDIO_DAILY_BUDGET_USD`。
- ⚠️ 估价是**粗略常数**（`COST_USD`，图 $0.04 / Seedance $0.5×时长系数 / Veo $0.8），按真实 apiyi/火山方舟 账单校准更准。

## 安全边界

- 仅 `localhost`、**无鉴权**——只为单机 + 本人 OpenClaw 设计，**别暴露到公网**。
- 预算闸是软上限（并发提交可能略微越线，串行调用无虞）。
- canon / 治理文件本接口完全不碰；只调 MCP 出媒体 + 写自己的画廊/预算台账。

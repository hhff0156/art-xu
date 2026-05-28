---
type: platform-sop
tags: [平台层, MCP, vault-media, score-mcp, SOP]
aliases: [平台层-MCP操作SOP, MCP操作SOP]
created: 2026-05-28
---

# 平台层 · MCP 操作 SOP（vault-media / score-mcp 的直接 HTTP 调用）

> 本笔记从 `CLAUDE.md` 抽离（2026-05-28，保守压缩 + 抽离 SOP）。CLAUDE.md 只保留**硬性规则**，**完整操作步骤**放这里，被 CLAUDE.md 以 [[平台层-MCP操作SOP]] 引用。
> ⚠️ **跨平台待整改**：下列脚本仍含 bash / heredoc / `/tmp` 硬编码路径（见 CLAUDE.md §5.x 待整改项 ②），后续单独提案改成纯 Python/Node。Windows 同学暂不适用，等整改后再用。
> 优先级提醒：能直接调 MCP 工具（`mcp__vault-media__*` / `score_draft`）就直接调；下面的 HTTP 手搓步骤是**没有 MCP 工具加载时的 fallback / 参考**。

---

## 一、vault-media：生成图片，取 COS URL

凭据从各自 `.claude/mcp.json` 读，自动适配每个员工：

```bash
URL=$(python3 -c "import json;print(json.load(open('.claude/mcp.json'))['mcpServers']['vault-media']['url'])")
AUTH=$(python3 -c "import json;print(json.load(open('.claude/mcp.json'))['mcpServers']['vault-media']['headers']['Authorization'])")
SID=$(curl -sS -D - -o /dev/null -X POST "$URL" -H "Authorization: $AUTH" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"cli","version":"1"}}}' \
  | tr -d '\r' | awk -F': ' '/^mcp-session-id/{print $2}')
curl -sS -X POST "$URL" -H "Authorization: $AUTH" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" -H "mcp-session-id: $SID" \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}' >/dev/null
# 调 generate_image（size 1024x1024 最稳；偶发 400 / 限流就重试或回退 1024）
curl -sS -X POST "$URL" -H "Authorization: $AUTH" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" -H "mcp-session-id: $SID" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"generate_image","arguments":{"prompt":"<英文提示词>","size":"1536x1024"}}}' \
  -o /tmp/vm_resp.txt
# 从返回文本提取 COS 图片 URL
python3 - <<'PY'
import json,re
raw=open('/tmp/vm_resp.txt',encoding='utf-8',errors='replace').read()
msg=next(o for l in raw.splitlines() if l.startswith('data:') and l[5:].strip().startswith('{') for o in [json.loads(l[5:])] if o.get('id')==2)
txt=" ".join(c.get('text','') for c in msg['result']['content'] if c.get('type')=='text')
print(re.search(r'https?://\S+?\.(?:png|jpg|jpeg|webp)', txt).group(0))
PY
```

拿到 URL → 回复里 `![](URL)` 嵌入 + 追加进 `图片URL.md`。

---

## 二、vault-media：图生视频（image_to_video / text_to_video）

1. **参考图压缩**（避免 nginx 413，上限约 1MB；跨平台 Python 实现，需 `pip install Pillow`）：

   ```bash
   python -c "import sys,tempfile,pathlib; from PIL import Image, ImageOps; src=sys.argv[1]; im=ImageOps.exif_transpose(Image.open(src).convert('RGB')); im.thumbnail((640,640)); out=str(pathlib.Path(tempfile.gettempdir())/'vm_ref.jpg'); im.save(out,'JPEG',quality=60); print(out)" <源图>
   ```

   输出路径打印在 stdout（mac 通常是 `/tmp/vm_ref.jpg`，Windows 通常是 `%TEMP%\vm_ref.jpg`）；下游 base64 编码读这个路径即可。一张 1024² PNG（~1.8MB）压成最长边 640 的 JPEG 约 100KB。
   > 旧 mac-only 写法 `sips -s format jpeg -s formatOptions 60 -Z 640 <源图> --out /tmp/vm_ref.jpg` 已按 CLAUDE.md §5 第 7 条作废。

2. 视频同样返回 **COS 公读 URL**（`.mp4`）。用 `<video controls src="URL" width="640"></video>` 嵌入 + 追加进 `视频URL.md`；图生视频可用**源图当封面**：`<video controls poster="源图URL" src="视频URL">`。**`poster=` 的唯一合法来源是「本次 `image_to_video` 调用入参的那张源图 URL」**（即本会话上一步真正喂给视频生成的图）。跨会话引用旧视频、或拿不到当时的入参源图时，**一律不加 `poster=`**，让浏览器用 mp4 第一帧当封面——宁可没封面，也不要错封面。`text_to_video` 没有入参源图，**永远不加 `poster=`**。

```bash
# 前置：URL / AUTH / SID 握手同上
python3 - <<'PY'
import json,base64
b64=base64.b64encode(open('/tmp/vm_ref.jpg','rb').read()).decode()
json.dump({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"image_to_video",
  "arguments":{"image_base64":b64,"duration":5,"resolution":"480p","ratio":"16:9","prompt":"<运动提示词>"}}}, open('/tmp/vm_vreq.json','w'))
PY
curl -sS -X POST "$URL" -H "Authorization: $AUTH" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" -H "mcp-session-id: $SID" \
  --data-binary @/tmp/vm_vreq.json -o /tmp/vm_vresp.txt
python3 - <<'PY'
import json,re
raw=open('/tmp/vm_vresp.txt',encoding='utf-8',errors='replace').read()
txt=next(c['text'] for l in raw.splitlines() if l.startswith('data:') and l[5:].strip().startswith('{') for o in [json.loads(l[5:])] if o.get('id')==2 for c in o['result']['content'] if c.get('type')=='text')
print(re.search(r'https?://\S+?\.mp4', txt).group(0))
PY
```

参数：`duration` 默认 5；`resolution` `480p` / `720p`；`ratio` 默认 `16:9`，方图想保留全画面用 `1:1`。

---

## 三、score-mcp：成员一次性接入

在自己 `.claude/mcp.json` 加（token 用已有的 vault-media `vmcp_` 那把）：

```json
"score-mcp": {
  "type": "http",
  "url": "https://mcp.swgn100k.com/score",
  "headers": { "Authorization": "Bearer vmcp_你的token" }
}
```

---

## 四、score-mcp：调 score_draft

握手同 vault-media（initialize → notifications/initialized 取 `mcp-session-id`），端点换成 `https://mcp.swgn100k.com/score`。然后 `tools/call` 调 `score_draft`，`arguments` 传文本：

```
{ "name":"score_draft", "arguments":{
    "draft":"<小说稿全文>",
    "rubric":"<成稿打分-rubric-v1.md 全文>",
    "upstream":"<鱼骨图 + 写执 等上游全文>",
    "context":"<可选：作者品味-跨IP 等>",
    "memory":"<可选：scorer-{IP}.MEMORY.md 内容>",
    "story":"<故事名>", "version":"<第几稿>" } }
```

返回 `scorecards`（三份，每份含 `scores`/`reasons`/`composite`/`top3`/`summary`/`verdict`）。打分约 2 分钟（nginx 已设 600s 超时）。探活可先调 `health`。

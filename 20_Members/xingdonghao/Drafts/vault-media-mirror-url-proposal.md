---
tags: [proposal, vault-media, mcp, cos, governance]
created: 2026-05-29
author: xingdonghao
status: draft / pending owner review
target-owner: vault-media 的 owner（默认应为 marx，按 [[20_Members/marx/主题曲大师 README]] 推断）
target-server: mcp.swgn100k.com（vault-media v3.3.1）
related:
  - "[[CLAUDE]]"
  - "[[.claude/skills/jingle-master/SKILL]]"
---

# Proposal · 给 vault-media MCP 加 `mirror_url_to_cos` 工具

## 背景

`jingle-master` skill(草稿在 `20_Members/xingdonghao/Drafts/jingle-master/`)接 Suno MCP 出主题曲,实测产物是 `https://mcp.suno.cn/mcp/audio?t=<64hex>` 这类 **Suno 自家 CDN URL**——公开可访问,音频/mpeg,~4MB/首。

问题:这个 URL 的命脉**绑在生成者的 Suno 账户**上,账户被封 / key 轮换 / Suno 改 CDN 策略,链接就死。CLAUDE.md §媒体工作流明确规定图/视频都走团队 COS,音频应该对齐。

## 方案要点

给 `vault-media` 加**一个**通用工具 `mirror_url_to_cos`,把任意外链镜像到团队 COS。**不只服务 jingle-master**——未来任何 skill 出外链音视频(voiceover / 第三方生图 / 外站素材采集)都能复用。

复用 vault-media 已有的 COS 凭据,成员本机零新增配置。

## 工具 schema(建议)

```python
@mcp.tool()
def mirror_url_to_cos(
    url: str,                        # 必填：要镜像的源 URL
    key_prefix: str = "obsidian-media/mirror",  # 可选：COS 路径前缀
    filename: str | None = None,     # 可选：指定文件名（不含扩展名），缺省按 hash + Content-Type 推断
    max_size_mb: float = 50.0,       # 可选：上限，防误传大文件
) -> str:
    """
    把任意公开 URL 的文件镜像到团队 COS,返回 COS 公读 URL。
    用于让外部生成器(Suno / 第三方 TTS / 等)的产物对齐到团队媒体规则。
    """
```

返回与现有 `generate_image` 等工具一致:返回 Markdown 内联片段(根据 Content-Type 推断):
- `image/*` → `![](COS_URL)`
- `video/*` → `<video controls src="COS_URL"></video>`
- `audio/*` → `<audio controls src="COS_URL"></audio>`
- 其他 → 裸 COS URL

## handler 伪代码

```python
import hashlib, mimetypes, requests
from urllib.parse import urlparse

def mirror_url_to_cos(url, key_prefix="obsidian-media/mirror", filename=None, max_size_mb=50.0):
    # 1. HEAD 探测
    h = requests.head(url, allow_redirects=True, timeout=10)
    h.raise_for_status()
    ct = h.headers.get("Content-Type", "application/octet-stream").split(";")[0].strip()
    cl = int(h.headers.get("Content-Length", "0"))
    if cl > max_size_mb * 1024 * 1024:
        raise ValueError(f"file too large: {cl/1024/1024:.1f}MB > {max_size_mb}MB")

    # 2. 下载(流式)
    r = requests.get(url, stream=True, timeout=60)
    r.raise_for_status()
    data = r.content
    if len(data) > max_size_mb * 1024 * 1024:
        raise ValueError("file exceeded size limit during download")

    # 3. 命名
    ext = mimetypes.guess_extension(ct) or ".bin"
    if filename is None:
        filename = hashlib.sha256(data).hexdigest()[:16]
    key = f"{key_prefix}/{filename}{ext}"

    # 4. 上传 COS(复用现有 upload_to_cos helper)
    cos_url = upload_to_cos(key, data, content_type=ct)  # 已有 helper

    # 5. 按 Content-Type 包成 markdown
    if ct.startswith("image/"): return f"![]({cos_url})"
    if ct.startswith("video/"): return f'<video controls src="{cos_url}"></video>'
    if ct.startswith("audio/"): return f'<audio controls src="{cos_url}"></audio>'
    return cos_url
```

复用现有 `upload_to_cos`(`generate_image` 已经在用)。新增依赖:无(`requests` 应已在,`hashlib` / `mimetypes` 是标准库)。

## 测试用例

```python
# T1: 镜像一个 Suno 音频 URL
result = mirror_url_to_cos(
    url="https://mcp.suno.cn/mcp/audio?t=5ba71f45549ff96fdc2d902a2b482870a664c914d80b073ab110b279973ba2f0",
    key_prefix="obsidian-media/jingle-master/午餐",
    filename="v1-variant-a",
)
# 期望:返回形如 <audio controls src="https://trbucket-….cos.ap-shanghai.myqcloud.com/obsidian-media/jingle-master/午餐/v1-variant-a.mp3"></audio>
assert "trbucket" in result and "<audio" in result

# T2: 镜像图片(回归测,确认 Content-Type 分流没坏)
result = mirror_url_to_cos(url="https://example.com/test.png")
assert result.startswith("![](")

# T3: 超限拒绝
try:
    mirror_url_to_cos(url="<某 100MB 文件>", max_size_mb=10)
    assert False
except ValueError:
    pass

# T4: 404 / 非公开 URL 优雅失败
try:
    mirror_url_to_cos(url="https://example.com/404")
    assert False
except requests.HTTPError:
    pass
```

## 安全 / 滥用考虑

- **SSRF**:URL 必须是公网 HTTPS,拒绝 `localhost` / `127.0.0.1` / `10.*` / `172.16-31.*` / `192.168.*` / `169.254.*`。建议加 allowlist domain(`*.suno.cn` / `*.googleusercontent.com` / `*.tencentcos.cn` 等)或显式 blocklist 内网段
- **大小上限**默认 50MB,可配置
- **凭据隔离**:`mirror_url_to_cos` 跟 `generate_image` 共用 vault-media 的 Bearer token 鉴权,成员本机零新增 secret

## 部署影响

- vault-media 升 minor 版(v3.3.1 → v3.4.0)
- 不破坏现有工具(纯新增)
- 成员零操作(下次调用自动用上新工具,如果 skill 升级了的话)
- 若任何成员 mcp.json 用 `contextSaving: true` 模式,新工具会自动进 capabilities

## 上线后 jingle-master 的对应变更

```diff
# SKILL.md §3 第 6 步
- 2 首变体的 URL 都保留登记,不下载本地——Suno 自有 CDN,直接引用。
- 格式始终是 `https://mcp.suno.cn/mcp/audio?t=<64hex>`,Content-Type `audio/mpeg`。
+ 拿到 Suno URL 后,**立即调 vault-media `mirror_url_to_cos`** 镜像到团队 COS:
+   key_prefix = `obsidian-media/jingle-master/{项目名}`
+   filename = `v{N}-variant-{a|b}`
+ 用返回的 COS URL 代替 Suno URL,登记进 `音乐URL.md` 也用 COS URL。
+ Suno URL 作为 fallback 留在记录本的「原始链接」列(以防 COS 上传失败的回查)。
```

## 时间预估

- vault-media 加端点 + 单元测试:**~2 小时**(单人)
- 部署:**~10 分钟**(按 [[claudian-media-mcp-setup]] 现有流程)
- jingle-master skill 改动:**~30 分钟**(单点修改 SKILL.md + 加一个 RPC 调用片段)

## 不在本提案范围

- 反向迁移已有 Suno URL 到 COS(可手动)
- 删除源 URL 的内容(不删,镜像是冗余备份)
- vault-media 加用量统计(独立工程)

---

**review 等什么**:vault-media owner 确认(1) 工具签名是否符合现有风格 (2) `upload_to_cos` helper 是否真的存在/可复用 (3) 安全考虑是否足够 (4) 是否同意纳入 v3.4.0。

**owner OK 后**:owner 自己执行 server 端代码改动 + redeploy,完毕回我一声,我再改 jingle-master skill。

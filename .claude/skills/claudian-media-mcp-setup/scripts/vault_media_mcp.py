#!/usr/bin/env python
# vault_media_mcp.py
# 给 Claudian (Obsidian AI 插件) 接入「生图 + 生视频」的 MCP 服务器。
#   - 生图：GPT-image-2，经 apiyi (OpenAI 兼容代理)
#   - 生视频：Seedance 2.0，经火山方舟 (Volcano Ark)，异步接口
#
# 4 个工具：generate_image / edit_image / text_to_video / image_to_video
#
# 密钥从同目录下的 .env 读取（见 .env，由 env.example 复制而来），配置里不暴露密钥。
# 依赖：fastmcp httpx volcengine-python-sdk[ark] python-dotenv

import os
from pathlib import Path
import base64

# --- 跨平台修复 SSL 证书（macOS python.org 版常缺 CA，会导致 SSL 校验失败） ---
try:
    import certifi
    os.environ.setdefault("SSL_CERT_FILE", certifi.where())
    os.environ.setdefault("REQUESTS_CA_BUNDLE", certifi.where())
except Exception:
    if os.path.exists("/etc/ssl/cert.pem"):
        os.environ.setdefault("SSL_CERT_FILE", "/etc/ssl/cert.pem")

from dotenv import load_dotenv
# 优先读脚本同目录的 .env，其次 ~/scripts/.env
_here = Path(__file__).resolve().parent
for _p in (_here / ".env", Path.home() / "scripts" / ".env"):
    if _p.exists():
        load_dotenv(_p)
        break

import httpx
from fastmcp import FastMCP
from volcenginesdkarkruntime import Ark

mcp = FastMCP("vault-media")

# ---------- 配置（来自 .env） ----------
APIYI_KEY = os.environ["APIYI_API_KEY"]
APIYI_BASE = os.environ.get("APIYI_BASE_URL", "https://api.apiyi.com/v1").rstrip("/")
ARK_API_KEY = os.environ["ARK_API_KEY"]
VOLC_REGION = os.environ.get("VOLC_REGION", "cn-beijing")
VIDEO_MODEL = os.environ.get("VOLC_VIDEO_MODEL", "doubao-seedance-2-0-260128")
IMAGE_MODEL = os.environ.get("APIYI_IMAGE_MODEL", "gpt-image-2")

_ark = Ark(api_key=ARK_API_KEY, region=VOLC_REGION)


def _resolve(path: str) -> Path:
    """相对路径按当前工作目录(Claudian 会设为 vault 根)解析为绝对路径。"""
    p = Path(path).expanduser()
    return p if p.is_absolute() else Path.cwd() / p


def _download(url: str, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with httpx.Client(timeout=300, follow_redirects=True) as c:
        with c.stream("GET", url) as r:
            r.raise_for_status()
            with open(dest, "wb") as f:
                for chunk in r.iter_bytes():
                    f.write(chunk)
    return dest


# ───────── 生图：GPT-image-2 (apiyi) ─────────
@mcp.tool()
def generate_image(prompt: str, save_to: str, size: str = "1024x1024",
                   quality: str = "high", output_format: str = "png") -> str:
    """用 GPT-image-2 从文字生成图片并保存到 vault。
    prompt 图片描述；save_to 保存路径(vault 内相对或绝对)；
    size 1024x1024/1536x1024/2048x2048/3840x2160；quality auto/low/medium/high；
    output_format png/jpeg/webp。"""
    with httpx.Client(timeout=600) as c:
        r = c.post(f"{APIYI_BASE}/images/generations",
                   headers={"Authorization": f"Bearer {APIYI_KEY}"},
                   json={"model": IMAGE_MODEL, "prompt": prompt, "size": size,
                         "quality": quality, "output_format": output_format, "n": 1})
        r.raise_for_status()
        b64 = r.json()["data"][0]["b64_json"]
    dest = _resolve(save_to)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(base64.b64decode(b64))
    return f"✅ 图片已保存到：{dest}"


@mcp.tool()
def edit_image(image_path: str, prompt: str, save_to: str = "", size: str = "1024x1024",
               quality: str = "high", output_format: str = "png") -> str:
    """用 GPT-image-2 编辑已有图片（风格迁移/局部修改/背景替换/融合）。
    image_path 原图路径；prompt 编辑指令；save_to 留空则原名加 _edited。"""
    src = _resolve(image_path)
    with httpx.Client(timeout=600) as c:
        r = c.post(f"{APIYI_BASE}/images/edits",
                   headers={"Authorization": f"Bearer {APIYI_KEY}"},
                   files={"image[]": (src.name, src.read_bytes(), "image/png")},
                   data={"model": IMAGE_MODEL, "prompt": prompt, "size": size,
                         "quality": quality, "output_format": output_format})
        r.raise_for_status()
        b64 = r.json()["data"][0]["b64_json"]
    if not save_to:
        save_to = str(src.parent / f"{src.stem}_edited{src.suffix or '.png'}")
    dest = _resolve(save_to)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(base64.b64decode(b64))
    return f"✅ 编辑后图片已保存到：{dest}"


# ───────── 生视频：Seedance 2.0 (火山方舟，异步) ─────────
def _run_video(content, duration, resolution, ratio, save_video_to, save_link_to, label):
    import time
    task = _ark.content_generation.tasks.create(
        model=VIDEO_MODEL, content=content,
        resolution=resolution, ratio=ratio, duration=duration)
    tid = getattr(task, "id", None)
    final = None
    for _ in range(60):  # 最多 ~12 分钟
        t = _ark.content_generation.tasks.get(task_id=tid)
        if getattr(t, "status", None) in ("succeeded", "failed", "cancelled", "expired"):
            final = t
            break
        time.sleep(12)
    if final is None:
        return f"⏳ 任务 {tid} 轮询超时未完成"
    if getattr(final, "status", None) != "succeeded":
        return f"⚠️ 任务 {tid} 未成功：status={getattr(final,'status',None)} 详情={str(final)[:300]}"
    co = getattr(final, "content", None)
    url = getattr(co, "video_url", None) if co is not None else None
    msg = [f"✅ {label}成功（任务 {tid}）"]
    if save_video_to:
        msg.append(f"视频已下载到：{_download(url, _resolve(save_video_to))}")
    if save_link_to:
        note = _resolve(save_link_to)
        note.parent.mkdir(parents=True, exist_ok=True)
        with note.open("a", encoding="utf-8") as f:
            f.write(f"\n\n## {label}\n\n- **URL（24h 过期）**：{url}\n")
        msg.append(f"链接已写入：{note}")
    if not save_video_to and not save_link_to:
        msg.append(f"video_url（24h 过期，请尽快保存）：{url}")
    return "\n".join(msg)


@mcp.tool()
def text_to_video(prompt: str, save_video_to: str = "", save_link_to: str = "",
                  duration: int = 5, resolution: str = "720p", ratio: str = "16:9") -> str:
    """用 Seedance 2.0 文字生成视频(含原生音频，异步约30~180秒)。
    save_video_to 推荐填(URL 24h 过期，会下载 MP4 落盘)；duration 4~15；
    resolution 480p/720p/1080p；ratio 16:9/9:16/1:1/4:3/3:4/21:9。"""
    return _run_video([{"type": "text", "text": prompt}], duration, resolution, ratio,
                      save_video_to, save_link_to, "文生视频")


@mcp.tool()
def image_to_video(image_path: str, prompt: str = "", save_video_to: str = "",
                   save_link_to: str = "", duration: int = 5,
                   resolution: str = "720p", ratio: str = "16:9") -> str:
    """用 Seedance 2.0 把图片生成为视频(图生视频，异步)。
    image_path 参考图；prompt 可空(自动推断动作)；save_video_to 推荐填。"""
    src = _resolve(image_path)
    b64 = base64.b64encode(src.read_bytes()).decode()
    suffix = (src.suffix.lstrip(".") or "png").lower()
    content = [{"type": "image_url", "image_url": {"url": f"data:image/{suffix};base64,{b64}"}}]
    if prompt:
        content.insert(0, {"type": "text", "text": prompt})
    return _run_video(content, duration, resolution, ratio, save_video_to, save_link_to, "图生视频")


if __name__ == "__main__":
    mcp.run()

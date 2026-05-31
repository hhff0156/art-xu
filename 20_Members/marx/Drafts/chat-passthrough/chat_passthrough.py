#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
chat-passthrough · 让 CC(终端)直接驱动 GPT 的极简 chat 通道
(草稿 · 由 marx review 后部署到团队 CVM;CC 不代部署——共享服务器=治理)

目的:battle 全自动——CC 用 curl POST 一段 prompt,服务器用【服务器本机】的 apiyi key
调 gpt-5.5,返回纯文本。key 永不离开服务器(守 CLAUDE.md「apiyi key 只在服务器 .env」)。
成员侧只用已有的 vmcp_ token 鉴权,绝不在本机放 apiyi key。

设计(对齐 score_mcp.py 的既有模式):
- 无密钥内嵌:APIYI_API_KEY 从服务器 .env / 环境变量读(同 score-mcp / vault-media)。
- Bearer 鉴权:复用 vault-media 的 vmcp_ 白名单(逗号分隔放环境变量 CHAT_ALLOW_TOKENS)。
- 纯 stdlib(http.server + urllib),零新依赖,跨平台(符合 CLAUDE.md §5.x)。
- 部署:pm2 起在 127.0.0.1:<PORT>,nginx 反代到 https://mcp.swgn100k.com/chat(600s 超时)。

契约(CC 按此 curl):
  POST /chat
    Header: Authorization: Bearer <vmcp_token>
    Body:   {"prompt": "...", "model": "gpt-5.5"(可选), "max_tokens": 4000(可选)}
    200:    {"text": "<模型回复>", "model": "gpt-5.5"}
    4xx/5xx:{"error": "..."}
  GET /chat/health -> {"ok": true}
"""
import os
import json
import ssl
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent / ".env")
except Exception:
    pass

APIYI_KEY = os.environ.get("APIYI_API_KEY")
APIYI_BASE = os.environ.get("APIYI_BASE_URL", "https://api.apiyi.com/v1")
PORT = int(os.environ.get("CHAT_PASSTHROUGH_PORT", "8011"))
ALLOW = {t.strip() for t in os.environ.get("CHAT_ALLOW_TOKENS", "").split(",") if t.strip()}
DEFAULT_MODEL = os.environ.get("CHAT_DEFAULT_MODEL", "gpt-5.5")


def _ssl_ctx():
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


_CTX = _ssl_ctx()


def call_apiyi(model, prompt, max_tokens):
    body = json.dumps({
        "model": model, "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    req = urllib.request.Request(
        APIYI_BASE.rstrip("/") + "/chat/completions", data=body,
        headers={"Authorization": f"Bearer {APIYI_KEY}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300, context=_CTX) as r:
        d = json.loads(r.read().decode("utf-8"))
    return d["choices"][0]["message"]["content"]


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _auth_ok(self):
        h = self.headers.get("Authorization", "")
        tok = h[7:].strip() if h.startswith("Bearer ") else ""
        # 空白名单=不限(仅本机调试);生产务必设 CHAT_ALLOW_TOKENS
        return (not ALLOW) or (tok in ALLOW)

    def do_GET(self):
        if self.path.rstrip("/") == "/chat/health":
            return self._send(200, {"ok": True})
        self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path.rstrip("/") != "/chat":
            return self._send(404, {"error": "not found"})
        if not self._auth_ok():
            return self._send(401, {"error": "unauthorized"})
        try:
            n = int(self.headers.get("Content-Length", "0"))
            req = json.loads(self.rfile.read(n).decode("utf-8") or "{}")
        except Exception as e:
            return self._send(400, {"error": f"bad json: {e}"})
        prompt = (req.get("prompt") or "").strip()
        if not prompt:
            return self._send(400, {"error": "missing prompt"})
        try:
            model = req.get("model") or DEFAULT_MODEL
            text = call_apiyi(model, prompt, int(req.get("max_tokens", 4000)))
            self._send(200, {"text": text, "model": model})
        except Exception as e:
            self._send(502, {"error": f"upstream: {e}"})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    if not APIYI_KEY:
        raise SystemExit("APIYI_API_KEY not set (读服务器 .env)")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()

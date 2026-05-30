#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
skills-board · 可选 live server
==================================================

只绑 127.0.0.1:3030 —— 本机工具,无外网暴露,无 auth。
每次 GET / 重新跑 build_board.scan/render,实时反映各端口占用 / 串台。
看板也可不起服务、直接 file:// 打开 skills-board.html(静态快照)。

跑法:
    python serve.py
然后开 http://127.0.0.1:3030/

纯标准库,跨平台(CLAUDE.md §5.x)。
"""
from __future__ import annotations

import http.server
import importlib.util
import socketserver
from pathlib import Path

HERE = Path(__file__).resolve().parent
PORT = 3030  # PORT-REGISTRY.md SSOT
HOST = "127.0.0.1"  # 只绑 loopback,绝不 0.0.0.0


# 动态加载兄弟脚本,避免与本进程模块缓存冲突
_spec = importlib.util.spec_from_file_location("build_board", HERE / "build_board.py")
bb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bb)


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404)
            return
        skills = bb.scan_skills()
        registry = bb.load_registry()
        issues = bb.detect_drifts(skills, registry)
        body = bb.render(skills, registry, issues).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # 静默
        pass


class Server(socketserver.TCPServer):
    allow_reuse_address = True


def main() -> None:
    with Server((HOST, PORT), Handler) as httpd:
        print(f"skills-board live: http://{HOST}:{PORT}/  (Ctrl-C 停)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n停。")


if __name__ == "__main__":
    main()

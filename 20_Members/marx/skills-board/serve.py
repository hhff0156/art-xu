#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
skills-board · 可选 live server(端口 3030,见 PORT-REGISTRY.md)
每次请求都重新生成看板,实时反映各端口占用 / 串台状态。
纯标准库,跨平台。用法:  python serve.py   然后开 http://localhost:3030
看板也可不起服务、直接 file:// 打开 skills-board.html(那是静态快照)。
"""
import http.server, socketserver, importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
PORT = 3030

spec = importlib.util.spec_from_file_location("build_board", HERE / "build_board.py")
bb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bb)

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404); return
        skills, reg, dups, drifts = bb.build()
        body = bb.render(skills, reg, dups, drifts).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a):  # 安静
        pass

if __name__ == "__main__":
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        print(f"skills-board live: http://localhost:{PORT}/  (Ctrl-C 停)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n停。")

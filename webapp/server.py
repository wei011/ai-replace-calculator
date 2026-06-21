# -*- coding: utf-8 -*-
"""AI 冲击指数计算器 · 本地 Web 服务（纯标准库 http.server）

    python3 webapp/server.py --port 8050
接口：
  GET /api/meta                 数据概况 + 高危/安全榜
  GET /api/search?q=程序员       搜索职业
  GET /api/assess?soc=15-1131    评估某职业
"""
import os
import sys
import json
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from src import engine  # noqa: E402

STATIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _file(self, path, ctype):
        try:
            with open(path, "rb") as f:
                b = f.read()
        except FileNotFoundError:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path in ("/", "/index.html"):
            return self._file(os.path.join(STATIC, "index.html"), "text/html; charset=utf-8")
        if u.path == "/style.css":
            return self._file(os.path.join(STATIC, "style.css"), "text/css; charset=utf-8")
        if u.path == "/app.js":
            return self._file(os.path.join(STATIC, "app.js"), "application/javascript; charset=utf-8")
        if u.path == "/api/meta":
            c = engine.load()
            return self._json({"meta": c["meta"], "rankings": engine.rankings(10)})
        if u.path == "/api/search":
            q = {k: v[0] for k, v in parse_qs(u.query).items()}
            return self._json({"results": engine.search(q.get("q", ""))})
        if u.path == "/api/assess":
            q = {k: v[0] for k, v in parse_qs(u.query).items()}
            soc = q.get("soc", "")
            occ = engine.load()["by_soc"].get(soc)
            if not occ:
                return self._json({"error": "未找到该职业"}, 404)
            return self._json(engine.assess(occ))
        self.send_error(404)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8050)
    args = ap.parse_args()
    m = engine.load()["meta"]
    print(f"已加载 {m['n_occupations']} 个职业")
    srv = ThreadingHTTPServer(("0.0.0.0", args.port), H)
    print(f"⚡ AI 冲击指数计算器： http://localhost:{args.port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止")


if __name__ == "__main__":
    main()

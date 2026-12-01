"""Маленький локальный приёмник: браузер отправляет сюда JSON, а он сохраняет его в файл.

Запуск: python receiver.py   (слушает только 127.0.0.1:8799)
POST /save?name=xxx  ->  _generator/scraped/xxx.json
"""
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

OUT = Path(__file__).resolve().parent / "scraped"
OUT.mkdir(exist_ok=True)


class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()

    def do_POST(self):
        q = parse_qs(urlparse(self.path).query)
        name = re.sub(r"[^a-z0-9_-]", "", (q.get("name") or ["data"])[0].lower()) or "data"
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        json.loads(body)  # проверка, что это JSON
        (OUT / f"{name}.json").write_bytes(body)
        self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b"ok")

    def log_message(self, *a):
        pass


HTTPServer(("127.0.0.1", 8799), H).serve_forever()

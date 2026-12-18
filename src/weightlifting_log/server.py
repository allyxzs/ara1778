import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import DEMO, analyze
from .web import PAGINA_HTML

PORTA = 17780


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = PAGINA_HTML.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1778", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, analyze(DEMO))
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/analyze":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, analyze(data))
        except (ValueError, TypeError) as exc:
            self._json(400, {"error": str(exc)})

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1778 Weightlifting Technique Video Log at http://127.0.0.1:{PORTA}")
    HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()

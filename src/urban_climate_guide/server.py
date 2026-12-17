"""Local HTTP server for ARA 1016 — 127.0.0.1 only, stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import core
from .web import PAGE


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # keep the terminal quiet
            pass

        def _send(self, code, body, ctype="application/json; charset=utf-8"):
            data = body if isinstance(body, bytes) else body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _json(self, code, obj):
            self._send(code, json.dumps(obj, ensure_ascii=False))

        def do_GET(self):
            path, _, query = self.path.partition("?")
            lang = "en"
            for part in query.split("&"):
                if part.startswith("lang=") and part[5:] in core.LANGS:
                    lang = part[5:]
            if path in ("/", "/index.html"):
                self._send(200, PAGE, "text/html; charset=utf-8")
            elif path == "/api/health":
                self._json(200, {"ok": True, "agente": core.AGENTE, "porta": core.PORTA})
            elif path == "/api/demo":
                self._json(200, core.demo(lang))
            else:
                self._json(404, {"error": "not found"})

        def do_POST(self):
            if self.path.partition("?")[0] != "/api/guide":
                self._json(404, {"error": "not found"})
                return
            try:
                length = int(self.headers.get("Content-Length") or 0)
                payload = json.loads(self.rfile.read(length) or b"{}")
                if not isinstance(payload, dict):
                    raise ValueError("body must be a JSON object")
                profile = payload.get("profile", payload)
                lang = payload.get("lang", "en")
                self._json(200, core.guide(profile, lang=lang))
            except (ValueError, json.JSONDecodeError) as exc:
                self._json(400, {"error": str(exc)})

    return Handler


def make_server(port=core.PORTA):
    return ThreadingHTTPServer(("127.0.0.1", port), make_handler())


def serve(port=core.PORTA):
    server = make_server(port)
    print(f"ARA 1016 Urban Climate Guide at http://127.0.0.1:{port}/ (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0

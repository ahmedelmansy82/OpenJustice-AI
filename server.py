"""Loopback-only demo server. No analytics, accounts, AI provider or case records."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from .navigator import evaluate

WEB = Path(__file__).parent / "web"
ASSETS = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
}
MAX_BODY = 512

class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def log_message(self, *_):
        pass  # deliberately do not retain request content

    def send_bytes(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, value):
        self.send_bytes(status, json.dumps(value, ensure_ascii=False).encode(), "application/json; charset=utf-8")

    def same_host(self):
        expected = "127.0.0.1:" + str(self.server.server_port)
        return self.headers.get("Host") == expected

    def do_GET(self):
        if not self.same_host():
            return self.send_json(403, {"error": "Unexpected host."})
        if self.path not in ASSETS:
            return self.send_json(404, {"error": "Not found."})
        name, content_type = ASSETS[self.path]
        self.send_bytes(200, (WEB / name).read_bytes(), content_type)

    def do_POST(self):
        if not self.same_host():
            return self.send_json(403, {"error": "Unexpected host."})
        origin = self.headers.get("Origin")
        if origin and origin != "http://" + self.headers.get("Host", ""):
            return self.send_json(403, {"error": "Unexpected origin."})
        if self.path != "/api/navigate":
            return self.send_json(404, {"error": "Not found."})
        if self.headers.get_content_type() != "application/json":
            return self.send_json(415, {"error": "JSON required."})
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return self.send_json(400, {"error": "Invalid input."})
        if not 0 < length <= MAX_BODY:
            return self.send_json(413, {"error": "Invalid body size."})
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            result = evaluate(payload)
        except (ValueError, UnicodeError, RecursionError):
            return self.send_json(400, {"error": "Invalid input."})
        self.send_json(200, result)

def make_server(port=8765):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

def main():
    parser = argparse.ArgumentParser(description="OpenJustice AI local educational demo")
    parser.add_argument("--port", default=8765, type=int)
    args = parser.parse_args()
    with make_server(args.port) as server:
        print(f"Open http://127.0.0.1:{server.server_port} in your browser. Press Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()

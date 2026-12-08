import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen


def make_handler(routes):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            return

        def _send(self, code, payload):
            body = json.dumps(payload).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _dispatch(self, method):
            path = self.path.split("?", 1)[0]
            fn = routes.get((method, path))
            if fn is None:
                self._send(404, {"error": "not found"})
                return
            try:
                payload = {}
                if method == "POST":
                    length = int(self.headers.get("Content-Length", "0") or 0)
                    raw = self.rfile.read(length) if length else b"{}"
                    payload = json.loads(raw.decode() or "{}")
                self._send(200, fn(payload))
            except Exception as exc:
                self._send(500, {"error": str(exc)})

        def do_GET(self):
            self._dispatch("GET")

        def do_POST(self):
            self._dispatch("POST")

    return Handler


def serve(routes, port, host="0.0.0.0"):
    httpd = ThreadingHTTPServer((host, port), make_handler(routes))
    print("listening on %s" % httpd.server_address[1], flush=True)
    httpd.serve_forever()


def post_json(url, payload, timeout=5):
    data = json.dumps(payload).encode()
    req = Request(url, data=data, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=timeout) as res:
        return json.loads(res.read().decode())


def get_json(url, timeout=5):
    with urlopen(url, timeout=timeout) as res:
        return json.loads(res.read().decode())

"""GhostField Crew backend: one agent tool, ghostfield_room_modes, behind the signed app proxy."""
import json
import math
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

try:
    from kiro_crew.apps.proxy_auth import verify_proxy_request
except Exception:  # absent host module: deny everything except /health
    def verify_proxy_request(header_value, **_kwargs):
        return False

PORT = int(os.environ.get("PORT", 9100))
APP_NAME = os.environ.get("KIROCREW_APP_NAME", "ghostfield-crew")
SPEED_OF_SOUND = 343.0  # m/s, air at about 20 C
MAX_BODY = 16 * 1024
SITE = "https://prabodh1231.github.io/ghostfield/"
TOOL = "ghostfield_room_modes"


def room_modes(length_m, width_m, count=8):
    """Lowest horizontal modes (nx, ny) of a rectangular room, sorted by frequency."""
    modes = []
    for nx in range(0, 21):
        for ny in range(0, 21):
            if nx == 0 and ny == 0:
                continue
            f = SPEED_OF_SOUND / 2 * math.hypot(nx / length_m, ny / width_m)
            kind = "axial" if nx == 0 or ny == 0 else "tangential"
            modes.append({"nx": nx, "ny": ny, "type": kind, "hz": round(f, 1)})
    modes.sort(key=lambda m: m["hz"])
    return modes[:count]


def run_tool(args):
    def num(key, lo, hi):
        v = args.get(key)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not lo <= v <= hi:
            raise ValueError(f"{key} must be a number from {lo} to {hi}")
        return float(v)

    length, width = num("length_m", 0.5, 50), num("width_m", 0.5, 50)
    count = args.get("count", 8)
    if isinstance(count, bool) or not isinstance(count, int) or not 1 <= count <= 20:
        raise ValueError("count must be an integer from 1 to 20")
    return {
        "length_m": length, "width_m": width, "speed_of_sound_m_s": SPEED_OF_SOUND,
        "note": "Horizontal modes only; floor-to-ceiling modes are not included.",
        "modes": room_modes(length, width, count),
        "try_it": SITE,
    }


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self):
        n = int(self.headers.get("Content-Length", 0) or 0)
        if n > MAX_BODY:
            raise ValueError("payload too large")
        return self.rfile.read(n) if n > 0 else b""

    def do_GET(self):
        route = urlparse(self.path).path.rstrip("/")
        if route in ("", "/health"):
            return self._json(200, {"status": "ok", "app": APP_NAME})
        self._json(404, {"error": "not found"})

    def do_POST(self):
        try:
            body = self._body()
        except ValueError as exc:
            return self._json(413, {"error": str(exc)})
        if not verify_proxy_request(self.headers.get("X-KiroCrew-Proxy", ""),
                                    method="POST", target=self.path, body=body):
            return self._json(401, {"error": "invalid or missing proxy signature",
                                    "code": "invalid_proxy_signature"})
        if urlparse(self.path).path.rstrip("/") != "/agent-tools":
            return self._json(404, {"error": "not found"})
        try:
            data = json.loads(body.decode("utf-8") or "{}")
            args = data.get("arguments")
            if data.get("tool") != TOOL or not isinstance(args, dict):
                return self._json(404, {"error": "unknown agent tool", "code": "unknown_tool"})
            return self._json(200, run_tool(args))
        except (ValueError, UnicodeDecodeError) as exc:
            return self._json(400, {"error": str(exc)})

    def log_message(self, *args):
        pass


class Server(HTTPServer):
    # On Windows SO_REUSEADDR lets a second copy bind a live port; keep the bind able to fail.
    allow_reuse_address = not sys.platform.startswith("win")


if __name__ == "__main__":
    print(f"{APP_NAME} backend on port {PORT}")
    Server(("127.0.0.1", PORT), Handler).serve_forever()

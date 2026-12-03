from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import platform
import time

START_TIME = time.time()


class ApiHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/":
            self._send_json(
                200,
                {
                    "message": "Welcome to the Python Basic API",
                    "endpoints": ["/", "/health", "/api/info"],
                },
            )
        elif self.path == "/health":
            self._send_json(
                200,
                {
                    "status": "ok",
                    "uptime": int(time.time() - START_TIME),
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                },
            )
        elif self.path == "/api/info":
            self._send_json(
                200,
                {
                    "app": "python-basic-api",
                    "runtime": "Python",
                    "version": platform.python_version(),
                },
            )
        else:
            self._send_json(404, {"error": "Not Found"})

    def log_message(self, format: str, *args) -> None:
        print(f"[{self.log_date_time_string()}] {format % args}")


def run() -> None:
    port = int(os.environ.get("PORT", "8000"))
    server = HTTPServer(("0.0.0.0", port), ApiHandler)
    print(f"Server is running on http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.server_close()


if __name__ == "__main__":
    run()

from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from storage import initialize_database, read_public_file, search_users


def users_endpoint(query: dict[str, list[str]]) -> dict[str, object]:
    username = query.get("name", [""])[0]
    return {"users": search_users(username)}


def files_endpoint(query: dict[str, list[str]]) -> dict[str, object]:
    filename = query.get("name", ["welcome.txt"])[0]
    return {"name": filename, "content": read_public_file(filename)}


ROUTES = {
    "/users": users_endpoint,
    "/files": files_endpoint,
}


class QuickTestHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        request = urlparse(self.path)
        handler = ROUTES.get(request.path)
        if handler is None:
            self.send_json(404, {"error": "not found"})
            return

        query = parse_qs(request.query, keep_blank_values=True)
        try:
            self.send_json(200, handler(query))
        except (OSError, ValueError):
            self.send_json(400, {"error": "request failed"})

    def send_json(self, status: int, body: dict[str, object]) -> None:
        payload = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def main() -> None:
    initialize_database()
    port = int(os.environ.get("PORT", "18088"))
    server = ThreadingHTTPServer(("127.0.0.1", port), QuickTestHandler)
    print(f"quick-test-target listening on http://127.0.0.1:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()

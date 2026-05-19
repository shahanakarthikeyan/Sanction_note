"""
ONGC Sanction Note Generator - Backend Server
"""

import os
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from ai_handler import generate_sanction_note

HOST = "localhost"
PORT = 8000


class RequestHandler(BaseHTTPRequestHandler):

    def _set_headers(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()

    def do_POST(self):
        if self.path == "/generate":

            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length)

            try:
                form_data = json.loads(post_data.decode("utf-8"))

                # Generate sanction note using Grok
                result = generate_sanction_note(form_data)

                response = {
                    "status": "success",
                    "data": result
                }

            except Exception as e:
                response = {
                    "status": "error",
                    "message": str(e)
                }

            self._set_headers()
            self.wfile.write(json.dumps(response).encode("utf-8"))

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            self.wfile.write(b"""
            <html>
            <head><title>ONGC Generator</title></head>
            <body>
            <h2>ONGC Sanction Note Generator Running</h2>
            <p>Use POST /generate to create notes</p>
            </body>
            </html>
            """)


def run():
    print("=" * 60)
    print("  ONGC Sanction Note Generator")
    print(f"  Server starting on http://{HOST}:{PORT}")
    print("=" * 60)

    # ✅ Updated check for Grok API (optional warning)
    api_key = "YOUR_API_KEY_HERE"  # same as in ai_handler.py
    if not api_key:
        print("⚠ WARNING: GROK API KEY not set!")

    server = HTTPServer((HOST, PORT), RequestHandler)
    server.serve_forever()


if __name__ == "__main__":
    run()
#!/usr/bin/env python3
"""Serve this folder for the rocket web app.

CheerpJ (the Java-in-the-browser runtime that runs OpenRocket) needs HTTP Range
requests, which Python's stock http.server lacks, so this adds them.
Downloads the OpenRocket 24.12 jar (~83 MB) next to this file on first run.

Usage:  python3 serve.py [port]        then open http://localhost:8080
"""
import http.server
import os
import re
import sys
import urllib.request

JAR = "OpenRocket-24.12.jar"
JAR_URL = "https://github.com/openrocket/openrocket/releases/download/release-24.12/" + JAR
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080

os.chdir(os.path.dirname(os.path.abspath(__file__)))

if not os.path.exists(JAR):
    print(f"Downloading {JAR} (~83 MB) ...")
    urllib.request.urlretrieve(JAR_URL, JAR + ".part")
    os.replace(JAR + ".part", JAR)
    print("done.")


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".jar": "application/java-archive", ".js": "text/javascript",
                      ".wasm": "application/wasm", ".ork": "application/octet-stream"}
    _left = None

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Cache-Control", "public, max-age=3600")
        super().end_headers()

    def send_head(self):
        self._left = None
        path = self.translate_path(self.path)
        rng = self.headers.get("Range")
        m = re.fullmatch(r"\s*bytes=(\d*)-(\d*)\s*", rng or "")
        if not m or not os.path.isfile(path) or (m.group(1) == "" and m.group(2) == ""):
            return super().send_head()
        size = os.path.getsize(path)
        a, b = m.groups()
        if a == "":                      # suffix range: last N bytes
            start, end = max(0, size - int(b)), size - 1
        else:
            start, end = int(a), (int(b) if b else size - 1)
        end = min(end, size - 1)
        if start >= size or start > end:
            self.send_response(416)
            self.send_header("Content-Range", f"bytes */{size}")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return None
        f = open(path, "rb")
        f.seek(start)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(end - start + 1))
        self.end_headers()
        self._left = end - start + 1
        return f

    def copyfile(self, src, dst):
        n = self._left
        if n is None:
            return super().copyfile(src, dst)
        while n > 0:
            chunk = src.read(min(1 << 16, n))
            if not chunk:
                break
            dst.write(chunk)
            n -= len(chunk)


if __name__ == "__main__":
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Open http://localhost:{PORT}   (Ctrl+C to stop)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass

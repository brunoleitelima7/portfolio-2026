"""Serve the portfolio locally with caching turned off.

    python3 tools/serve.py [port]

The same as `python3 -m http.server`, rooted at the repository whatever the
current directory, except every response says Cache-Control: no-store. The
stock server sends only Last-Modified, so the browser may reuse an old copy of
a page after a rebuild until you hard-reload.
"""
import functools
import http.server
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 4321
    handler = functools.partial(NoCacheHandler, directory=ROOT)
    with http.server.ThreadingHTTPServer(("", port), handler) as httpd:
        print("serving %s at http://localhost:%d (no-store)" % (ROOT, port), flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()

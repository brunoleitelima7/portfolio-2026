"""Render the homepage CargoSense card stills from the hero's own markup.

The homepage card shows a still of the animated fleet HUD (tools/cs_hero_hud.py),
cropped to the map (1400x875, the card's 16:10) at 2x, with the shipment part
way along its route. Each language gets its own, since "Shipments in review" is
set in the picture:

    assets/media/cargosense-hud-card.jpg       from _alt/editorial/cargosense/
    assets/media/cargosense-hud-card-pt.jpg    from _alt/editorial/pt/cargosense/

Run it after the CargoSense builders, whenever the hero changes:

    python3 tools/build_cargosense_alts.py
    python3 tools/build_editorial_pt.py
    python3 tools/render_cs_card.py

It needs Google Chrome. It serves the site itself on a free local port, so the
page's fonts and basemap load as they do on the site.
"""
import http.server
import os
import re
import subprocess
import tempfile
import threading

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
JOBS = [
    ("_alt/editorial/cargosense/index.html", "assets/media/cargosense-hud-card.jpg"),
    ("_alt/editorial/pt/cargosense/index.html", "assets/media/cargosense-hud-card-pt.jpg"),
]
PAGE = "/__cs_card.html"

# Shown whole and borderless at 1400x875; the map card's clip and shadow go, so the
# map runs to the edges, and the SVG shows the map only (no stats bar).
STILL_CSS = """<style>
html, body { margin: 0; background: #EEE; }
.hero-shot { padding: 0 !important; height: auto !important; background: none !important; }
.hero-shot .hud { width: 1400px !important; height: 875px !important; aspect-ratio: auto !important;
  border-radius: 0 !important; box-shadow: none !important; }
</style>"""
STILL_JS = """<script>
var s = document.querySelector('.hud svg');
s.setAttribute('viewBox', '0 0 1400 875');
s.querySelector('image').removeAttribute('clip-path');
s.querySelector('.card-bg').remove();
</script>"""


def still_page(rel):
    html = open(os.path.join(ROOT, rel), encoding="utf-8").read()
    head = html[:html.index("</head>")]
    hud = re.search(r'<div class="hud".*?</svg></div>', html, re.S).group(0)
    js = re.search(r"\(function \(\) \{\n  var hud = document\.querySelector\('\.hud'\).*?\}\)\(\);",
                   html, re.S).group(0)
    return (head + STILL_CSS + '</head><body><div class="hero-shot t-cs">' + hud + '</div>' +
            STILL_JS + '<script>' + js + '</script></body></html>')


def serve(pages):
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=ROOT, **k)

        def do_GET(self):
            if self.path in pages:
                body = pages[self.path].encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                super().do_GET()

        def log_message(self, *a):
            pass

    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    for rel, out in JOBS:
        httpd = serve({PAGE: still_page(rel)})
        try:
            with tempfile.TemporaryDirectory() as tmp:
                shot = os.path.join(tmp, "card.png")
                # Reduced motion makes the HUD hold one frame, the shipment part way along.
                subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                                "--force-prefers-reduced-motion", "--force-device-scale-factor=2",
                                "--window-size=1400,875", "--virtual-time-budget=4000",
                                "--screenshot=" + shot, "http://127.0.0.1:%d%s" % (httpd.server_port, PAGE)],
                               check=True, capture_output=True)
                im = Image.open(shot).convert("RGB").resize((1600, 1000), Image.LANCZOS)
                im.save(os.path.join(ROOT, out), quality=86, optimize=True, progressive=True)
        finally:
            httpd.shutdown()
        print("wrote %s (%d KB)" % (out, os.path.getsize(os.path.join(ROOT, out)) // 1024))


if __name__ == "__main__":
    main()

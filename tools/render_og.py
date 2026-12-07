"""Share images (og:image) for the published editorial pages.

Each page's first screen, as a visitor sees it, at 1200x630: the size link
previews use on LinkedIn, Slack, WhatsApp and X. Rendered at 2x and scaled
down so the type stays sharp. One per page and language:

    assets/media/og/home.jpg, og/cargosense.jpg, ...       English
    assets/media/og/pt-home.jpg, og/pt-cargosense.jpg, ... Portuguese

tools/build_pages.py points each published page at its image. Run this after
the editorial builders whenever a hero changes:

    python3 tools/render_og.py

It needs Google Chrome, and serves the site itself on a free local port.
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_cs_card import CHROME, ROOT, serve  # noqa: E402

SRC = os.path.join(ROOT, "_alt", "editorial")
OUT = os.path.join(ROOT, "assets", "media", "og")
W, H = 1200, 630
# The page as served, minus the menu bar and the blur under it: at thumbnail size the
# headline is the preview. The bar keeps its space, so the hero sits where it does on the page.
NO_NAV = "<style>body > header { visibility: hidden !important; } .pblur { display: none !important; }</style></head>"


def og_name(rel):
    """_alt/editorial/pt/cargosense/index.html -> pt-cargosense; the home page is home."""
    parts = [p for p in os.path.dirname(rel).split(os.sep) if p]
    if not parts or parts == ["pt"]:
        parts = parts + ["home"]
    return "-".join(parts)


def pages():
    for d, _, files in sorted(os.walk(SRC)):
        if "index.html" in files:
            yield os.path.relpath(os.path.join(d, "index.html"), SRC)


def main():
    os.makedirs(OUT, exist_ok=True)
    shots = {}
    for rel in pages():
        doc = open(os.path.join(SRC, rel), encoding="utf-8").read()
        shots["/_alt/editorial/" + rel.replace("index.html", "")] = doc.replace("</head>", NO_NAV, 1)
    httpd = serve(shots)
    httpd.handle_error = lambda *a: None  # Chrome drops video requests when it closes; not an error.
    try:
        for rel in pages():
            url = "http://127.0.0.1:%d/_alt/editorial/%s" % (httpd.server_port, rel.replace("index.html", ""))
            out = os.path.join(OUT, og_name(rel) + ".jpg")
            with tempfile.TemporaryDirectory() as tmp:
                shot = os.path.join(tmp, "og.png")
                # Reduced motion skips the entrance, so the hero is already in place.
                subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                                "--force-prefers-reduced-motion", "--force-device-scale-factor=2",
                                "--window-size=%d,%d" % (W, H), "--virtual-time-budget=5000",
                                "--screenshot=" + shot, url], check=True, capture_output=True)
                im = Image.open(shot).convert("RGB").resize((W, H), Image.LANCZOS)
                im.save(out, quality=86, optimize=True, progressive=True)
            print("wrote %s (%d KB)" % (os.path.relpath(out, ROOT), os.path.getsize(out) // 1024))
    finally:
        httpd.shutdown()


if __name__ == "__main__":
    main()

"""The editorial site as the main site, for GitHub Pages.

    python3 tools/build_pages.py --base /portfolio-2026 --out _site

Reads the editorial pages as built (_alt/editorial/, English and pt/) and
writes them to the root of --out, so /_alt/editorial/cargosense/ becomes
<base>/cargosense/. --base is the path the site is served under: the repo
name on a project site (brunoleitelima7.github.io/portfolio-2026/), empty on
a custom domain. The Pages workflow passes the value GitHub reports.

On the way it drops what only makes sense next to the other versions here:
the "(alt: editorial)" in titles and the noindex. Each page gets Open Graph and
Twitter tags for link previews, pointing at its share image from
tools/render_og.py (assets/media/og/). With --mixpanel-token (or the
MIXPANEL_TOKEN environment variable) each page also loads
assets/js/analytics.js, which sends its Mixpanel events; without a token the
pages carry no analytics. Only the assets the pages use are copied. Links
that would still point outside the editorial set fail the build instead of
shipping broken.
"""
import argparse
import html as H
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home_alts import ROOT  # noqa: E402

SRC = os.path.join(ROOT, "_alt", "editorial")
ED = "/_alt/editorial/"
# An asset path starts right after a quote, a bracket, a space or a comma
# (srcset), never inside a longer URL.
ASSET = re.compile(r"(?<=[\"'(\s,])/assets/[^\"'()\s,?#]+")


def og_name(rel):
    """The share image tools/render_og.py writes for a page: pt/cargosense/index.html is
    pt-cargosense, and the home page is home. Here so the build needs no PIL."""
    parts = [p for p in os.path.dirname(rel).split(os.sep) if p]
    if not parts or parts == ["pt"]:
        parts = parts + ["home"]
    return "-".join(parts)


def share_tags(doc, rel, url):
    """Link preview tags: the page's title, description and share image, as absolute URLs."""
    title = H.escape(H.unescape(re.search(r"<title>([^<]*)</title>", doc).group(1)), quote=True)
    desc = re.search(r'<meta name="description" content="([^"]*)"', doc).group(1)  # already an attribute
    page_url = url + "/" + rel.replace("index.html", "").replace(os.sep, "/")
    image = "%s/assets/media/og/%s.jpg" % (url, og_name(rel))
    pt = rel.startswith("pt" + os.sep)
    tags = [
        '<link rel="canonical" href="%s"/>' % page_url,
        '<meta property="og:type" content="website"/>',
        '<meta property="og:site_name" content="Bruno Leite"/>',
        '<meta property="og:locale" content="%s"/>' % ("pt_BR" if pt else "en_US"),
        '<meta property="og:title" content="%s"/>' % title,
        '<meta property="og:description" content="%s"/>' % desc,
        '<meta property="og:url" content="%s"/>' % page_url,
        '<meta property="og:image" content="%s"/>' % image,
        '<meta property="og:image:width" content="1200"/>',
        '<meta property="og:image:height" content="630"/>',
        '<meta property="og:image:alt" content="%s"/>' % title,
        '<meta name="twitter:card" content="summary_large_image"/>',
        '<meta name="twitter:title" content="%s"/>' % title,
        '<meta name="twitter:description" content="%s"/>' % desc,
        '<meta name="twitter:image" content="%s"/>' % image,
    ]
    return doc.replace("</head>", "\n".join(tags) + "\n</head>", 1)


def analytics(doc, rel, token):
    """The Mixpanel config line and assets/js/analytics.js, before </head>. The page name is
    the page's folder without the language: home, about, sift."""
    parts = [p for p in os.path.dirname(rel).split(os.sep) if p and p != "pt"]
    cfg = json.dumps({"token": token, "page": parts[-1] if parts else "home",
                      "lang": "pt-BR" if rel.startswith("pt" + os.sep) else "en"})
    tag = ('<script>window.MP=%s;</script>\n'
           '<script src="/assets/js/analytics.js" defer></script>\n' % cfg.replace("</", "<\\/"))
    return doc.replace("</head>", tag + "</head>", 1)


def page(doc, rel, base, url):
    pt = rel.startswith("pt" + os.sep)
    home = ED + ("pt/" if pt else "")
    doc = doc.replace('href="/"', 'href="%s"' % home)
    doc = re.sub(r"(<title>[^<]*?)\s*\(alt: [^)]*\)", r"\1", doc)
    doc = doc.replace('<meta name="robots" content="noindex"/>', "")
    stray = sorted(set(re.findall(r'href="(/(?!_alt/editorial/|assets/)[^"]*)"', doc)))
    if stray:
        raise SystemExit("links outside the editorial site: %s" % ", ".join(stray))
    doc = doc.replace(ED, base + "/")
    doc = ASSET.sub(lambda m: base + m.group(0), doc)
    return share_tags(doc, rel, url)


def css_assets(rel, seen):
    """Fonts and images a stylesheet pulls in, so they get copied too."""
    css = open(os.path.join(ROOT, rel.lstrip("/")), encoding="utf-8", errors="ignore").read()
    for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", css):
        if u.startswith(("data:", "http:", "https:", "#")):
            continue
        u = u.split("?")[0].split("#")[0]
        path = u if u.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(rel), u))
        if path not in seen:
            seen.add(path)
            if path.endswith(".css"):
                css_assets(path, seen)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="", help="path the site is served under, e.g. /portfolio-2026")
    ap.add_argument("--url", default="", help="the site's absolute URL, for link previews; "
                    "defaults to localhost:4321 plus --base")
    ap.add_argument("--out", default="_site")
    ap.add_argument("--mixpanel-token", default=os.environ.get("MIXPANEL_TOKEN", ""),
                    help="Mixpanel project token; defaults to $MIXPANEL_TOKEN, and no "
                    "analytics are added without one")
    args = ap.parse_args()
    base = args.base.rstrip("/")
    url = (args.url or "http://localhost:4321" + base).rstrip("/")
    out = os.path.join(ROOT, args.out)
    if os.path.exists(out):
        shutil.rmtree(out)

    assets = set()
    pages = 0
    for d, _, files in os.walk(SRC):
        if "index.html" not in files:
            continue
        rel = os.path.relpath(os.path.join(d, "index.html"), SRC)
        doc = open(os.path.join(d, "index.html"), encoding="utf-8").read()
        if args.mixpanel_token:
            doc = analytics(doc, rel, args.mixpanel_token)
        og = "/assets/media/og/%s.jpg" % og_name(rel)
        assets.add(og)
        for a in ASSET.findall(doc):
            assets.add(a)
            if a.endswith(".css"):
                css_assets(a, assets)
        dest = os.path.join(out, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(page(doc, rel, base, url))
        pages += 1

    missing = []
    size = 0
    for a in sorted(assets):
        src = os.path.join(ROOT, a.lstrip("/"))
        if not os.path.isfile(src):
            missing.append(a)
            continue
        dest = os.path.join(out, a.lstrip("/"))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copy2(src, dest)
        size += os.path.getsize(src)
    if missing:
        raise SystemExit("assets the pages use but the repo lacks: %s" % ", ".join(missing))
    print("wrote %s: %d pages, %d assets (%.1f MB), base %r, %s"
          % (args.out, pages, len(assets) - len(missing), size / 1e6, base or "/",
             "Mixpanel on" if args.mixpanel_token else "no analytics"))


if __name__ == "__main__":
    main()

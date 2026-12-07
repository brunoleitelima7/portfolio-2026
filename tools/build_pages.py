"""The editorial site as the main site, for GitHub Pages.

    python3 tools/build_pages.py --base /portfolio-2026 --out _site

Reads the editorial pages as built (_alt/editorial/, English and pt/) and
writes them to the root of --out, so /_alt/editorial/cargosense/ becomes
<base>/cargosense/. --base is the path the site is served under: the repo
name on a project site (brunoleitelima7.github.io/portfolio-2026/), empty on
a custom domain. The Pages workflow passes the value GitHub reports.

On the way it drops what only makes sense next to the other versions here:
the footer links to the Webflow pages and the alternative homepages, the
"(alt: editorial)" in titles and the noindex. Only the assets the pages use
are copied. Links that would still point outside the editorial set fail the
build instead of shipping broken.
"""
import argparse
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
LABELS = {"Alt home: editorial": "Home", "Home alternativa: editorial": "Início"}


def footer(doc):
    # The column pointing at this page's Webflow version (and the line alt).
    doc = re.sub(r"<div><small>(?:This case|This page|Este case|Esta página)</small>.*?</div>", "", doc)

    def pages(m):
        links = []
        for a in re.finditer(r'<a href="([^"]+)">([^<]+)</a>', m.group(2)):
            href, text = a.groups()
            if not href.startswith(ED):
                continue
            text = LABELS.get(text, re.sub(r", editorial$", "", text))
            links.append('<a href="%s">%s</a>' % (href, text))
        return "<div><small>%s</small>%s</div>" % (m.group(1), "".join(links)) if links else ""

    return re.sub(r"<div><small>(Pages|Páginas)</small>(.*?)</div>", pages, doc)


def page(doc, pt, base):
    doc = footer(doc)
    home = ED + ("pt/" if pt else "")
    doc = doc.replace('href="/"', 'href="%s"' % home)
    doc = re.sub(r"(<title>[^<]*?)\s*\(alt: [^)]*\)", r"\1", doc)
    doc = doc.replace('<meta name="robots" content="noindex"/>', "")
    stray = sorted(set(re.findall(r'href="(/(?!_alt/editorial/|assets/)[^"]*)"', doc)))
    if stray:
        raise SystemExit("links outside the editorial site: %s" % ", ".join(stray))
    doc = doc.replace(ED, base + "/")
    return ASSET.sub(lambda m: base + m.group(0), doc)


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
    ap.add_argument("--out", default="_site")
    args = ap.parse_args()
    base = args.base.rstrip("/")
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
        for a in ASSET.findall(doc):
            assets.add(a)
            if a.endswith(".css"):
                css_assets(a, assets)
        dest = os.path.join(out, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(page(doc, rel.startswith("pt" + os.sep), base))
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
    print("wrote %s: %d pages, %d assets (%.1f MB), base %r"
          % (args.out, pages, len(assets) - len(missing), size / 1e6, base or "/"))


if __name__ == "__main__":
    main()

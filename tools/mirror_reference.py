#!/usr/bin/env python3
"""Mirror an outside case study into _ref/ as a design reference.

    python3 tools/mirror_reference.py

This is not part of the portfolio. It pulls one page from someone else's site
so the layout can be read offline and picked apart, and it deliberately keeps
everything it writes under _ref/, unlinked from the site's own pages.

The source is a Next.js app, so unlike tools/mirror.py this one has to undo
next/image: every <img> ships a srcSet of /_next/image?url=... optimiser URLs
that only exist on their server. Each one is replaced by the original file it
points at, downloaded once.

The JavaScript bundle is not mirrored. It is 130-odd chunks of a stranger's
React app, and the page server-renders its own content, so the only thing lost
is the entrance animation and the cookie banner, which is client-rendered and
so never appears here at all. What the animation leaves behind is markup that
starts at opacity:0 waiting for a reveal that now never runs, so a small
stylesheet written next to the page puts those elements back on screen.
"""
import os, re, urllib.parse, urllib.request, concurrent.futures, shutil, sys

SRC = "https://www.mariajoaoabrantes.work"
PAGE = "/work/constructer-ai"
SLUG = "constructer-ai"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "_ref", SLUG)
WEB = "/_ref/" + SLUG                      # how the page addresses its own files
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

for d in ("assets/css", "assets/fonts", "assets/media"):
    os.makedirs(os.path.join(BASE, d), exist_ok=True)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=60).read()


def fetch(url, dest):
    """Download unless it is already on disk, so a re-run only pulls what is new."""
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest, "cached"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": SRC + PAGE})
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
            shutil.copyfileobj(r, f)
        return dest, "ok"
    except Exception as e:
        return dest, "FAIL %s" % e


html = get(SRC + PAGE).decode("utf-8")
jobs = []                                   # (url, dest abs path)

# ---- stylesheets ------------------------------------------------------------
# Two chunks, both under /_next/static/chunks/. Keep their built names: they are
# the only handle on which is which if the source site ever republishes.
sheets = sorted(set(re.findall(r'/_next/static/chunks/([^"]+\.css)', html)))
for name in sheets:
    css = get(SRC + "/_next/static/chunks/" + name).decode("utf-8")
    # url(../media/x.woff2) resolves against /_next/static/chunks/ on their
    # server and against assets/css/ here, so rewrite it rather than mirror the
    # directory shape that made the relative path work.
    for rel in sorted(set(re.findall(r'url\(\.\./media/([^)]+)\)', css))):
        jobs.append((SRC + "/_next/static/media/" + rel,
                     os.path.join(BASE, "assets/fonts", rel)))
        css = css.replace("url(../media/%s)" % rel, "url(%s/assets/fonts/%s)" % (WEB, rel))
    open(os.path.join(BASE, "assets/css", name), "w", encoding="utf-8").write(css)
    html = html.replace("/_next/static/chunks/" + name, "%s/assets/css/%s" % (WEB, name))

# ---- fonts preloaded straight from the page ---------------------------------
for rel in sorted(set(re.findall(r'/_next/static/media/([^"\\]+\.woff2)', html))):
    jobs.append((SRC + "/_next/static/media/" + rel,
                 os.path.join(BASE, "assets/fonts", rel)))
    html = html.replace("/_next/static/media/" + rel, "%s/assets/fonts/%s" % (WEB, rel))

# ---- images -----------------------------------------------------------------
# A next/image srcSet is the same source file at nine widths, generated on
# demand by their server. Take the original it names and let the browser scale
# it, which is one file instead of nine and no optimiser to stand in for.
OPT = re.compile(r'/_next/image\?url=([^"&\s]+)(?:&(?:amp;)?[a-z]+=\d+)*')


def localise(m):
    orig = urllib.parse.unquote(m.group(1))          # /media/projects/.../x.webp
    name = orig.rsplit("/", 1)[-1]
    jobs.append((SRC + orig, os.path.join(BASE, "assets/media", name)))
    return "%s/assets/media/%s" % (WEB, name)


def one_source(tag):
    """Collapse a responsive <img> onto the single original behind its srcSet."""
    src = OPT.search(tag)
    if not src:
        return tag
    local = localise(src)
    tag = re.sub(r'\s+(?:srcSet|srcset|sizes)="[^"]*"', "", tag)
    if re.search(r'\ssrc="', tag):
        tag = re.sub(r'\ssrc="[^"]*"', ' src="%s"' % local, tag)
    else:
        tag = tag[:-1].rstrip("/") + ' src="%s"/>' % local
    return tag


html = re.sub(r'<img[^>]*>', lambda m: one_source(m.group(0)), html)
# The hero preload hint points at the same optimiser and would fetch a tenth copy.
html = re.sub(r'<link[^>]*imageSrcSet[^>]*>', "", html)
html = OPT.sub(localise, html)               # anything the two passes above missed

# ---- drop the React bundle --------------------------------------------------
html = re.sub(r'<script[^>]*src="/_next/[^"]*"[^>]*></script>', "", html)
html = re.sub(r'<link[^>]*(?:as="script"|rel="preload"[^>]*\.js)[^>]*>', "", html)
# self.__next_f.push(...) is the streamed RSC payload: a second copy of the page
# as data, useless without the runtime that reads it, and a third of the file.
html = re.sub(r'<script>\s*\(self\.__next_f.*?</script>', "", html, flags=re.S)
html = re.sub(r'<script[^>]*>\s*self\.__next_f.*?</script>', "", html, flags=re.S)

# ---- put back what the entrance animation was holding off -------------------
FIXES = """/* Not from the source site. Written by tools/mirror_reference.py.

   Three things the mirrored page needs because its JavaScript is not here.
   None of them invent a look: each one is the state the script would have put
   the element into a moment after load.

   1. The intro overlay covers the viewport at z-index 100000 until the script
      tears it down. Nothing tears it down here, so the page reads as a blank
      dark screen. Its class name carries a build hash, hence the substring
      match.

   2. Sections are wrapped in a ScrollReveal that starts at opacity:0,
      translated down, and waits for an observer to add a `visible` class. The
      declaration below is copied verbatim out of the source stylesheet's own
      @media (prefers-reduced-motion: reduce) block, which is the author's
      answer to the same question, just applied unconditionally.

   3. The hero headline is split into per-word spans carrying inline
      opacity:0 and a 20px offset, staged by the same script.

   Ported CSS above this in the cascade is theirs and untouched. */

[class*="LoadingScreen-module"] {
  display: none !important;
}

[class*="ScrollReveal-module"] {
  opacity: 1;
  transition: none;
  transform: none;
}

[style*="opacity:0"] {
  opacity: 1 !important;
  transform: none !important;
}
"""
open(os.path.join(BASE, "assets/css/reference-fixes.css"), "w", encoding="utf-8").write(FIXES)
html = html.replace("</head>",
                    '<link href="%s/assets/css/reference-fixes.css" rel="stylesheet"/></head>' % WEB)

# ---- download ---------------------------------------------------------------
seen, uniq = set(), []
for u, d in jobs:
    if d not in seen:
        seen.add(d)
        uniq.append((u, d))

fails = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for dest, status in ex.map(lambda j: fetch(*j), uniq):
        if status.startswith("FAIL"):
            fails.append((os.path.basename(dest), status))

open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(html)

print("%s -> _ref/%s/index.html" % (PAGE, SLUG))
print("  %d files, %d failures" % (len(uniq), len(fails)))
for name, status in fails:
    print("   ", name, status)

left = sorted(set(re.findall(r'(?:src|href)="(https?://[^"]+)"', html)))
left = [u for u in left if "w3.org" not in u]
if left:
    print("  still loading from the network:", *left, sep="\n    ")
else:
    print("  no external requests left")
if fails:
    sys.exit(1)

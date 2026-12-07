#!/usr/bin/env python3
"""Rebuild the local copy of the portfolio case studies from the live Webflow site.

    python3 tools/mirror.py

Fetches each page in PAGES and everything they reference: the Webflow, GSAP and
jQuery runtime, the images, videos and Lottie, and the two Google fonts the
pages render. It writes all of that under assets/ and rewrites the pages to
point there. It leaves files already downloaded alone, so a re-run only pulls
what changed.

Pages land at the same paths the live site uses, so /work/sift and /work/loadsmart
work locally exactly as they do in production. Asset links are root-relative for
the same reason, which means the pages need a server rather than file://.

Each page can name a fixes module. The mirror overwrites the page with whatever
Webflow is serving, then that module re-applies the local edits on top.
"""
import re, os, sys, urllib.parse, urllib.request, hashlib, concurrent.futures, shutil

SITE = "https://brunoleite.webflow.io"
PAGES = [
    # (live path, local file, fixes module or None)
    ("/",               "index.html",                "fixes_home"),
    ("/sobre",          "sobre/index.html",          "fixes_about"),
    ("/work/loadsmart", "work/loadsmart/index.html", "fixes_loadsmart"),
    ("/work/sift",      "work/sift/index.html",      "fixes_sift"),
]

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

for d in ("assets/css", "assets/js", "assets/js/gsap", "assets/fonts", "assets/media"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)


def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest, "cached"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": SITE + "/"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
            shutil.copyfileobj(r, f)
        return dest, "ok"
    except Exception as e:
        return dest, "FAIL %s" % e


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8")


pages = [(path, dest, fixmod, get(SITE + path)) for path, dest, fixmod in PAGES]

CSSRE = re.compile(r'href="(https://cdn\.prod\.website-files\.com/[^"]+\.css)"')
css_url = CSSRE.search(pages[0][3]).group(1)
css = get(css_url)

# ---- collect every literal cdn URL appearing anywhere -----------------------
URLRE = re.compile(r'https?://[^\s"\'()<>,\\]+')


def clean(u):
    for suf in ("&quot;", "&amp;", ";"):
        while u.endswith(suf):
            u = u[: -len(suf)]
    return u.rstrip('\\')


literals = set()
for _, _, _, html in pages:
    literals.update(clean(m.group(0)) for m in URLRE.finditer(html))
literals.update(clean(m.group(0)) for m in URLRE.finditer(css))


def norm(u):
    "decode %2F so encoded paths resolve, keep the rest encoded"
    return u.replace("%2F", "/").replace("%2f", "/")


def localname(u):
    p = urllib.parse.urlparse(norm(u))
    name = urllib.parse.unquote(p.path.rsplit("/", 1)[-1])
    return re.sub(r'[^A-Za-z0-9._-]+', "-", name)


MEDIA_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".mp4", ".webm",
             ".lottie", ".json", ".ico", ".avif")

mapping = {}   # literal url -> root-relative local path
jobs = []      # (download url, dest abs path)

for u in sorted(literals):
    p = urllib.parse.urlparse(norm(u))
    host, path = p.netloc, p.path
    low = urllib.parse.unquote(path).lower()
    if host == "cdn.prod.website-files.com":
        if path.startswith("/gsap/"):
            rel = "assets/js/gsap/" + localname(u)
        elif low.endswith(".css"):
            rel = "assets/css/site.css"
        elif low.endswith(".js"):
            rel = "assets/js/" + localname(u)
        elif low.endswith(MEDIA_EXT):
            rel = "assets/media/" + localname(u)
        else:
            continue
    elif host == "d3e54v103j8qbb.cloudfront.net":
        rel = "assets/js/jquery-3.5.1.min.js"
    else:
        continue
    mapping[u] = "/" + rel
    jobs.append((norm(u), os.path.join(OUT, rel)))

# ---- google fonts -----------------------------------------------------------
FONTCSS = ("https://fonts.googleapis.com/css2?family=Google+Sans+Flex:wght@300..700"
           "&family=Varela&display=swap")
fontcss = get(FONTCSS)
for fu in sorted(set(re.findall(r'url\((https://fonts\.gstatic\.com/[^)]+)\)', fontcss))):
    name = hashlib.sha1(fu.encode()).hexdigest()[:10] + "-" + fu.rsplit("/", 1)[-1].split("?")[0]
    if not name.endswith(".woff2"):
        name += ".woff2"
    jobs.append((fu, os.path.join(OUT, "assets/fonts", name)))
    fontcss = fontcss.replace(fu, "/assets/fonts/" + name)
open(os.path.join(OUT, "assets/css/fonts.css"), "w", encoding="utf-8").write(fontcss)

# ---- download ---------------------------------------------------------------
seen, uniq = set(), []
for u, d in jobs:
    if d in seen:
        continue
    seen.add(d)
    uniq.append((u, d))

fails = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for dest, status in ex.map(lambda j: fetch(*j), uniq):
        if status.startswith("FAIL"):
            fails.append((dest, status))
print("downloaded %d files, %d failures" % (len(uniq), len(fails)))
for d, s in fails:
    print("  ", os.path.basename(d), s)

# ---- rewrite css ------------------------------------------------------------
for u, rel in mapping.items():
    if rel.startswith("/assets/media/"):
        css = css.replace(u, rel)
open(os.path.join(OUT, "assets/css/site.css"), "w", encoding="utf-8").write(css)

# ---- rewrite each page ------------------------------------------------------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

for path, dest, fixmod, html in pages:
    for u in sorted(mapping, key=len, reverse=True):
        html = html.replace(u, mapping[u])

    # strip SRI / crossorigin now that the files are same-origin
    html = re.sub(r'\s+integrity="[^"]*"', "", html)
    html = re.sub(r'\s+crossorigin="[^"]*"', "", html)

    # swap the Google WebFont loader for the self-hosted stylesheet
    html = html.replace(
        '<script src="https://ajax.googleapis.com/ajax/libs/webfont/1.6.26/webfont.js"'
        ' type="text/javascript"></script>',
        '<link href="/assets/css/fonts.css" rel="stylesheet" type="text/css"/>')
    j = html.find("WebFont.load")
    if j != -1:
        a = html.rfind("<script", 0, j)
        b = html.find("</script>", j) + len("</script>")
        html = html[:a] + html[b:]
    for pre in ("https://fonts.googleapis.com", "https://fonts.gstatic.com",
                "https://cdn.prod.website-files.com"):
        html = html.replace('<link href="%s" rel="preconnect"/>' % pre, "")

    # strip Mixpanel so the local copy never reports to production analytics
    i = html.find("__SV")
    if i != -1:
        a = html.rfind("<script", 0, i)
        b = html.find("</script>", i) + len("</script>")
        html = html[:a] + "<!-- Mixpanel analytics removed in the local copy -->" + html[b:]
    html = html.replace("<!-- Paste this right before your closing </head> tag -->", "")

    full = os.path.join(OUT, dest)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(html)

    left = sorted(set(clean(m.group(0)) for m in URLRE.finditer(html)))
    left = [u for u in left if "w3.org" not in u and u != "https://webflow.com"]
    print("\n%s -> %s" % (path, dest))
    if left:
        print("  external URLs left:", *left, sep="\n    ")
    else:
        print("  no external URLs left")

    if fixmod:
        mod = __import__(fixmod)
        mod.main(full)

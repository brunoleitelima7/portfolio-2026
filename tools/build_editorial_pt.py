"""The pt-BR version of the editorial site.

    python3 tools/build_editorial_pt.py            # write _alt/editorial/pt/...
    python3 tools/build_editorial_pt.py extract    # list new strings to translate

Reads each English editorial page as built (so run it after every editorial
builder) and swaps its visible text, alt text, aria labels and meta for the
translations in i18n/pt-BR/<page>.json, falling back to i18n/pt-BR/common.json
for strings every page shares (menu, footer). Text is matched per text node,
so a heading split by <em> is two entries. Internal links move to the /pt/
twins; links to the current Webflow pages stay as they are. Any string left
untranslated is reported, and kept in English, rather than failing the build.

The live site's own Portuguese pages (/br/home, /br/about, /br/sift,
/br/loadsmart) set the vocabulary: "list stacking", "loadboard",
"transportadoras", "Dores do usuário", "Problema a ser resolvido".
"""
import html as H
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home_alts import ROOT, add_lang_switch  # noqa: E402

PAGES = ["home", "sift", "loadsmart", "cargosense", "terranode", "subjective", "about"]
I18N = os.path.join(ROOT, "i18n", "pt-BR")
ATTRS = ("alt", "aria-label", "title", "placeholder")
# Images with English set in the picture, and their Portuguese versions
# (tools/render_cs_card.py makes the CargoSense card's).
MEDIA = {
    "/assets/media/cargosense-hud-card.jpg": "/assets/media/cargosense-hud-card-pt.jpg",
}


def src_rel(page):
    return "_alt/editorial/index.html" if page == "home" else "_alt/editorial/%s/index.html" % page


def out_rel(page):
    return "_alt/editorial/pt/index.html" if page == "home" else "_alt/editorial/pt/%s/index.html" % page


def strip_switch(doc):
    """Drop the English page's language switch, style and script; the Portuguese ones replace them."""
    doc = re.sub(r'<span class="lang [a-z]+" role="group"[^>]*>(?:<a [^>]*>[A-Z]{2}</a>){2}</span>', "", doc, count=1)
    doc = re.sub(r'<style id="lang-switch">.*?</style>', "", doc, count=1, flags=re.S)
    doc = re.sub(r"<script>\ndocument\.querySelectorAll\('\.lang a.*?</script>", "", doc, count=1, flags=re.S)
    return doc


def translatable(t):
    return bool(re.search(r"[A-Za-zÀ-ÿ]{2}", t)) and not re.fullmatch(r"https?://\S+|\S+@\S+", t)


def segments(doc):
    """Yield (kind, start, end, text) for every translatable text node and attribute."""
    out = []
    pos = 0
    skip = None
    for m in re.finditer(r"<[^>]+>", doc):
        if skip is None and m.start() > pos:
            raw = doc[pos:m.start()]
            text = H.unescape(raw).strip()
            if translatable(text):
                out.append(("text", pos, m.start(), text))
        tag = m.group(0)
        low = tag.lower()
        if skip is None:
            if low.startswith("<script") or low.startswith("<style"):
                skip = "script" if low.startswith("<script") else "style"
            else:
                for am in re.finditer(r'\s(%s)="([^"]*)"' % "|".join(ATTRS), tag):
                    text = H.unescape(am.group(2)).strip()
                    if translatable(text):
                        out.append(("attr", m.start() + am.start(2), m.start() + am.end(2), text))
                if low.startswith("<meta") and re.search(r'name="description"|property="og:', low):
                    cm = re.search(r'\scontent="([^"]*)"', tag)
                    if cm and translatable(H.unescape(cm.group(1))):
                        out.append(("attr", m.start() + cm.start(1), m.start() + cm.end(1), H.unescape(cm.group(1)).strip()))
        elif low.startswith("</" + skip):
            skip = None
        pos = m.end()
    return out


def script_strings(doc):
    """English phrases inside inline scripts (button labels the page script sets)."""
    found = []
    for s in re.findall(r"<script>(.*?)</script>", doc, re.S):
        for a, b in re.findall(r"'([^'\n]{3,80})'|\"([^\"\n]{3,80})\"", s):
            t = a or b
            if re.search(r"[A-Z][a-z]+ [a-z]+", t) and not re.search(r"[{}();=<>]|\\\\", t):
                found.append(t)
    return found


def load(name):
    path = os.path.join(I18N, name + ".json")
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}


def extract():
    os.makedirs(I18N, exist_ok=True)
    common = load("common")
    seen = {}
    for page in PAGES:
        doc = strip_switch(open(os.path.join(ROOT, src_rel(page)), encoding="utf-8").read())
        keys = [t for _, _, _, t in segments(doc)] + script_strings(doc)
        for k in keys:
            seen[k] = seen.get(k, 0) + 1
        data = load(page)
        new = {k: data.get(k, "") for k in dict.fromkeys(keys) if k not in common}
        json.dump(new, open(os.path.join(I18N, page + ".json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print("%-11s %4d strings, %4d to translate" % (page, len(new), sum(1 for v in new.values() if not v)))


def build():
    common = load("common")
    for page in PAGES:
        rel = src_rel(page)
        doc = strip_switch(open(os.path.join(ROOT, rel), encoding="utf-8").read())
        tr = dict(common)
        tr.update({k: v for k, v in load(page).items() if v})
        missing = []
        parts, last = [], 0
        for kind, a, b, text in segments(doc):
            pt = tr.get(text)
            if not pt:
                missing.append(text)
                continue
            raw = doc[a:b]
            if kind == "text":
                lead = raw[:len(raw) - len(raw.lstrip())]
                trail = raw[len(raw.rstrip()):]
                rep = lead + H.escape(pt, quote=False) + trail
            else:
                rep = H.escape(pt, quote=True)
            parts.append(doc[last:a] + rep)
            last = b
        doc = "".join(parts) + doc[last:]
        for en in script_strings(doc):
            if tr.get(en):
                doc = doc.replace("'%s'" % en, "'%s'" % tr[en].replace("'", "\\'")).replace('"%s"' % en, '"%s"' % tr[en])
        for en, pt in MEDIA.items():
            doc = doc.replace('"%s"' % en, '"%s"' % pt)
        # Stats with no words in them are not translated; a decimal multiplier takes a comma.
        doc = re.sub(r"<b>(\d+)\.(\d+)([x×])</b>", r"<b>\1,\2\3</b>", doc)
        doc = doc.replace('<html lang="en"', '<html lang="pt-BR"', 1)
        doc = re.sub(r'href="/_alt/editorial/(?!pt/)', 'href="/_alt/editorial/pt/', doc)
        out = out_rel(page)
        doc = add_lang_switch(doc, out, "pt")
        path = os.path.join(ROOT, out)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(doc)
        note = (", %d left in English: %s" % (len(missing), "; ".join(sorted(set(missing))[:6]))) if missing else ""
        print("wrote %s (%d KB)%s" % (out, len(doc.encode()) // 1024, note))


if __name__ == "__main__":
    extract() if sys.argv[1:] == ["extract"] else build()

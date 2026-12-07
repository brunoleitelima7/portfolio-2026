#!/usr/bin/env python3
"""Shared machinery for the per-page fix modules.

Each page module supplies its own COPY and ALT lists and calls apply(). The
style block is the same on every page, so it lives here.

Copy changes are exact (old, new) pairs, which doubles as the list to port back
into Webflow. A pair that no longer matches raises an error rather than passing
silently, so if Webflow republishes with different wording you find out here.
"""
import re, sys

STYLE = """<style id="case-study-fixes">
/* Breadcrumb was #1D2124 on #353E47, a contrast ratio of 1.49:1. */
.breadcrumb-wrapper .text-block { color: rgba(255,255,255,.6); }
/* The takeaway cards centred paragraphs of 180+ characters. Aligning the whole
   card keeps the icon with the heading instead of floating mid-width. */
.insight-box.marginless { text-align: left; }
/* Webflow's badge, injected at runtime by the JS rather than present in the
   HTML, so it has to go this way. Local copy only: on the live site the badge
   is tied to the plan and hiding it with CSS would break Webflow's terms. */
.w-webflow-badge { display: none !important; }
/* Background videos autoplay. Hold still for anyone who asks us to. */
@media (prefers-reduced-motion: reduce) {
  .w-background-video > video { display: none; }
}
</style>"""


# Applied to every mirrored page. The footer is identical across all of them, and
# CargoSense, TerraNode and Subjective are authored locally rather than mirrored,
# so Webflow has no link to any of them. Webflow's footer carries a dead
# "subjective (soon)" placeholder; it becomes the real link, and the other two go
# ahead of it. Subjective stays last because it is the unreleased one.
COMMON = [
    ('<a href="#" class="lynx-link-footer-large-white">subjective (soon)</a>',
     '<a href="/work/cargosense" class="lynx-link-footer-large-white">CargoSense</a>'
     '<a href="/work/terranode" class="lynx-link-footer-large-white">TerraNode</a>'
     '<a href="/work/subjective" class="lynx-link-footer-large-white">Subjective</a>'),
]


def apply(page, copy_pairs, alt_pairs, label):
    html = open(page, encoding="utf-8").read()
    changed = []

    # Some pairs rewrite text an earlier pair produced, so this only runs
    # cleanly against a fresh mirror. The injected style block marks a page
    # that has already been through here.
    if 'id="case-study-fixes"' in html:
        print("  %s: already fixed, run mirror.py to rebuild" % label)
        return

    for old, new in list(COMMON) + list(copy_pairs):
        n = html.count(old)
        if n == 0:
            sys.exit("%s: no longer matches, check the live copy:\n  %r" % (label, old[:90]))
        html = html.replace(old, new)
        changed.append("copy   x%d  %s" % (n, old[:60].replace("\n", " ")))

    for frag, alt in alt_pairs:
        pat = re.compile(r'(<img[^>]*src="[^"]*' + re.escape(frag) + r'[^"]*"[^>]*?)alt=""')
        html, n = pat.subn(lambda m: m.group(1) + 'alt="%s"' % alt.replace('"', "&quot;"), html)
        if n:
            changed.append("alt    x%d  %s" % (n, frag))

    # The first "</head>" in the source sits inside a comment, so anchor to the
    # real one that closes the document head.
    i = html.rfind("</head>")
    html = html[:i] + STYLE + html[i:]
    changed.append("style      injected case-study-fixes block")

    open(page, "w", encoding="utf-8").write(html)
    print("  %s: %d changes" % (label, len(changed)))
    for c in changed:
        print("    " + c)

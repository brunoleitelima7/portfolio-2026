#!/usr/bin/env python3
"""Copy and alt-text edits for the homepage.

Applied by mirror.py after it rewrites the page from Webflow. Every pair below
is an exact old/new string, so this file is also the list of changes to port
back into Webflow by hand.

The content problems on this page are contradictions with the About page and the
case studies, so they need Bruno's answer rather than a guess. They are listed in
REVIEW.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixes_common

# The Subjective card, which stays last because it is the unreleased one. Used
# as the anchor to insert the locally authored cards in front of.
SUBJECTIVE = ('<a data-w-id="637b5245-2d91-0f2c-eab4-d4c663442342" href="#" '
              'class="feature-card subjective w-inline-block">')

# The case studies written here rather than in Webflow, so the Selected Work
# grid has no card for them. In the order they should appear, which is the
# order they go in ahead of Subjective.
AUTHORED = [
    dict(href="/work/cargosense",
         title='<strong>CargoSense:</strong> The Record Was the Product',
         tags=["RESEARCH", "UI/UX DESIGN", "MOBILE + WEB"],
         img="cargosense-hud-map.png",
         alt="CargoSense fleet view showing active shipments on a map"),
    dict(href="/work/terranode",
         title='<strong>TerraNode:</strong> The Mock Is the Spec',
         tags=["DESIGN SYSTEMS", "UI/UX DESIGN", "DESIGN ENGINEERING"],
         img="terranode-project-overview.png",
         alt="The TerraNode project overview, with collection counts, the "
             "project area and recent activity"),
]


def authored_card(html, href, title, tags, img, alt):
    """Clone the Loadsmart work card and retarget it at a local case study.

    Cloning rather than hand-writing keeps the icon, the hover shape and the
    class list identical to the cards either side of it. In Webflow this is one
    duplicated component, so the port is a copy-paste there too.
    """
    i = html.find('href="/work/loadsmart" class="feature-card')
    if i == -1:
        sys.exit("fixes_home: could not find the Loadsmart work card to clone")
    card = html[html.rfind("<a ", 0, i):html.find("</a>", i) + 4]

    # Drop the interaction id. Reusing it would bind Loadsmart's hover animation
    # to every card carrying it at once, so these sit still on hover until
    # Webflow gives each one an interaction of its own.
    card = re.sub(r'\sdata-w-id="[^"]*"', "", card, count=1)
    card = card.replace('href="/work/loadsmart"', 'href="%s"' % href)
    card = re.sub(r'<h2 class="heading-3">.*?</h2>',
                  '<h2 class="heading-3">%s</h2>' % title, card,
                  count=1, flags=re.S)

    pills = "".join(
        '<div class="section-title topic centered"><div>%s<br/></div>'
        '<div class="section-title-bg"></div></div>' % t for t in tags)
    card = re.sub(r'<div class="div-block-3">.*?</div></div><div style',
                  '<div class="div-block-3">%s</div></div><div style' % pills,
                  card, count=1, flags=re.S)

    # One flat asset each, so no srcset. Same displayed width as the neighbours.
    card = re.sub(
        r'<img [^>]*class="preview-image"/>',
        '<img src="/assets/media/%s" loading="lazy" width="660" '
        'alt="%s" class="preview-image"/>' % (img, alt),
        card, count=1)
    return card


COPY = [
    # The footer is shared across every page and carries both typos.
    ('class="lynx-link-footer-large-white">SIft</a>',
     'class="lynx-link-footer-large-white">Sift</a>'),
    ('class="lynx-link-footer-large-white">Dribble</a>',
     'class="lynx-link-footer-large-white">Dribbble</a>'),

    # The Subjective card's icon ships with empty width/height attributes,
    # which throws two console errors on every load. CSS already sizes it to
    # 18px via .section-title-icon.smaller, so the attributes only add noise.
    ('<svg xmlns="http://www.w3.org/2000/svg" height="" viewBox="0 -960 960 960" '
     'width="" fill="#FFFFFF">',
     '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -960 960 960" fill="#FFFFFF">'),
]

# The app is still unreleased, so the tag keeps its hourglass and says so,
# but the card now opens a case study rather than nothing.
SUBJECTIVE_LINK = [
    (SUBJECTIVE, SUBJECTIVE.replace('href="#"', 'href="/work/subjective"')),
    ('<div>SOON<br/></div>', '<div>IN PROGRESS<br/></div>'),
]

ALT = [
    ("bruno-logo.svg", "Bruno Leite"),
    ("_a285dde5fb8cc4ee6b181d16034", "The REISift CRM"),
    ("LoadboardHero", "The redesigned Loadsmart carrier load board"),
]


def main(page=None):
    page = page or os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
    html = open(page, encoding="utf-8").read()

    # The locally authored case studies have no card in Webflow's Selected Work
    # grid. Build one each from the Loadsmart card and slot them in ahead of
    # Subjective, in AUTHORED order.
    # The test is for a work *card*, not for the href: fixes_common already puts
    # both hrefs in the footer, so checking the href alone would see a page that
    # has the links and no cards as already done.
    copy = list(COPY)
    if SUBJECTIVE in html:
        new = "".join(
            authored_card(html, **spec) for spec in AUTHORED
            if '<a href="%s" class="feature-card' % spec["href"] not in html)
        if new:
            copy.append((SUBJECTIVE, new + SUBJECTIVE))

    # Subjective's card ships in Webflow pointing at "#" with a SOON tag. Its
    # case study now lives at /work/subjective (built by build_subjective.py).
    # These run after the insertion above, which still needs the "#" anchor.
    copy += SUBJECTIVE_LINK

    fixes_common.apply(page, copy, ALT, "home")


if __name__ == "__main__":
    main()

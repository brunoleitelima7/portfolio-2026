"""The About page in the editorial alt style.

Writes _alt/editorial/about/index.html. The copy is the mirrored /sobre page's,
word for word; the "Selected work" list reuses the case summaries from the
editorial homepage. Build it after the homepages:

    python3 tools/build_home_alts.py
    python3 tools/build_subjective_alts.py
    python3 tools/build_loadsmart_alts.py
    python3 tools/build_about_alts.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home_alts import (EMAIL, LINKEDIN, BEHANCE, ARROW, NE, head, JS_A, write, CASES,  # noqa: E402
                             TIMELINE_CSS, TIMELINE_JS, experience_timeline)
from build_loadsmart_alts import CSS as CSS_LS  # noqa: E402

DESC = ("About Bruno Leite: a product designer from Recife, Pernambuco, with over 15 years creating "
        "digital products.")

# --------------------------------------------------------------------------
# Copy, from sobre/index.html
# --------------------------------------------------------------------------

ABOUT = [
    "Solving problems through design is what gets me out of bed. I’m obsessed with that "
    "moment when a solution clicks into place and you can feel it’s right.",
    "I’m a prototype fanatic. I’ll sketch on napkins, build paper mockups, code "
    "JavaScript prototypes, or dive into SwiftUI if that’s what it takes to test an idea. "
    "Prototyping is how I think through problems: the faster I can get something in front "
    "of people, the faster I learn what actually works.",
    "I cook a bit of everything, from mean burgers to fresh homemade pasta, and I love baking "
    "cakes. I play guitar and piano, anything from metal to Brazilian pagode. Both taught me the "
    "same thing design does: get the fundamentals right, then keep refining until it feels "
    "effortless.",
]
EXPERIENCE = [
    ("TerraNode", "Product Designer", "2026–now",
     "Designing a map-based field data platform alongside two engineers: the web app, the "
     "Android field app and the design system underneath. Design and front-end "
     "implementation, with the mocks living in the product’s repository and shipping as code."),
    ("REISift", "Lead Designer", "2020–2025",
     "Started in 2020 as the company’s first designer, part time and as a consultant, and went "
     "full time in 2022. Built the product from a single-feature list tool into a complete CRM "
     "platform, handling everything from branding to UI/UX and working directly with engineering "
     "and customer teams through the company’s acquisition in July 2025."),
    ("Loadsmart", "Senior Designer, then Lead Designer", "2019–2022",
     "Started as Senior Designer and grew into the Lead role, shipping major products including the "
     "mobile app and loadboard. Helped scale the design team by establishing hiring processes, "
     "creating team ceremonies, and building the foundation for data-driven design decisions."),
    ("CargoSense", "Product Designer (contract)", "2019",
     "A contract of about six months as the only designer on a cold-chain platform for temperature-controlled "
     "pharmaceuticals and live animals in transit. Designed the sensor app and the dashboard around "
     "a record of where custody broke, and in whose window."),
    ("Guava", "Senior Designer", "",
     "Senior Designer at this Recife software house, on client projects for the US and "
     "Brazilian markets, alongside a talented team."),
    ("Bemind", "Senior Designer", "",
     "Worked at this Recife-based company in the Porto Digital tech hub, delivering projects for "
     "international clients like Copa Airlines and major Pernambuco brands including Porto Digital itself, Moura "
     "Baterias, and Pitú."),
    ("Earlier work", "Ad agencies and a software studio", "",
     "Before Bemind, I worked at several smaller ad agencies and at a small local software studio."),
]
FACTS = [
    ("Based in", "Florianópolis, Brazil"),
    ("From", "Recife, Pernambuco"),
    ("Experience", "15+ years creating digital products"),
    ("Practice", "Design + front-end, prototyping in whatever medium the problem needs"),
    ("Outside of design", "Cooking, guitar and piano"),
]


CSS = CSS_LS + """
.crumb.about::before { background: var(--green); }
.ov .lead:first-of-type { color: var(--ink); }
.about-stmt p { max-width: 26em; }

/* Selected work: one row per case, linking to its editorial version. */
.worklist { list-style: none; margin: 0; padding: 0; border-bottom: 1px solid var(--line); }
.worklist a { display: grid; grid-template-columns: 56px minmax(0, 1fr) minmax(0, 1.1fr) 40px; gap: 16px 40px; align-items: baseline; padding: clamp(24px, 2.8vw, 36px) 0; border-top: 1px solid var(--line); text-decoration: none; }
.worklist small { font: 500 12px/1 var(--mono); letter-spacing: .1em; color: var(--mute); }
.worklist b { font-weight: 500; font-size: clamp(28px, 3vw, 44px); letter-spacing: -.03em; line-height: 1.05; transition: color .2s; }
.worklist span { color: var(--ink-2); font-size: 16px; }
.worklist em { display: block; margin-top: 6px; font: 500 11px/1.4 var(--mono); font-style: normal; letter-spacing: .12em; text-transform: uppercase; color: var(--mute); }
.worklist i { justify-self: end; transition: transform .25s; }
.worklist a:hover b { color: var(--ink-2); }
.worklist a:hover i { transform: translate(3px, -3px); }
@media (max-width: 767px) {
  .worklist a { grid-template-columns: 36px minmax(0, 1fr) 24px; gap: 8px 12px; }
  .worklist span { grid-column: 2; }
  .worklist i { grid-row: 1; grid-column: 3; }
}
"""


def build():
    o = []
    a = o.append
    a(head("About – Bruno Leite (alt: editorial)", DESC, CSS + TIMELINE_CSS, "#E7E7DB"))
    a('<body>')
    a('<header class="wrap hd"><a class="brand" href="/_alt/editorial/"><i></i>Bruno Leite</a>'
      '<nav class="nav"><a href="/_alt/editorial/#work">Work</a>'
      '<a href="/_alt/editorial/about/" aria-current="page">About</a>'
      '<a class="btn" href="' + EMAIL + '">Email me<span>' + ARROW + '</span></a></nav></header>')

    # ---- hero
    a('<section class="wrap hero"><div><div class="crumb about"><a href="/_alt/editorial/">Home</a>'
      '<span>/</span><span>About</span></div>'
      '<h1>A product designer <em>from Recife, Pernambuco.</em></h1></div>'
      '<div><p>I’ve spent over 15 years creating digital products, most of them B2B and SaaS.</p>'
      '<a class="btn" href="' + EMAIL + '">Get in touch<span>' + ARROW + '</span></a>'
      '<div class="meta"><span>Florianópolis, Brazil</span><span>Design + front-end</span></div>'
      '</div></section>')

    # ---- about
    a('<section class="wrap ov" id="about"><div>'
      '<div class="label label--green" style="margin-bottom:32px">About me</div>' +
      ''.join('<p class="lead">' + p + '</p>' for p in ABOUT[:2]) + '</div>'
      '<div><div class="label" style="margin-bottom:32px">In short</div><div class="tbl">' +
      ''.join('<div><small>' + k + '</small><span>' + v + '</span></div>' for k, v in FACTS) +
      '</div></div></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap stmt long about-stmt">'
      '<div class="label label--green">Outside of design</div><p>' + ABOUT[2] + '</p></div></section>')

    # ---- experience
    a('<section class="wrap sec" id="experience"><div class="label label--green">Experience</div>'
      '<div class="sec-head"><h2>Where I’ve <em>worked.</em></h2>'
      '<p>From Recife ad agencies and studios to US SaaS companies.</p></div>')
    a(experience_timeline(EXPERIENCE))
    a('</section>')

    # ---- selected work
    a('<section class="wrap sec" id="work"><div class="label label--green">Selected work</div>'
      '<div class="sec-head"><h2>Five case <em>studies.</em></h2>'
      '<p>From a real estate CRM that was acquired to an iOS app I am building alone.</p></div>'
      '<ol class="worklist">')
    for i, c in enumerate(CASES):
        a('<li><a href="' + c["href"] + '"><small>%02d</small><b>' % (i + 1) + c["name"] + '</b>'
          '<span>' + c["title"] + '<em>' + c["kind"] + '</em></span><i>' + NE + '</i></a></li>')
    a('</ol></section>')

    a('<footer class="dark ft"><div class="wrap">'
      '<div class="label label--green" style="color:var(--on-dark-mute);margin-bottom:32px">Get in touch</div>'
      '<h2>Got a problem <em>worth solving?</em></h2>'
      '<a class="btn btn--light" href="' + EMAIL + '">bruno@bleite.work<span>' + ARROW + '</span></a>'
      '<div class="cols"><div><small>Based in</small>Florianópolis, Brazil<br/>From Recife, Pernambuco</div>'
      '<div><small>This page</small><a href="/sobre">Current version</a></div>'
      '<div><small>Pages</small><a href="/_alt/editorial/">Alt home: editorial</a></div>'
      '<div><small>Elsewhere</small><a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a></div></div>'
      '<div class="fine">© 2026 Bruno Leite</div></div></footer>')
    a('<script>' + JS_A + TIMELINE_JS + '</script></body></html>')
    return ''.join(o)


if __name__ == "__main__":
    write("_alt/editorial/about/index.html", build())

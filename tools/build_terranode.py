#!/usr/bin/env python3
"""Compose the TerraNode case study from the site's own components.

    python3 tools/build_terranode.py

Like CargoSense, this page is authored here rather than mirrored from Webflow.
It uses the classes and section icons site.css already ships, so it sits
alongside Loadsmart and Sift without adding styles.

The section icons are lifted out of the mirrored Loadsmart page by their label
rather than retyped, so they stay identical to the rest of the site. Run
tools/mirror.py first if work/loadsmart/ is missing.

Deliberately omitted from the Webflow markup: data-w-id attributes,
style="opacity:0" and the lottie embed. Those drive per-page Webflow
interactions keyed to a page id this page does not have, and without them the
elements would stay invisible.

Everything on this page is drawn from two repositories, terranode-backend and
terranode-android: their product and engineering docs, their OpenSpec specs,
and the commit history. What it does not have is outcome data, and the page
says so rather than inventing any. See REVIEW.md for what still needs Bruno.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DONOR = os.path.join(ROOT, "work/loadsmart/index.html")
OUT = os.path.join(ROOT, "work/terranode/index.html")

donor = open(DONOR, encoding="utf-8").read()


# Map every section icon in the donor page to its label, in one pass. Searching
# per label instead would let the non-greedy svg capture stretch across whole
# page chunks to reach a later label.
_ICONS = {
    m.group(2).replace("\xa0", " "): m.group(1)
    for m in re.finditer(
        r'<div class="section-title-icon w-embed">(<svg[^>]*>.*?</svg>)</div>'
        r'<div>([^<]*)<br/></div>', donor, re.S)
}


def icon(label):
    """The 24px section-title svg the donor page uses next to `label`."""
    if label not in _ICONS:
        sys.exit("build_terranode: no section icon for %r, have %s"
                 % (label, sorted(_ICONS)))
    return _ICONS[label]


def pill(label, icon_label=None):
    return ('<div class="section-title"><div class="section-title-icon w-embed">%s</div>'
            '<div>%s<br/></div><div class="section-title-bg"></div></div>'
            % (icon(icon_label or label), label))


def statement(label, heading):
    """The full-width darker band the site uses for its How-might-we moment."""
    return ('<section class="section-overview darker"><div class="container">'
            '<div class="statement-wrapper"><div class="insight-header">%s<br/></div>'
            '<h4 class="heading-3">%s<br/></h4></div></div></section>' % (label, heading))


def img(src, alt, cls="image-container", width=None):
    """`width` caps tall assets, the way the donor page caps its flow diagram."""
    w = ' width="%d"' % width if width else ""
    return ('<div class="%s"><img src="/assets/media/%s" loading="lazy"%s alt="%s"/></div>'
            % (cls, src, w, alt))


def box(header, body, cls="insight-box"):
    return ('<div class="%s"><div class="insight-header">%s<br/></div>'
            '<div>%s</div></div>' % (cls, header, body))


def takeaway(header, body):
    """The wider four-up card the outcome section uses."""
    return ('<div class="insight-box marginless"><div class="insight-header m-bottom">%s'
            '<br/></div><div class="copy-regular-h">%s</div></div>' % (header, body))


HEAD = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>
<title>TerraNode</title>
<meta content="TerraNode" property="og:title"/>
<meta content="TerraNode" name="twitter:title"/>
<meta content="Designing a GIS field-data platform from inside its own repository: the mock is the spec." name="description"/>
<meta content="width=device-width, initial-scale=1.0, viewport-fit=cover" name="viewport"/>
<meta name="theme-color" content="#161616"/>
<link href="/assets/css/site.css" rel="stylesheet" type="text/css"/>
<link href="/assets/css/fonts.css" rel="stylesheet" type="text/css"/>
<link href="/assets/media/69714a305494104e9be1d7fe_favicon.png" rel="shortcut icon" type="image/x-icon"/>
<link href="/assets/media/69714a65d523e4c358bef6ad_webclip.png" rel="apple-touch-icon"/>
<script type="text/javascript">!function(o,c){var n=c.documentElement,t=" w-mod-";n.className+=t+"js",("ontouchstart"in o||o.DocumentTouch&&c instanceof DocumentTouch)&&(n.className+=t+"touch")}(window,document);</script>
<style id="case-study-fixes">
.breadcrumb-wrapper .text-block { color: rgba(255,255,255,.6); }
.insight-box.marginless { text-align: left; }
.w-webflow-badge { display: none !important; }
@media (prefers-reduced-motion: reduce) { .w-background-video > video { display: none; } }
</style>
</head>'''

NAV = '''<div data-animation="default" data-collapse="tiny" data-duration="400" data-easing="ease" data-easing2="ease" role="banner" class="navbar w-nav"><div class="nav-wrapper"><a href="/" class="link-block w-inline-block"><img src="/assets/media/687d36ffaf47bc39dbb82896_bruno-logo.svg" loading="lazy" alt="Bruno Leite" class="image-2"/></a><nav role="navigation" class="nav-menu-wrapper w-nav-menu"><div class="div-block-10"><a href="/" class="nav-link">Work</a><a href="/sobre" class="nav-link">About</a></div></nav><div class="div-block-11"><a href="/" class="nav-link-2">Work</a><a href="/sobre" class="nav-link-2">About</a></div></div></div>'''

FOOTER = '''<section class="section-2"><div class="container"><div class="w-layout-grid lynx-grid-footer-dark"><div class="lynx-block-footer"><img src="/assets/media/687d36ffaf47bc39dbb82896_bruno-logo.svg" loading="lazy" alt="Bruno Leite" class="lynx-logo-footer"/></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Quick Links</div><a href="/" class="lynx-link-footer-large-white">Home</a><a href="/sobre" class="lynx-link-footer-large-white">About Me</a></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Work</div><a href="/work/sift" class="lynx-link-footer-large-white">Sift</a><a href="/work/loadsmart" class="lynx-link-footer-large-white">Loadsmart</a><a href="/work/cargosense" class="lynx-link-footer-large-white">CargoSense</a><a href="/work/terranode" aria-current="page" class="lynx-link-footer-large-white w--current">TerraNode</a><a href="/work/subjective" class="lynx-link-footer-large-white">Subjective</a></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Follow</div><a href="https://www.linkedin.com/in/brunoleitelima/" class="lynx-link-footer-large-white">Linkedin</a><a href="https://www.behance.net/brunoleite" class="lynx-link-footer-large-white">behance</a></div></div></div></section>
<script src="/assets/js/jquery-3.5.1.min.js" type="text/javascript"></script>
<script src="/assets/js/webflow.schunk.36b8fb49256177c8.js" type="text/javascript"></script>
<script src="/assets/js/webflow.schunk.c42549641b7d4501.js" type="text/javascript"></script>
<script src="/assets/js/webflow.eb33c478.034d6ce532490e7b.js" type="text/javascript"></script>'''


def build():
    P = []
    a = P.append

    a(HEAD)
    a('<body class="body-3">')
    a(NAV)

    # ---------------- hero ----------------
    a('<section class="section-hero"><div class="container">'
      '<div class="breadcrumb-wrapper"><div class="text-block">Case Studies</div>'
      '<div>/</div><div class="text-block-2">TERRANODE</div></div>'
      '<div class="hero-title"><h1 class="heading-2"><strong>TerraNode: </strong>'
      'The Mock Is the Spec</h1></div>'
      + img("terranode-project-overview.png",
            "TerraNode project overview: collection counts, the project area and "
            "recent activity")
      + '</div></section>')

    # ---------------- overview ----------------
    a('<section class="section-overview"><div class="container">'
      '<div class="div-block"><h2 class="heading-5">Designing a Field-Data Platform '
      'From Inside Its Own Repository</h2></div>'
      '<div class="grid-2-horizontal"><div>'
      '<h3 class="heading-3">Overview</h3>'
      '<div class="copy-regular-h">TerraNode is a map-based field data platform. An '
      'organization builds catalogs of the geographic data it holds, forms for what it '
      'needs to record, and projects that join an area, layers, forms and a team. The '
      'team collects offline on Android. The data comes back when there is '
      'signal.<br/><br/>Three surfaces: a web app for the people who configure the work, '
      'an Android app for the people who do it, an API for the people who automate around '
      'both.<br/></div>'
      '<div class="insight-box border m-bottom"><div class="insight-header">PROBLEM TO '
      'SOLVE<br/></div><div class="smaller-copy">Screens whose behaviour is a live map, '
      'not a layout. Find a way to specify an interface that can be run and tested, and '
      'that cannot drift from what ships.</div></div>'
      '</div><div class="div-block-2">'
      '<div class="overview-row"><div class="overview-bio-header">Role</div>'
      '<div class="copy-regular-h">Product designer. Design and front-end implementation.</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Responsibilities</div>'
      '<div class="copy-regular-h">Design system, web app, field app. Designs ship as '
      'code.</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Collaborators</div>'
      '<div class="copy-regular-h">Two engineers.</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Timeline</div>'
      '<div class="copy-regular-h">July 2026 to now. Ongoing.</div></div>'
      '</div></div></div></section>')

    # ---------------- the problem ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE PROBLEM", "IDEATION") +
      '<h4 class="heading-5">A Picture Cannot Hold a Map<br/></h4>'
      '<div class="copy-regular-h">These screens do not lay out. They behave. Styling a '
      'GIS layer means classifying twenty-seven values and watching the map repaint '
      'underneath. A field form renders from a schema, with questions that open and close '
      'as the ones above them are answered.<br/><br/>A design file can draw the panel. It '
      'cannot tell you whether a control that holds state changes anything on the '
      'map.<br/></div>'
      '</div></div></div></section>')

    a(statement("THE REFRAME",
                "The deliverable stopped being a file that described a screen. "
                "It became a screen."))

    # ---------------- context ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("CONTEXT", "USER JOURNEY") +
      '<h4 class="heading-5">Three Surfaces, Two Engineers<br/></h4></div>'
      '<div class="grid-4 horizontal">'
      + box("1 WHO CONFIGURES",
            "Managers and editors in the web app. Catalogs, forms, projects, and the "
            "follow-up once data starts arriving.")
      + box("2 WHO COLLECTS",
            "Field teams on Android, usually with no signal. The only surface that "
            "produces data.")
      + box("3 WHO AUTOMATES",
            "A CLI and an API, for scripted imports and for reading the data back out "
            "in QGIS.")
      + '</div>'
      '<div class="statement-wrapper"><div class="copy-regular-h m-top">At two engineers, '
      'a design that needs translating is a design that waits. So I stopped handing work '
      'over and started landing it: 242 of the web repository&#x27;s 567 commits are mine, '
      'and 44 of the Android app&#x27;s 201.<br/></div></div>'
      '</div></div></section>')

    # ---------------- the practice ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE PRACTICE", "RESEARCH") +
      '<h4 class="heading-5">Mocks<br/></h4>'
      '<div class="copy-regular-h">A mock is a working screen built from the product&#x27;s '
      'own design system, on fixture data. Not a prototype in a design tool — the same '
      'components the app ships, the same tokens, the same MapLibre engine on the same '
      'basemaps. Six exist so far.<br/></div></div>'
      '<div class="grid-4 horizontal">'
      + box("1 THE MAP IS THE PROOF",
            "Every control repaints MapLibre. One that changes nothing is visible as "
            "such.")
      + box("2 THE NUMBERS AGREE",
            "Counts and chart geometry are tested helpers, so the tab and the donut "
            "cannot disagree.")
      + box("3 THE HARD CASES GET BUILT",
            "A switcher runs the layer picker through an empty org, a failed connection, "
            "a slow network.")
      + box("4 THE BASELINE IS MEASURED",
            "A script measures the screen in the browser and checks it against a stored "
            "baseline.")
      + '</div>'
      '<div class="statement-wrapper"><div class="copy-regular-h m-top">Each one carries a '
      '<em>SOURCE.md</em>: what diverged from the design, the decisions taken, the open '
      'questions, the API it would need. The styling screen&#x27;s runs to 742 lines, '
      'because it is the only place that reasoning exists.<br/><br/>Then the mock gets '
      'deleted once its screen ships. Two versions of one interaction drift, and the mock '
      'is the one nobody re-checks.<br/></div></div>'
      '<div class="grid-2-horizontal _50-50">'
      + img("terranode-point-review.png", "The project review queue: points awaiting "
            "review, the selected point's answers, and validate or reject")
      + img("terranode-form-builder.jpg", "The form builder: a field-type palette, the "
            "form being assembled, and the selected field's properties")
      + '</div>'
      '<div class="statement-wrapper"><div class="caption">Two screens argued out as mocks '
      'before anyone wrote a query. Underneath both, a thirty-seven component design '
      'system with generated tokens and a dark theme that reaches the basemap.</div></div>'
      '</div></div></section>')

    a(statement("WHY IT PAYS",
                "A design file is a claim. A mock is the claim already tested."))

    # ---------------- the finding ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE FINDING", "FINAL DESIGN") +
      '<h4 class="heading-5">What the Live Map Said That a Canvas Could Not<br/></h4></div>'
      + img("terranode-catalog-styles.jpg",
            "The catalog Estilos tab: the FUNAI indigenous lands layer on a live map of "
            "Brazil, categorised by state, with the symbology panel listing its classes")
      + '<div class="statement-wrapper"><div class="caption">Twenty-seven classes drawn '
      'from one field, repainting live as the panel is edited.</div></div>'
      '<div class="grid-2-horizontal _50-50"><div>'
      '<h3 class="heading-3">It asks the scope before the colour<br/></h3>'
      '<div class="copy-regular-h">Click a feature and the inspector asks what the change '
      'reaches: this feature, its class, or the layer. On a canvas a colour picker is a '
      'colour picker. On a live map with twenty-seven classes, clicking one polygon is '
      'ambiguous.<br/></div>'
      '</div><div>'
      '<h3 class="heading-3">And the answer had nowhere to go<br/></h3>'
      '<div class="copy-regular-h">The style recipe holds a single symbol, a categorised '
      'classification or a graduated one. It has no room for an exception.<br/><br/>A '
      'backend gap, found by a designer, in a screen nobody had built.<br/></div>'
      '</div></div>'
      '</div></div></section>')

    # ---------------- the field app ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE FIELD APP", "USER TESTING") +
      '<h4 class="heading-5">Two Cuts of the Same Form<br/></h4>'
      '<div class="copy-regular-h">The question is not what to ask — the backend compiles '
      'the form. It is how to walk someone through thirty-one questions while they stand '
      'on the shoulder of a highway.<br/><br/>A section to a screen, or one question to a '
      'screen? I could not tell from a desk. So both shipped, derived from one schema, so '
      'they provably ask the same thirty-one questions and any difference a collector '
      'notices is the walk.<br/></div></div>'
      '<div class="grid-2-horizontal _50-50">'
      + img("terranode-mobile-collect.png",
            "The field app collecting a point: coordinates, then the form's questions in "
            "cards, with Salvar Ponto pinned at the bottom",
            "image-container relative center transparent last", width=270)
      + img("terranode-mobile-sync.png",
            "The field app's sync screen: a progress ring, points listed by project with "
            "their state, and a bar showing how many are pending",
            "image-container relative center transparent last", width=270)
      + '</div>'
      '<div class="statement-wrapper"><div class="caption">Collecting a point, and the '
      'send that has to explain itself.</div></div>'
      '<div class="grid-4 horizontal">'
      + box("1 A LONE QUESTION OWNS THE PAGE",
            "Type, inset, corner and touch target read from one scale with two values: "
            "the card&#x27;s, and the page&#x27;s.")
      + box("2 A SWITCH CANNOT SAY &quot;UNANSWERED&quot;",
            "Alone on a page, a boolean offers both answers. A switch at Não reads the "
            "same whether it was chosen or never touched.")
      + box("3 AN ARBITRARY CAP",
            "Six options hid in a menu while eight checkboxes sat open. The line was a "
            "constant: five. It became a judgement about room.")
      + box("4 A FAILED SEND LOOKED LIKE A DEAD BUTTON",
            "A refused send left the count unchanged, so the bar redrew itself identical. "
            "Now it says so, in red, with the retry beside it.")
      + '</div>'
      '</div></div></section>')

    a(statement("THE LESSON",
                "You can design a form for a desk. You cannot design one for a highway "
                "shoulder without going to one."))

    # ---------------- outcome ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("OUTCOME", "IMPACT") +
      '<h4 class="heading-5">What Is Running, and What I Cannot Tell You Yet<br/></h4>'
      '<div class="copy-regular-h">The platform runs. Web app, Android app, design system '
      'and offline pipeline all ship, and every screenshot here is the product rather than '
      'a mockup of it.<br/><br/>What I do not have is outcome data. Four months in, no '
      'adoption figures and no task times. The two form walks went out to be decided and '
      'the decision is not in. What I would measure, in order:<br/></div></div>'
      '<div class="grid-4 tight _4">'
      + takeaway("WHICH WALK WINS",
                 "Completion time and abandon rate between the two cuts. The experiment "
                 "is already in the field; it needs a number attached.")
      + takeaway("HOW LONG A POINT SITS ON A PHONE",
                 "From collection to the server having it. Every offline decision in the "
                 "app is a bet on this number.")
      + takeaway("WHAT A MOCK COSTS",
                 "How far a shipped screen drifts from its mock, and whether the handoff "
                 "document actually got read.")
      + takeaway("GAPS FOUND BEFORE BUILD",
                 "The inspector found a hole in the data model inside a screen nobody had "
                 "built. That should be countable, not anecdotal.")
      + '</div>'
      '<div class="statement-wrapper"><div class="copy-regular-h m-top">That last one is '
      'the test of everything here. One good catch does not settle it. A count '
      'would.<br/></div></div>'
      '</div></div></section>')

    a(FOOTER)
    a("</body></html>")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write("".join(P))
    print("wrote %s (%d KB)" % (os.path.relpath(OUT, ROOT), len(open(OUT).read()) // 1024))


if __name__ == "__main__":
    build()

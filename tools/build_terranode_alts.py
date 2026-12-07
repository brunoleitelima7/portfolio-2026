"""The TerraNode case study in the editorial alt style.

Writes _alt/editorial/terranode/index.html. The copy is /work/terranode's
(tools/build_terranode.py), word for word; only the layout changes. It reuses
the editorial stylesheet from tools/build_subjective_alts.py and a few blocks
from the Loadsmart one, so build it last:

    python3 tools/build_home_alts.py
    python3 tools/build_subjective_alts.py
    python3 tools/build_loadsmart_alts.py
    python3 tools/build_terranode_alts.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home_alts import EMAIL, LINKEDIN, BEHANCE, ARROW, head, JS_A  # noqa: E402
from build_subjective_alts import write  # noqa: E402
from build_loadsmart_alts import CSS as CSS_LS, img, paras  # noqa: E402

DESC = "Designing a GIS field-data platform from inside its own repository: the mock is the spec."

# --------------------------------------------------------------------------
# Copy, from tools/build_terranode.py
# --------------------------------------------------------------------------

OVERVIEW = [
    "TerraNode is a map-based field data platform. An organization builds catalogs of the "
    "geographic data it holds, forms for what it needs to record, and projects that join an "
    "area, layers, forms and a team. The team collects offline on Android. The data comes back "
    "when there is signal.",
    "Three surfaces: a web app for the people who configure the work, an Android app for the "
    "people who do it, an API for the people who automate around both.",
]
PROBLEM = ("Screens that behave like a live map. Find a way to specify an interface that can be "
           "run and tested, and that cannot drift from what ships.")
META = [
    ("Role", "Product designer. Design and front-end implementation."),
    ("Responsibilities", "Design system, web app, field app. Designs ship as code."),
    ("Collaborators", "Two engineers."),
    ("Timeline", "July 2026 to now. Ongoing."),
]

MAP_1 = ("What defines these screens is how they behave. Styling a GIS layer means classifying "
         "twenty-seven values and watching the map repaint underneath. A field form renders "
         "from a schema, with questions that open and close as the ones above them are "
         "answered.")
MAP_2 = ("A design file can draw the panel. It cannot tell you whether a control that holds "
         "state changes anything on the map.")

SURFACES = [
    ("Who configures", "Managers and editors in the web app. Catalogs, forms, projects, and the "
     "follow-up once data starts arriving."),
    ("Who collects", "Field teams on Android, usually with no signal. The only surface that "
     "produces data."),
    ("Who automates", "A CLI and an API, for scripted imports and for reading the data back out "
     "in QGIS."),
]
TWO_ENGINEERS = ("With two engineers, any design that needed translating into code would wait. So I "
                 "stopped handing work over and started landing it: 242 of the web repository’s 567 "
                 "commits are mine, and 44 of the Android app’s 201.")

MOCKS = ("A mock is a working screen built from the product’s own design system, on fixture "
         "data: the same components the app ships, the same tokens, the same MapLibre engine "
         "on the same basemaps. Six exist so far.")
RULES = [
    ("The map is the proof", "Every control repaints MapLibre. One that changes nothing is "
     "visible as such."),
    ("The numbers agree", "Counts and chart geometry are tested helpers, so the tab and the donut "
     "cannot disagree."),
    ("The hard cases get built", "A switcher runs the layer picker through an empty org, a failed "
     "connection, a slow network."),
    ("The baseline is measured", "A script measures the screen in the browser and checks it "
     "against a stored baseline."),
]
SOURCE = ("Each one carries a <em>SOURCE.md</em>: what diverged from the design, the decisions "
          "taken, the open questions, the API it would need.")
SOURCE_2 = ["The styling screen’s runs to 742 lines, because it is the only place that reasoning "
            "exists.",
            "Then the mock gets deleted once its screen ships. Two versions of one interaction "
            "drift, and the mock is the one nobody re-checks."]
MOCKS_CAP = ("The form builder, argued out as a mock before anyone wrote a query. Underneath it, a "
             "thirty-seven component design system with generated tokens and a dark theme that "
             "reaches the basemap.")

FINDING_CAP = "Twenty-seven classes drawn from one field, repainting live as the panel is edited."
SCOPE = ("Click a feature and the inspector asks what the change reaches: this feature, its class, "
         "or the layer. On a canvas a colour picker is a colour picker. On a live map with "
         "twenty-seven classes, clicking one polygon is ambiguous.")
NOWHERE = ["The style recipe holds a single symbol, a categorised classification or a graduated "
           "one. It has no room for an exception.",
           "So a designer found a backend gap in a screen nobody had built yet."]

FIELD = ("The backend compiles the form, so what to ask was settled. The design question was "
         "how to walk someone through thirty-one questions while they stand on the shoulder of "
         "a highway.")
FIELD_2 = ("A section to a screen, or one question to a screen? I could not tell from a desk. So "
           "both shipped, derived from one schema, so they provably ask the same thirty-one "
           "questions and any difference a collector notices is the walk.")
FIXES = [
    ("A lone question owns the page", "Type, inset, corner and touch target read from one scale "
     "with two values: the card’s, and the page’s."),
    ("A switch cannot say “unanswered”", "Alone on a page, a boolean offers both answers. A switch "
     "at Não reads the same whether it was chosen or never touched."),
    ("An arbitrary cap", "Six options hid in a menu while eight checkboxes sat open. The line was a "
     "constant: five. It became a judgement about room."),
    ("A failed send looked like a dead button", "A refused send left the count unchanged, so the "
     "bar redrew itself identical. Now it says so, in red, with the retry beside it."),
]

OUTCOME = ("The platform runs. Web app, Android app, design system and offline pipeline all "
           "ship, and every screenshot here is the running product.")
OUTCOME_2 = ("What I do not have is outcome data. Four months in, no adoption figures and no task "
             "times. The two form walks went out to be decided and the decision is not in. What I "
             "would measure, in order:")
MEASURES = [
    ("Which walk wins", "Completion time and abandon rate between the two cuts. The experiment is "
     "already in the field; it needs a number attached."),
    ("How long a point sits on a phone", "From collection to the server having it. Every offline "
     "decision in the app is a bet on this number."),
    ("What a mock costs", "How far a shipped screen drifts from its mock, and whether the handoff "
     "document actually got read."),
    ("Gaps found before build", "The inspector found a hole in the data model inside a screen "
     "nobody had built. That should be countable, not anecdotal."),
]
LAST = "The last one tests everything on this page: one good catch proves little, and a count would settle it."


def rec(name, label):
    """One of Bruno's screen recordings: muted, looping, played by the page script when in view."""
    return ('<video muted loop playsinline preload="metadata" poster="/assets/media/terranode-clip-%s.jpg" '
            'aria-label="%s"><source src="/assets/media/terranode-clip-%s.mp4" type="video/mp4"/></video>'
            % (name, label, name))


CSS = CSS_LS + """
/* TerraNode stages: the app's dark forest for web screens, warm sand for the field app. */
.t-tn { background: radial-gradient(120% 100% at 50% 0%, #2E4A40 0%, #1A2E28 58%, #101D19 100%); color: #E7E7DB; }
.t-sand { background: radial-gradient(110% 100% at 50% 0%, #EFEADC 0%, #DCD4BF 62%, #CBC1A8 100%); }
.crumb.tn::before { background: #F26B2B; }

/* The field app screenshots carry their own device frame, so they stand on the stage as they are. */
.raw-pair { display: flex; justify-content: center; align-items: flex-end; gap: clamp(16px, 2.4vw, 36px); padding: clamp(40px, 5vw, 72px) clamp(16px, 3vw, 48px) 0; overflow: hidden; }
.raw-pair img { display: block; width: clamp(150px, 21vw, 300px); height: auto; filter: drop-shadow(0 24px 34px rgba(40, 30, 10, .3)); }
.raw-pair img + img { margin-bottom: -8%; }

.ov .needs { margin-top: 40px; }
/* Screen recordings carry their own window and wallpaper, so they sit bare on a dark frame. */
.rec { overflow: hidden; border-radius: 10px; background: #0d121a; }
.rec video { display: block; width: 100%; height: auto; }
.hero-rec { max-width: 1440px; margin: 0 auto; padding: 0 var(--pad); }
.sec .rec { margin-top: clamp(40px, 5vw, 64px); }
.facts.three b { font-size: clamp(40px, 4.4vw, 64px); }
.two.text { margin-top: clamp(48px, 6vw, 80px); }
.two.text p + p { margin-top: 1em; }
.two.text p { font-size: 17px; line-height: 1.6; }
.two.frames { margin-top: clamp(40px, 5vw, 64px); }
.two.frames .frame { padding: clamp(16px, 2.6vw, 40px); aspect-ratio: 8 / 5; }
.sub-h .pull { margin: 0; font-size: clamp(24px, 2.6vw, 36px); color: var(--ink); }
.sub-h.top { align-items: start; }
.cap.wide { max-width: 72em; }
.outcome-lead { margin: 0 0 clamp(32px, 4vw, 48px); max-width: 30em; font-weight: 500; font-size: clamp(20px, 1.9vw, 26px); line-height: 1.35; letter-spacing: -.01em; color: var(--ink); text-wrap: pretty; }
@media (max-width: 767px) {
  .two.frames, .two.text { grid-template-columns: 1fr; }
}
"""


def build():
    o = []
    a = o.append
    a(head("TerraNode – Bruno Leite (alt: editorial)", DESC, CSS, "#E7E7DB"))
    a('<body>')
    a('<header class="wrap hd"><a class="brand" href="/_alt/editorial/"><i></i>Bruno Leite</a>'
      '<nav class="nav"><a href="/_alt/editorial/#work">Work</a>'
      '<a href="/sobre">About</a>'
      '<a class="btn" href="' + EMAIL + '">Email me<span>' + ARROW + '</span></a></nav></header>')

    # ---- hero
    a('<section class="wrap hero"><div><div class="crumb tn"><a '
      'href="/_alt/editorial/#work">Selected work</a><span>/</span><span>Case '
      '04/05</span></div><h1>The mock <em>is the spec.</em></h1></div><div><p>Designing a '
      'field-data platform from inside its own repository: screens that behave like a live '
      'map.</p><a class="btn" href="#overview">Read the case<span>' + ARROW + '</span></a>'
      '<div class="meta"><span>GIS / Field data</span><span>Jul 26 - now</span>'
      '<span>Design + front-end</span></div></div></section>')
    a('<div class="hero-rec"><div class="rec">' +
      rec("overview", "Screen recording: the Vistoria Rede Sul project overview, its corridor map of "
          "342 collected points, the team in the field and the points needing attention") + '</div></div>')

    # ---- overview
    a('<section class="wrap ov" id="overview"><div>'
      '<div class="label label--green" style="margin-bottom:32px">Overview</div>' +
      ''.join('<p class="lead">' + p + '</p>' for p in OVERVIEW) +
      '<div class="needs"><div><small>Problem to solve</small><p>' + PROBLEM + '</p></div></div></div>'
      '<div><div class="label" style="margin-bottom:32px">Project</div><div class="tbl">' +
      ''.join('<div><small>' + k + '</small><span>' + v + '</span></div>' for k, v in META) +
      '</div></div></section>')

    # ---- the problem
    a('<section class="wrap sec" id="problem"><div class="label label--green">The problem</div>'
      '<div class="sec-head"><h2>A picture cannot <em>hold a map.</em></h2><p>' + MAP_1 + '</p></div>'
      '<p class="pull" style="margin-top:0">' + MAP_2 + '</p></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap '
      'stmt"><div class="label label--green">The reframe</div><p>So the deliverable became '
      '<em>a working screen.</em></p></div></section>')

    # ---- context
    a('<section class="wrap sec" id="context"><div class="label label--green">Context</div>'
      '<div class="sec-head"><h2>Three surfaces, <em>two engineers.</em></h2><p>' + TWO_ENGINEERS +
      '</p></div><div class="steps">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(SURFACES)) + '</div>'
      '<div class="facts three"><div><b>242 / 567</b><span>web repository commits are mine</span></div>'
      '<div><b>44 / 201</b><span>Android app commits are mine</span></div>'
      '<div><b>37</b><span>components in the design system underneath</span></div></div></section>')

    # ---- the practice
    a('<section class="wrap sec" id="practice"><div class="label label--green">The practice</div>'
      '<div class="sec-head"><h2>Mocks.</h2><p>' + MOCKS + '</p></div>'
      '<div class="steps four">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(RULES)) + '</div>'
      '<div class="rec">' +
      rec("forms", "Screen recording: building an inspection form from the field palette, setting a "
          "field’s properties and previewing it on a phone") + '</div>'
      '<p class="cap wide">' + MOCKS_CAP + '</p>'
      '<div class="sub-h top" style="margin-top:clamp(48px,6vw,80px);padding-bottom:0">'
      '<p class="pull" style="margin:0">' + SOURCE + '</p><div>' + paras(SOURCE_2, "margin:0 0 1em;font-size:17px;color:var(--ink-2)") +
      '</div></div></section>')

    a('<section class="quote" style="margin-top:clamp(80px,10vw,150px)"><div '
      'class="wrap"><p>With a mock, the design has already been tested by running '
      'it.</p><div class="label">Why it pays</div></div></section>')

    # ---- the finding
    a('<section class="wrap sec" id="finding"><div class="label label--green">The finding</div>'
      '<div class="sec-head"><h2>What the live map said <em>that a canvas could not.</em></h2>'
      '<p>' + FINDING_CAP + '</p></div>'
      '<div class="full"><div class="frame t-tn">' +
      img("terranode-catalog-styles.jpg", "The catalog Estilos tab: the FUNAI indigenous lands "
          "layer on a live map of Brazil, categorised by state, with the symbology panel listing its "
          "classes") +
      '</div></div>'
      '<div class="two text"><div><h3>It asks the scope before the colour</h3><p>' + SCOPE + '</p></div>'
      '<div><h3>And the answer had nowhere to go</h3>' + paras(NOWHERE) + '</div></div></section>')

    # ---- the field app
    a('<section class="wrap sec" id="field"><div class="label label--green">The field app</div>'
      '<div class="sec-head"><h2>Two cuts of <em>the same form.</em></h2><p>' + FIELD + '</p></div>'
      '<article class="case" style="padding-top:0;border-top:0"><div class="media-col">'
      '<div class="raw-pair t-sand">' +
      img("terranode-mobile-collect.png", "The field app collecting a point: coordinates, then the "
          "form’s questions in cards, with Salvar Ponto pinned at the bottom") +
      img("terranode-mobile-sync.png", "The field app’s sync screen: a progress ring, points listed "
          "by project with their state, and a bar showing how many are pending") + '</div>'
      '<p class="cap">Collecting a point, and the send that has to explain itself.</p></div>'
      '<div class="case__meta"><span class="tag">Two walks, one schema</span>'
      '<h3>A section to a screen, or one question to a screen?</h3>'
      '<p>' + FIELD_2.split("? ", 1)[1] + '</p></div></article>'
      '<div class="insights4">' + ''.join(
          '<div><h4>%s</h4><p>%s</p></div>' % (t, d) for t, d in FIXES) + '</div></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap '
      'stmt"><div class="label label--green">The lesson</div><p>A form for a highway '
      'shoulder <em>has to be tested on one.</em></p></div></section>')

    # ---- outcome
    a('<section class="wrap sec" id="outcome"><div class="label label--green">Outcome</div>'
      '<div class="sec-head"><h2>What is running, <em>and what I cannot tell you yet.</em></h2>'
      '<p>' + OUTCOME + '</p></div>'
      '<div class="rec" style="margin:0 0 clamp(48px,6vw,80px)">' +
      rec("activity", "Screen recording: the project activity log, filtered by person and by date") +
      '</div>'
      '<p class="outcome-lead">' + OUTCOME_2 + '</p>'
      '<ol class="lessons">')
    for i, (t, d) in enumerate(MEASURES):
        a('<li><div><small>%02d</small><h3>' % (i + 1) + t + '</h3></div><p>' + d + '</p></li>')
    a('</ol><p class="pull">' + LAST + '</p>'
      '<a class="next" href="/_alt/editorial/subjective/"><div><small class="label">Next case</small><b>Subjective</b></div>'
      '<span class="btn">Read it<span>' + ARROW + '</span></span></a></section>')

    a('<footer class="dark ft"><div class="wrap">'
      '<div class="label label--green" style="color:var(--on-dark-mute);margin-bottom:32px">Get in touch</div>'
      '<h2>Got a problem <em>worth solving?</em></h2>'
      '<a class="btn btn--light" href="' + EMAIL + '">bruno@bleite.work<span>' + ARROW + '</span></a>'
      '<div class="cols"><div><small>Based in</small>Florianópolis, Brazil<br/>From Recife, Pernambuco</div>'
      '<div><small>This case</small><a href="/work/terranode">Current version</a></div>'
      '<div><small>Pages</small><a href="/_alt/editorial/">Alt home: editorial</a>'
      '<a href="/_alt/editorial/loadsmart/">Loadsmart, editorial</a>'
      '<a href="/_alt/editorial/subjective/">Subjective, editorial</a><a href="/sobre">About</a></div>'
      '<div><small>Elsewhere</small><a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a></div></div>'
      '<div class="fine">© 2026 Bruno Leite</div></div></footer>')
    a('<script>' + JS_A + '</script></body></html>')
    return ''.join(o)


if __name__ == "__main__":
    write("_alt/editorial/terranode/index.html", build())

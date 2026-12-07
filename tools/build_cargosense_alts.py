"""The CargoSense case study in the editorial alt style.

Writes _alt/editorial/cargosense/index.html. The copy is /work/cargosense's
(tools/build_cargosense.py), word for word; only the layout changes. It borrows
the editorial stylesheet and blocks from the Loadsmart builder, so build it after
that one:

    python3 tools/build_home_alts.py
    python3 tools/build_subjective_alts.py
    python3 tools/build_loadsmart_alts.py
    python3 tools/build_cargosense_alts.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home_alts import EMAIL, LINKEDIN, BEHANCE, ARROW, head, JS_A, write  # noqa: E402
from build_loadsmart_alts import CSS as CSS_LS, img, paras, phone  # noqa: E402
from cs_hero_hud import HUD_CSS, HUD_JS, hud_html  # noqa: E402

DESC = ("CargoSense case study: designing a cold-chain platform that turned out to be an evidence "
        "system.")

# --------------------------------------------------------------------------
# Copy, from tools/build_cargosense.py
# --------------------------------------------------------------------------

OVERVIEW = [
    "CargoSense tracks cargo where failure isn’t a refund: temperature-controlled pharmaceuticals, "
    "and live animals riding in the cargo hold of a commercial flight.",
    "I was asked to design two things. A mobile app for provisioning the physical sensors, and a "
    "dashboard for following what those sensors recorded. The brief treated this as a visibility "
    "problem. Put the data on a screen and people will know what is happening.",
]
PROBLEM = ("Turn a monitoring product into one that produces evidence. A record that can say where "
           "custody broke, and in whose window, built on top of a scan that nobody is paid to perform.")
META = [
    ("Role", "Sole designer, end to end"),
    ("Responsibilities", "Research, IA, flows and UI, across both the mobile app and the web dashboard."),
    ("Collaborators", "Engineering, firmware, ops, and client stakeholders."),
    ("Timeline", "About six months"),
]

QUESTIONS = [
    "“Live” was conditional. Some trucks had a signal. Most flights had none. The tracker logged "
    "everything internally and gave it up only when it found a connection, which usually meant "
    "someone at the destination physically recovered the device and read it with the app.",
    "So the data wasn’t missing, only late. By the time it arrived the shipment was "
    "already sitting on a dock, already fine or already ruined. Nothing about the "
    "temperature curve could be changed by looking at it.",
    "What could still be decided was who was responsible. When cargo arrives dead or "
    "degraded, the argument skips the temperature and goes straight to where custody "
    "broke, and in whose window.",
    "And at both ends it depended on a warehouse worker with no stake in the outcome bothering to "
    "scan a device.",
]

CONTEXT = ("I was the only designer, working end to end for about six months. I did the research, "
           "the flows and the interface for both products, alongside the engineers building them, "
           "the firmware team who set the limits on what a sensor could do, the ops staff who ran "
           "shipments daily, and the clients whose cargo was at stake.")
USERS = [
    ("Warehouse workers", "At both origin and destination. On their feet, moving fast, and employed "
     "by whoever owned the building, not by our client. The app interrupted their actual job."),
    ("Control tower operators", "At a desk, accountable for many shipments at once, needing to know "
     "which few had gone wrong."),
    ("Clients", "Who mostly opened the platform when something was already at stake: a claim, an "
     "audit, a loss."),
]
FOCUS = ("One designer and a short schedule meant I couldn’t serve all three equally. I designed for "
         "the warehouse worker’s thirty seconds and for the operator’s screen. The client’s view "
         "inherited whatever those two produced.")

RESEARCH = ("I traced a single shipment across every hand that touched it: the workers who packed "
            "and dispatched it, the people who handed it to a carrier, the operators watching from a "
            "desk, and whoever received it at the other end.")
LIMIT = ("I never got onto a warehouse floor. My access ran through ops staff and client "
         "contacts who dealt with those teams daily. They knew the work well, but I was still "
         "hearing about it secondhand. I would change that now.")
NO_OWNER = ("Custody changes hands three or four times. Shipper, warehouse, carrier, receiving "
            "warehouse. Each transfer moves legal responsibility, and no system tracked those "
            "transfers as transfers. The platform knew where a shipment was. It couldn’t say "
            "whose hands it was in when something went wrong, and once there is money on the "
            "table, that is what everyone needs to know.")
LEAST_INVESTED = [
    "Someone has to bind a sensor to a shipment at origin and recover it at destination. Warehouse "
    "workers do both. They are fast, busy, usually employed by a third party, and indifferent to "
    "whether someone else can later prove their cargo stayed cold. Scanning a device is unpaid work "
    "in service of another company’s liability.",
    "Ops already knew this. They had filed it as friction, annoying and low priority. "
    "What changed was the argument, not the information. If the record is what clients "
    "are paying for, a skipped scan means there is no product.",
]

DASHBOARD = ("The event timeline is the main column. The map and the temperature chart sit beside "
             "it, keyed to the same events.")
POINTS = [
    ("Events name a party", "“Overdue at BioRad Warehouse, Leipzig” names who was holding the cargo "
     "when the clock ran out."),
    ("One shared axis", "Temperature shares a time axis with the event track, so an excursion lands "
     "inside a specific custodian’s window."),
    ("The full spread", "Readings from every sensor plot as a spread, with no averaged line."),
    ("Seal and send", "Finalize locks the record. Share sends it to the other side of the dispute."),
]
DECISIONS = [
    ("Every event names a party and a place", [
        "An event reads <em>Overdue at BioRad Warehouse, Leipzig</em>, flagged red, with "
        "transit time attached, where a status would only say “delayed”. A status tells you "
        "something happened. An event with an address tells you where to send the invoice. "
        "The rest of the screen depends on this one decision. Once every entry carries a "
        "location and a custodian, the timeline stops being a log and becomes a chain of "
        "responsibility."]),
    ("Temperature shares an axis with the events", [
        "The curve runs on the same time axis as the event track, so an excursion falls "
        "inside a specific party’s window of custody. A cold-chain failure with no custodian "
        "attached is a complaint. With one, it is a claim."]),
    ("The chart plots the spread", [
        "It shows max, 75th, median, 25th and min across the sensors in a shipment, which "
        "keeps the failure case visible: a mean can sit comfortably in range while one corner "
        "of the pallet runs above it for six hours."]),
    ("The workflow has a review step", [
        "Shipments in Progress, then In Review, then Completed. In Review holds shipments "
        "that already ended with errors and need a manager to look at them, so the navigation "
        "has an adjudication step between a shipment ending and a shipment being done.",
        "Finalize shipment locks the record so nobody can edit it. Share sends it to the carrier, the "
        "insurer, or the client on the other side of a dispute."]),
]
MOCKUP_NOTE = ("Every screen here is a design mockup, so the counts and readings in them are made up "
               "for illustration.")

MOBILE = [
    "The mobile app had one job. Bind a physical sensor to a shipment before it left, and read it "
    "when it arrived. Enter the HAWB, scan the sensor, associate the two, load the cargo.",
    "This was a first build, so there was no existing flow to trim. The simplicity came "
    "from the journey map. Laying out every step from packing to receiving made one thing "
    "obvious. The pre-ship scan was the thinnest point in the chain, the moment with the "
    "largest downstream consequence and the least attention paid to it. A sensor that "
    "isn’t bound to a shipment at origin produces a record of nothing, and every screen "
    "in the dashboard inherits that emptiness.",
    "So I designed that moment for the worst realistic conditions: someone holding a box, working "
    "fast, for a company that isn’t theirs. One action per screen. A single full-width target at "
    "thumb height. An empty state whose only content is an instruction pointing at the button. No "
    "browsing, no shipment list, no fields beyond the one number already in the worker’s hand.",
]
LIMIT_OF_WORK = ("The same map showed the limit of that work. The scan wasn’t difficult. It was "
                 "unrewarded, unpaid effort in service of another company’s liability, and no amount "
                 "of interface quality creates a reason to care.")
PROPOSAL = "So I proposed paying for it. A bonus fee to the workers performing the scans."
AFTER = [
    "It was discussed during the trial phase. I left the project before launch, so I can’t tell you "
    "whether anyone implemented it or whether it changed behaviour. I would rather say that than "
    "imply a result I didn’t see.",
    "What I can say is what the analysis was worth. I had designed a system whose integrity rested on "
    "thirty seconds of someone else’s labour, and at that moment the constraint wasn’t interface "
    "quality. It was economic.",
]

OUTCOME = ("Both products shipped. The mobile app for binding and recovering sensors, and the control "
           "tower dashboard for the record they produce. I’m not able to share client specifics "
           "beyond that.")
OUTCOME_2 = ("I left before launch. I have no adoption figures, no compliance rate, no "
             "claim-resolution data. The screens here are design mockups, so the numbers in them "
             "are illustrative. I would rather show you that than dress up a prototype as "
             "production evidence.")
MEASURES = [
    ("Pre-ship binding rate", "The share of shipments with a sensor correctly associated at origin. "
     "This one decides whether anything else matters, and it is what the bonus fee was aimed at."),
    ("Recovery rate at destination", "A logged shipment nobody reads is a shipment nobody logged."),
    ("Time to available record", "Measured from arrival. How late “late” actually is."),
    ("Attribution rate", "Of shipments sent to review, how many could be resolved to a responsible "
     "party from the record alone, without further investigation."),
]
LAST = ("Attribution rate matters most. Everything I designed was a bet that a "
        "well-structured timeline could settle an argument about money, and this number says "
        "whether the bet paid.")


FLOW = [
    ("cargosense-mobile-empty.jpg", "No sensors yet", "The app's home before any scan: an empty state "
     "whose only content points at the scan button"),
    ("cargosense-mobile-camera.jpg", "Scan", "The camera scanner, asking for the QR or bar code inside the frame"),
    ("cargosense-mobile-bind.jpg", "HAWB and sensors", "A scanned HAWB and MAWB, with sensor serials "
     "being added before the shipment starts"),
    ("cargosense-mobile-created.jpg", "Shipment created", "Shipment successfully created, with its "
     "route and the sensors bound to it"),
]
FLOW_CAP = ("The binding flow from the mobile design file: an empty home that points at the scan "
            "button, the scanner, a HAWB with its sensor serials, and the created shipment.")


CSS = CSS_LS + HUD_CSS + """
/* CargoSense stages: a deep cold-chain teal for the dashboard, an icy mint for the phone. */
.t-cs { background: radial-gradient(120% 100% at 50% 0%, #2F6E68 0%, #174240 60%, #0D2827 100%); color: #E7E7DB; }
.t-csl { background: radial-gradient(110% 100% at 50% 0%, #EEF8F6 0%, #D3ECE7 62%, #BBDFD8 100%); }
.crumb.cs::before { background: #2BB3A0; }
.ov .needs { margin-top: 40px; }
.two.text { margin-top: clamp(48px, 6vw, 80px); row-gap: clamp(40px, 5vw, 64px); }
.two.text p { font-size: 17px; line-height: 1.6; }
.two.text p + p { margin-top: 1em; }
.sub-h .pull { margin: 0; font-size: clamp(24px, 2.6vw, 36px); color: var(--ink); }
.sub-h.top { align-items: start; }
.callout { margin-top: clamp(40px, 5vw, 64px); padding: 28px 32px; border-left: 3px solid #2BB3A0; background: var(--paper-2); }
.callout small { display: block; margin-bottom: 10px; font: 500 11px/1 var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--mute); }
.callout p { margin: 0; max-width: 46em; font-size: 18px; line-height: 1.5; color: var(--ink); }
.outcome-lead { margin: 0 0 clamp(32px, 4vw, 48px); max-width: 30em; font-weight: 500; font-size: clamp(20px, 1.9vw, 26px); line-height: 1.35; letter-spacing: -.01em; color: var(--ink); text-wrap: pretty; }
.frame.wide img { width: min(1180px, 100%); }
.two.frames { margin-top: clamp(40px, 5vw, 64px); }
.two.frames .frame { aspect-ratio: 7 / 5; padding: clamp(16px, 2.6vw, 40px); }
.two.frames .frame img { max-height: 100%; width: auto; }
.pub { display: grid; grid-template-columns: minmax(0, 1.7fr) minmax(0, 1fr); gap: clamp(16px, 2vw, 24px); margin-top: clamp(40px, 5vw, 64px); }
.pub .frame, .pub .dev-stage { height: 100%; }
.pub .dev-stage .dev { --w: clamp(180px, 17vw, 250px); }
.flow4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: clamp(16px, 2.4vw, 36px); margin-top: clamp(40px, 5vw, 64px); padding: clamp(28px, 4vw, 56px); }
.flow4 figure { margin: 0; display: flex; flex-direction: column; align-items: center; gap: 16px; container-type: inline-size; }
.flow4 .dev { --w: min(220px, 100cqw); }
.flow4 figcaption { text-align: center; font: 500 11px/1.5 var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--ink-2); }
.flow4 figcaption small { display: block; margin-bottom: 4px; color: var(--mute); }
@media (max-width: 767px) { .two.text, .two.frames, .pub { grid-template-columns: 1fr; } .flow4 { grid-template-columns: 1fr 1fr; } }
"""


def build():
    o = []
    a = o.append
    a(head("CargoSense – Bruno Leite (alt: editorial)", DESC, CSS, "#E7E7DB"))
    a('<body>')
    a('<header class="wrap hd"><a class="brand" href="/_alt/editorial/"><i></i>Bruno Leite</a>'
      '<nav class="nav"><a href="/_alt/editorial/#work">Work</a>'
      '<a href="/sobre">About</a>'
      '<a class="btn" href="' + EMAIL + '">Email me<span>' + ARROW + '</span></a></nav></header>')

    # ---- hero
    a('<section class="wrap hero"><div><div class="crumb cs"><a href="/_alt/editorial/#work">Selected work</a>'
      '<span>/</span><span>Case 03/05</span></div>'
      '<h1>The record <em>was the product.</em></h1></div>'
      '<div><p>Designing a cold-chain platform that turned out to be an evidence system.</p>'
      '<a class="btn" href="#overview">Read the case<span>' + ARROW + '</span></a>'
      '<div class="meta"><span>Cold chain / IoT</span><span>About six months</span>'
      '<span>Sole designer</span></div></div></section>')
    a('<div class="hero-shot t-cs">' +
      hud_html("CargoSense fleet view showing active shipments on a map, with "
               "counts for shipments in review and being triaged",
               "/assets/media/cargosense-hud-basemap.jpg") + '</div>')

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
      '<div class="sec-head"><h2>Two questions, <em>weeks apart.</em></h2><p>' + QUESTIONS[0] + '</p></div>'
      '<div class="two text" style="margin-top:0"><div>' + paras(QUESTIONS[1:2]) + '</div><div>' +
      paras(QUESTIONS[2:3]) + '</div></div>'
      '<p class="pull">' + QUESTIONS[3] + '</p></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap '
      'stmt"><div class="label label--green">The reframe</div><p>The product was sold as '
      'monitoring. <em>Its job turned out to be producing '
      'evidence.</em></p></div></section>')

    # ---- context
    a('<section class="wrap sec" id="context"><div class="label label--green">Context</div>'
      '<div class="sec-head"><h2>Three users with <em>nothing in common.</em></h2><p>' + CONTEXT +
      '</p></div><div class="steps">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(USERS)) + '</div>' +
      '<div class="two frames"><div><div class="frame t-cs">' +
      img("cargosense-huds-list.jpg", "The organization HUDs list: each HUD named and described, with whether it shows a title and if it is active") + '</div><p class="cap">Organization HUDs: each one groups shipments for the control tower to watch.</p></div>'
      '<div><div class="frame t-csl">' +
      img("cargosense-new-hud.jpg", "The New HUD modal: a name and description, a shipment status filter and a choice of stat buckets") + '</div><p class="cap">Creating a HUD: a status filter and up to four stat buckets.</p></div></div>' +
      '<p class="pull">' + FOCUS + '</p></section>')

    # ---- research
    a('<section class="wrap sec" id="research"><div class="label label--green">Research</div>'
      '<div class="sec-head"><h2>Following <em>one box.</em></h2><p>' + RESEARCH + '</p></div>'
      '<div class="callout" style="margin-top:0"><small>A limit worth naming</small><p>' + LIMIT + '</p></div>'
      '<div class="two text"><div><h3>The chain has no owner</h3><p>' + NO_OWNER + '</p></div>'
      '<div><h3>The record depends on the people least invested in it</h3>' + paras(LEAST_INVESTED) +
      '</div></div>'
      '<div class="full" style="margin-top:clamp(48px,6vw,80px)"><div class="frame wide t-csl">' +
      img("cargosense-asset-transfers.jpg", "Asset tracing transfers: ongoing and finalized transfers "
          "between locations, with their status, dates and the assets allocated to each") + '</div></div>'
      '<p class="cap">Asset tracing: transfers between locations, ongoing and finalized.</p></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap stmt">'
      '<div class="label label--green">The working assumption</div>'
      '<p>After that I designed on the assumption that the system would fail <em>at a person, not at '
      'the hardware.</em></p></div></section>')

    # ---- dashboard
    a('<section class="wrap sec" id="dashboard"><div class="label label--green">The '
      'dashboard</div><div class="sec-head"><h2>Built like <em>a case file.</em></h2><p>' + DASHBOARD + '</p></div>'
      '<div class="full"><div class="frame wide t-cs">' +
      img("cargosense-shipment-detail.png", "Shipment detail view: event timeline in the main column, "
          "map and temperature chart keyed to the same events") + '</div></div>'
      '<div class="steps four" style="margin-top:clamp(48px,6vw,80px)">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(POINTS)) + '</div>'
      '<div class="two text">' + ''.join(
          '<div><h3>%s</h3>%s</div>' % (t, paras(ps)) for t, ps in DECISIONS) + '</div>' +
      '<div class="two frames"><div><div class="frame t-cs">' +
      img("cargosense-shipments-list.jpg", "The Shipments in Progress list, one row per shipment with its route, dates and current status") + '</div><p class="cap">Shipments in progress, as the operator sees them.</p></div>'
      '<div><div class="frame t-cs">' +
      img("cargosense-event-selection.jpg", "A shipment detail with several events selected on its timeline, highlighted on the map and the chart") + '</div><p class="cap">Selecting events on a shipment’s timeline.</p></div></div>' +
      '<p class="cap" style="margin-top:clamp(32px,4vw,48px)">' + MOCKUP_NOTE + '</p></section>')

    a('<section class="quote" style="margin-top:clamp(80px,10vw,150px)"><div '
      'class="wrap"><p>Seal it, then hand it to the opposition: that is what you do with a '
      'case file.</p><div class="label">What that makes it</div></div></section>')

    # ---- the public page
    a('<section class="wrap sec" id="public"><div class="label label--green">Outside the platform</div>'
      '<div class="sec-head"><h2>The record, <em>in public.</em></h2><p>The public shipment page shows '
      'a shipment’s tracking history and route to someone who isn’t logged in, with a link to log in '
      'for more detail. It has a desktop and a phone layout.</p></div>'
      '<div class="pub"><div class="frame t-cs">' +
      img("cargosense-public-shipment.jpg", "The public shipment page on desktop: a route map, the "
          "tracking history with each leg and its time, and the shipment's elapsed time") + '</div>'
      '<div class="dev-stage t-csl">' + phone(
          img("cargosense-public-shipment-mobile.jpg", "The public shipment page on a phone: the route "
              "map, the tracking history and the elapsed time")) + '</div></div>'
      '<p class="cap">The public shipment page, on desktop and on a phone.</p></section>')

    # ---- mobile
    a('<section class="wrap sec" id="mobile"><div class="label label--green">The mobile app</div>'
      '<div class="sec-head"><h2>Thirty seconds on <em>a loading dock.</em></h2><p>' + MOBILE[0] + '</p></div>'
      '<article class="case" style="padding-top:0;border-top:0"><div class="media-col">'
      '<div class="dev-stage t-csl">' + phone(
          img("cargosense-mobile-scan.png", "Mobile scanning screen with a single full-width Scan "
              "Sensor button and an empty state pointing at it")) + '</div></div>'
      '<div class="case__meta"><span class="tag">One action per screen</span>'
      '<h3>Designed for the worst realistic conditions</h3>' + paras(MOBILE[1:]) + '</div></article>'
      '<div class="flow4 t-csl">' + ''.join(
          '<figure>' + phone(img(f, alt)) + '<figcaption><small>%02d</small>%s</figcaption></figure>'
          % (i + 1, label) for i, (f, label, alt) in enumerate(FLOW)) + '</div>'
      '<p class="cap">' + FLOW_CAP + '</p>'
      '<div class="sub-h top" style="margin-top:clamp(48px,6vw,80px);padding-bottom:0">'
      '<div><p style="margin:0 0 1em;font-size:17px;color:var(--ink-2)">' + LIMIT_OF_WORK + '</p>'
      '<p class="pull" style="margin:0"><small>The proposal</small>' + PROPOSAL + '</p></div>'
      '<div>' + paras(AFTER, "margin:0 0 1em;font-size:17px;color:var(--ink-2)") + '</div></div></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap '
      'stmt"><div class="label label--green">The lesson</div><p>Before designing anything, '
      '<em>check whether the interface is the constraint.</em></p></div></section>')

    # ---- outcome
    a('<section class="wrap sec" id="outcome"><div class="label label--green">Outcome</div>'
      '<div class="sec-head"><h2>What shipped, <em>and what I don’t know.</em></h2><p>' + OUTCOME + '</p></div>'
      '<p class="outcome-lead">' + OUTCOME_2 + '</p>'
      '<p class="cap" style="margin:0 0 24px">What I would have measured, in priority order:</p>'
      '<ol class="lessons">')
    for i, (t, d) in enumerate(MEASURES):
        a('<li><div><small>%02d</small><h3>' % (i + 1) + t + '</h3></div><p>' + d + '</p></li>')
    a('</ol><p class="pull">' + LAST + '</p>'
      '<a class="next" href="/work/terranode"><div><small class="label">Next case</small><b>TerraNode</b></div>'
      '<span class="btn">Read it<span>' + ARROW + '</span></span></a></section>')

    a('<footer class="dark ft"><div class="wrap">'
      '<div class="label label--green" style="color:var(--on-dark-mute);margin-bottom:32px">Get in touch</div>'
      '<h2>Got a problem <em>worth solving?</em></h2>'
      '<a class="btn btn--light" href="' + EMAIL + '">bruno@bleite.work<span>' + ARROW + '</span></a>'
      '<div class="cols"><div><small>Based in</small>Florianópolis, Brazil<br/>From Recife, Pernambuco</div>'
      '<div><small>This case</small><a href="/work/cargosense">Current version</a></div>'
      '<div><small>Pages</small><a href="/_alt/editorial/">Alt home: editorial</a>'
      '<a href="/work/terranode">TerraNode, editorial</a><a href="/sobre">About</a></div>'
      '<div><small>Elsewhere</small><a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a></div></div>'
      '<div class="fine">© 2026 Bruno Leite</div></div></footer>')
    a('<script>' + JS_A + HUD_JS + '</script></body></html>')
    return ''.join(o)


if __name__ == "__main__":
    write("_alt/editorial/cargosense/index.html", build())

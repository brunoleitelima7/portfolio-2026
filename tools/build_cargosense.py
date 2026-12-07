#!/usr/bin/env python3
"""Compose the CargoSense case study from the site's own components.

    python3 tools/build_cargosense.py

Unlike the other four pages, this one is not mirrored from Webflow. It is
authored here, using the classes and section icons that Webflow already ships in
site.css, so it sits alongside Loadsmart and Sift without new styles.

The section icons are lifted out of the mirrored pages by their label rather
than retyped, so they stay identical to the rest of the site.

Deliberately omitted from the Webflow markup: data-w-id attributes,
style="opacity:0" and the lottie embed. Those drive per-page Webflow
interactions keyed to a page id this page does not have, and without them the
elements would stay invisible.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DONOR = os.path.join(ROOT, "work/loadsmart/index.html")
OUT = os.path.join(ROOT, "work/cargosense/index.html")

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
        sys.exit("build_cargosense: no section icon for %r, have %s"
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


HEAD = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>
<title>CargoSense</title>
<meta content="CargoSense" property="og:title"/>
<meta content="CargoSense" name="twitter:title"/>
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

FOOTER = '''<section class="section-2"><div class="container"><div class="w-layout-grid lynx-grid-footer-dark"><div class="lynx-block-footer"><img src="/assets/media/687d36ffaf47bc39dbb82896_bruno-logo.svg" loading="lazy" alt="Bruno Leite" class="lynx-logo-footer"/></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Quick Links</div><a href="/" class="lynx-link-footer-large-white">Home</a><a href="/sobre" class="lynx-link-footer-large-white">About Me</a></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Work</div><a href="/work/sift" class="lynx-link-footer-large-white">Sift</a><a href="/work/loadsmart" class="lynx-link-footer-large-white">Loadsmart</a><a href="/work/cargosense" aria-current="page" class="lynx-link-footer-large-white w--current">CargoSense</a><a href="/work/terranode" class="lynx-link-footer-large-white">TerraNode</a><a href="/work/subjective" class="lynx-link-footer-large-white">Subjective</a></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Follow</div><a href="https://www.linkedin.com/in/brunoleitelima/" class="lynx-link-footer-large-white">Linkedin</a><a href="https://www.behance.net/brunoleite" class="lynx-link-footer-large-white">behance</a></div></div></div></section>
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
      '<div>/</div><div class="text-block-2">CARGOSENSE</div></div>'
      '<div class="hero-title"><h1 class="heading-2"><strong>CargoSense: </strong>'
      'The Record Was the Product</h1></div>'
      + img("cargosense-hud-map.png",
            "CargoSense fleet view showing active shipments on a map, with counts for "
            "shipments in review and being triaged")
      + '</div></section>')

    # ---------------- overview ----------------
    a('<section class="section-overview"><div class="container">'
      '<div class="div-block"><h2 class="heading-5">Designing a Cold-Chain Platform '
      'That Turned Out to Be an Evidence System</h2></div>'
      '<div class="grid-2-horizontal"><div>'
      '<h3 class="heading-3">Overview</h3>'
      '<div class="copy-regular-h">CargoSense tracks cargo where failure isn&#x27;t a '
      'refund: temperature-controlled pharmaceuticals, and live animals riding in the '
      'cargo hold of a commercial flight.<br/><br/>I was asked to design two things. A '
      'mobile app for provisioning the physical sensors, and a dashboard for following '
      'what those sensors recorded. The brief treated this as a visibility problem. Put '
      'the data on a screen and people will know what is happening.<br/></div>'
      '<div class="insight-box border m-bottom"><div class="insight-header">PROBLEM TO '
      'SOLVE<br/></div><div class="smaller-copy">Turn a monitoring product into one that '
      'produces evidence. A record that can say where custody broke, and in whose window, '
      'built on top of a scan that nobody is paid to perform.</div></div>'
      '</div><div class="div-block-2">'
      '<div class="overview-row"><div class="overview-bio-header">Role</div>'
      '<div class="copy-regular-h">Sole designer, end to end</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Responsibilities</div>'
      '<div class="copy-regular-h">Research, IA, flows and UI, across both the mobile app '
      'and the web dashboard.</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Collaborators</div>'
      '<div class="copy-regular-h">Engineering, firmware, ops, and client stakeholders.</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Timeline</div>'
      '<div class="copy-regular-h">About six months</div></div>'
      '</div></div></div></section>')

    # ---------------- the problem ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE PROBLEM", "IDEATION") +
      '<h4 class="heading-5">Two Questions, Weeks Apart<br/></h4>'
      '<div class="copy-regular-h">&quot;Live&quot; was conditional. Some trucks had a '
      'signal. Most flights had none. The tracker logged everything internally and gave it '
      'up only when it found a connection, which usually meant someone at the destination '
      'physically recovered the device and read it with the app.<br/><br/>So the data '
      'wasn&#x27;t missing. It was late. By the time it arrived the shipment was already '
      'sitting on a dock, already fine or already ruined. Nothing about the temperature '
      'curve could be changed by looking at it.<br/><br/>What could still be decided was '
      'who was responsible. When cargo arrives dead or degraded, the argument is never '
      'about what the temperature was. It is about where custody broke, and whose window '
      'it broke in.<br/><br/>And at both ends it depended on a warehouse worker with no '
      'stake in the outcome bothering to scan a device.<br/></div>'
      '</div></div></div></section>')

    a(statement("THE REFRAME",
                "The product was sold as monitoring. What it had to do was produce evidence."))

    # ---------------- context ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("CONTEXT", "USER JOURNEY") +
      '<h4 class="heading-5">Three Users With Nothing in Common<br/></h4>'
      '<div class="copy-regular-h">I was the only designer, working end to end for about '
      'six months. I did the research, the flows and the interface for both products, '
      'alongside the engineers building them, the firmware team who set the limits on what '
      'a sensor could do, the ops staff who ran shipments daily, and the clients whose '
      'cargo was at stake.<br/></div></div>'
      '<div class="grid-4 horizontal">'
      '<div class="insight-box"><div class="insight-header">1 WAREHOUSE WORKERS<br/></div>'
      '<div>At both origin and destination. On their feet, moving fast, and employed by '
      'whoever owned the building, not by our client. The app interrupted their actual '
      'job.</div></div>'
      '<div class="insight-box"><div class="insight-header">2 CONTROL TOWER OPERATORS<br/></div>'
      '<div>At a desk, accountable for many shipments at once, needing to know which few '
      'had gone wrong.</div></div>'
      '<div class="insight-box"><div class="insight-header">3 CLIENTS<br/></div>'
      '<div>Who mostly opened the platform when something was already at stake: a claim, '
      'an audit, a loss.</div></div>'
      '</div>'
      '<div class="statement-wrapper"><div class="copy-regular-h m-top">One designer and a '
      'short schedule meant I couldn&#x27;t serve all three equally. I designed for the '
      'warehouse worker&#x27;s thirty seconds and for the operator&#x27;s screen. The '
      'client&#x27;s view inherited whatever those two produced.<br/></div></div>'
      '</div></div></section>')

    # ---------------- research ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("RESEARCH") +
      '<h4 class="heading-5">Following One Box<br/></h4>'
      '<div class="copy-regular-h">I traced a single shipment across every hand that '
      'touched it: the workers who packed and dispatched it, the people who handed it to a '
      'carrier, the operators watching from a desk, and whoever received it at the other '
      'end.<br/></div>'
      '<div class="insight-box border m-bottom"><div class="insight-header">A LIMIT WORTH '
      'NAMING<br/></div><div class="smaller-copy">I never got onto a warehouse floor. My '
      'access ran through ops staff and client contacts who dealt with those teams daily. '
      'Informed proxies, but proxies. It is the part of this project I would do differently '
      'now.</div></div>'
      '</div>'
      '<div class="grid-2-horizontal _50-50"><div>'
      '<h3 class="heading-3">The chain has no owner<br/></h3>'
      '<div class="copy-regular-h">Custody changes hands three or four times. Shipper, '
      'warehouse, carrier, receiving warehouse. Each transfer moves legal responsibility, '
      'and no system tracked those transfers as transfers. The platform knew where a '
      'shipment was. It couldn&#x27;t say whose hands it was in when something went wrong, '
      'which is the only fact that matters once there is money on the table.<br/></div>'
      '</div><div>'
      '<h3 class="heading-3">The record depends on the people least invested in it<br/></h3>'
      '<div class="copy-regular-h">Someone has to bind a sensor to a shipment at origin and '
      'recover it at destination. Warehouse workers do both. They are fast, busy, usually '
      'employed by a third party, and indifferent to whether someone else can later prove '
      'their cargo stayed cold. Scanning a device is unpaid work in service of another '
      'company&#x27;s liability.<br/><br/>Ops already knew this. They had filed it as '
      'friction, annoying and low priority. What changed was the argument, not the '
      'information. If the record is the thing clients are paying for, then a skipped scan '
      'isn&#x27;t friction. It is the product not existing.<br/></div>'
      '</div></div></div></div></section>')

    a(statement("THE WORKING ASSUMPTION",
                "After that I designed on the assumption that the system would fail at a "
                "person, not at the hardware."))

    # ---------------- dashboard ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE DASHBOARD", "FINAL DESIGN") +
      '<h4 class="heading-5">A Case File, Not a Dashboard<br/></h4>'
      '<div class="copy-regular-h">The event timeline is the main column. The map and the '
      'temperature chart sit beside it, keyed to the same events.<br/></div></div>'
      + img("cargosense-shipment-detail.png",
            "Shipment detail view: event timeline in the main column, map and temperature "
            "chart keyed to the same events") +
      '<div class="grid-4 horizontal">'
      '<div class="insight-box"><div class="insight-header">1 EVENTS NAME A PARTY<br/></div>'
      '<div>&quot;Overdue at BioRad Warehouse, Leipzig&quot; names who was holding the '
      'cargo when the clock ran out.</div></div>'
      '<div class="insight-box"><div class="insight-header">2 ONE SHARED AXIS<br/></div>'
      '<div>Temperature shares a time axis with the event track, so an excursion lands '
      'inside a specific custodian&#x27;s window.</div></div>'
      '<div class="insight-box"><div class="insight-header">3 SPREAD, NOT AVERAGE<br/></div>'
      '<div>Sensor readings plot as a spread rather than a single averaged line.</div></div>'
      '<div class="insight-box"><div class="insight-header">4 SEAL AND SEND<br/></div>'
      '<div>Finalize locks the record. Share sends it to the other side of the '
      'dispute.</div></div>'
      '</div>'
      '<div class="statement-wrapper">'
      '<h3 class="heading-3">Every event names a party and a place<br/></h3>'
      '<div class="copy-regular-h">Not &quot;delayed&quot; but Overdue at BioRad Warehouse, '
      'Leipzig, flagged red, with transit time attached. A status tells you something '
      'happened. An event with an address tells you where to send the invoice. The rest of '
      'the screen depends on this one decision. Once every entry carries a location and a '
      'custodian, the timeline stops being a log and becomes a chain of responsibility.'
      '<br/><br/></div>'
      '<h3 class="heading-3">Temperature shares an axis with the events<br/></h3>'
      '<div class="copy-regular-h">The curve isn&#x27;t a separate report. It runs on the '
      'same time axis as the event track, so an excursion falls inside a specific '
      'party&#x27;s window of custody. That alignment is the whole argument. A cold-chain '
      'failure with no custodian attached is a complaint. With one, it is a claim.'
      '<br/><br/></div>'
      '<h3 class="heading-3">The chart plots spread, not an average<br/></h3>'
      '<div class="copy-regular-h">It shows max, 75th, median, 25th and min across the '
      'sensors in a shipment instead of collapsing them into one line. That preserves the '
      'failure case. A mean sits comfortably in range while one corner of the pallet runs '
      'above it for six hours. Averaging a pallet is how you lose the argument.'
      '<br/><br/></div>'
      '<h3 class="heading-3">The workflow admits what the product is<br/></h3>'
      '<div class="copy-regular-h">Shipments in Progress, then In Review, then Completed. '
      'In Review isn&#x27;t a live watchlist. It holds shipments that already ended with '
      'errors and need a manager to look at them. There is an adjudication step built into '
      'the navigation, sitting between a shipment ending and a shipment being done.<br/></div>'
      '</div>'
      '<div class="statement-wrapper"><div class="copy-regular-h m-top">Finalize shipment '
      'locks the record so nobody can edit it. Share sends it to the carrier, the insurer, '
      'or the client on the other side of a dispute.<br/><br/>Every screen here is a design '
      'mockup, so the counts and readings in them are illustrative rather than production '
      'data.<br/></div>'
      '</div></div></div></section>')

    a(statement("WHAT THAT MAKES IT",
                "Seal it, then hand it to the opposition. Those aren&#x27;t monitoring "
                "features. That is a case file."))

    # ---------------- mobile ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE MOBILE APP", "USER TESTING") +
      '<h4 class="heading-5">Thirty Seconds on a Loading Dock<br/></h4>'
      '<div class="copy-regular-h">The mobile app had one job. Bind a physical sensor to a '
      'shipment before it left, and read it when it arrived. Enter the HAWB, scan the '
      'sensor, associate the two, load the cargo.<br/></div></div>'
      '<div class="grid-2-horizontal _50-50"><div>'
      '<div class="copy-regular-h">This was a first build, not a redesign, so the '
      'simplicity didn&#x27;t come from cutting an existing flow down. It came from the '
      'journey map. Laying out every step from packing to receiving made one thing obvious. '
      'The pre-ship scan was the thinnest point in the chain, the moment with the largest '
      'downstream consequence and the least attention paid to it. A sensor that isn&#x27;t '
      'bound to a shipment at origin produces a record of nothing, and every screen in the '
      'dashboard inherits that emptiness.<br/><br/>So I designed that moment for the worst '
      'realistic conditions: someone holding a box, working fast, for a company that '
      'isn&#x27;t theirs. One action per screen. A single full-width target at thumb '
      'height. An empty state whose only content is an instruction pointing at the button. '
      'No browsing, no shipment list, no fields beyond the one number already in the '
      'worker&#x27;s hand.<br/></div></div>'
      + img("cargosense-mobile-scan.png",
            "Mobile scanning screen with a single full-width Scan Sensor button and an "
            "empty state pointing at it",
            "image-container relative center transparent last", width=320) +
      '</div>'
      '<div class="statement-wrapper"><div class="copy-regular-h m-top">The same map showed '
      'the limit of that work. The scan wasn&#x27;t difficult. It was unrewarded, unpaid '
      'effort in service of another company&#x27;s liability, and no amount of interface '
      'quality creates a reason to care.<br/><br/>So I proposed paying for it. A bonus fee '
      'to the workers performing the scans.<br/><br/>It was discussed during the trial '
      'phase. I left the project before launch, so I can&#x27;t tell you whether anyone '
      'implemented it or whether it changed behaviour. I would rather say that than imply a '
      'result I didn&#x27;t see.<br/><br/>What I can say is what the analysis was worth. I '
      'had designed a system whose integrity rested on thirty seconds of someone '
      'else&#x27;s labour, and at that moment the constraint wasn&#x27;t interface quality. '
      'It was economic.<br/></div></div>'
      '</div></div></section>')

    a(statement("THE LESSON",
                "Recognizing when the interface isn&#x27;t the constraint is the part of "
                "the job that comes before design."))

    # ---------------- outcome ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("OUTCOME", "IMPACT") +
      '<h4 class="heading-5">What Shipped, and What I Don&#x27;t Know<br/></h4>'
      '<div class="copy-regular-h">Both products shipped. The mobile app for binding and '
      'recovering sensors, and the control tower dashboard for the record they produce. '
      'I&#x27;m not able to share client specifics beyond that.<br/><br/>I left before '
      'launch. I have no adoption figures, no compliance rate, no claim-resolution data. '
      'The screens here are design mockups, so the numbers in them are illustrative rather '
      'than real. I would rather show you that than dress up a prototype as production '
      'evidence.<br/><br/>What I would have measured, in priority order:<br/></div></div>'
      '<div class="grid-4 tight _4">'
      '<div class="insight-box marginless"><div class="insight-header m-bottom">PRE-SHIP '
      'BINDING RATE<br/></div><div class="copy-regular-h">The share of shipments with a '
      'sensor correctly associated at origin. This one decides whether anything else '
      'matters, and it is what the bonus fee was aimed at.</div></div>'
      '<div class="insight-box marginless"><div class="insight-header m-bottom">RECOVERY '
      'RATE AT DESTINATION<br/></div><div class="copy-regular-h">A logged shipment nobody '
      'reads is a shipment nobody logged.</div></div>'
      '<div class="insight-box marginless"><div class="insight-header m-bottom">TIME TO '
      'AVAILABLE RECORD<br/></div><div class="copy-regular-h">Measured from arrival. How '
      'late &quot;late&quot; actually is.</div></div>'
      '<div class="insight-box marginless"><div class="insight-header m-bottom">ATTRIBUTION '
      'RATE<br/></div><div class="copy-regular-h">Of shipments sent to review, how many '
      'could be resolved to a responsible party from the record alone, without further '
      'investigation.</div></div>'
      '</div>'
      '<div class="statement-wrapper"><div class="copy-regular-h m-top">That last one is '
      'the real test. Everything I designed was a bet that a well-structured timeline could '
      'settle an argument about money. Attribution rate is the number that says whether the '
      'bet paid.<br/></div></div>'
      '</div></div></section>')

    a(FOOTER)
    a("</body></html>")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write("".join(P))
    print("wrote %s (%d KB)" % (os.path.relpath(OUT, ROOT), len(open(OUT).read()) // 1024))


if __name__ == "__main__":
    build()

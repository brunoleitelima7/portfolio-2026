#!/usr/bin/env python3
"""Build two alternative homepages for comparison with the Webflow one.

    python3 tools/build_home_alts.py

Writes _alt/line/index.html (after specia1ne.com: cream page split by a
centre hairline, the work list on a full-bleed green band, numbered markers on
the line, a career timeline drawn as you scroll),
_alt/editorial/index.html (after mannadesign.net: warm paper, large
grotesk headline, mono labels, a case list with results) and
_alt/personal/index.html (after hiartem.com: black hero with tilted cards,
narrow column, floating pill nav, a dial, a story told in chapters).

Neither page uses site.css. Each carries its own styles, so they can be judged
as directions rather than as edits to the current page. They share the site's
typeface (Google Sans Flex, already bundled, here declared with its full
1-1000 weight axis), its brand green, and its media. Every fact on them comes
from the existing homepage, the About page and the five case studies.
"""
import os
import re

from footer_motion import add_footer_motion

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = "/assets/media/"

IMG = {
    "sift": M + "reisift-records-card.webp",  # 1280px WebP of ..._records-tn-2-p-1600.png
    "sift2": M + "696bdc11d248ee5e5d8f0db8_a2924cb7ade5539ca99b95629bf601a2_UI-Record-Overview-p-1600.png",
    "load": M + "689a3206040df35cb37fe408_LoadboardHero.png-p-1600.webp",
    "load2": M + "696fb92cf41f7fbf75ff988b_a8b451a75d6deaa3a335904fc69bcce8_Loadboard---Load-Detail-p-1600.png",
    "cargo": M + "cargosense-hud-card.jpg",
    "cargo2": M + "cargosense-mobile-scan.png",
    "terra": M + "terranode-overview-card.webp",  # 1280px WebP of terranode-project-overview.png
    "terra2": M + "terranode-mobile-collect.png",
    "subj_poster": M + "subjective-screen-onboarding.jpg",
    "subj_clip": M + "subjective-clip-onboarding.mp4",
    "subj_journal": M + "subjective-screen-journal.jpg",
    "logo": M + "687d36ffaf47bc39dbb82896_bruno-logo.svg",
    "favicon": M + "69714a305494104e9be1d7fe_favicon.png",
    "webclip": M + "69714a65d523e4c358bef6ad_webclip.png",
}

EMAIL = "mailto:bruno@bleite.work?subject=I%20want%20to%20work%20with%20you!"
LINKEDIN = "https://www.linkedin.com/in/brunoleitelima/"
BEHANCE = "https://www.behance.net/brunoleite"

FONT = """
@font-face { font-family: 'GSF'; font-style: normal; font-weight: 1 1000; font-display: swap;
  src: url(/assets/fonts/e76e9639ad-t5s6IQcYNIWbFgDgAAzZ34auoVyXkJCOvp3SFWJbN5hF8Ju1x6sKCyp0l9sI40swNJwInycYAJzz0m7kJ4qFQOJBOjLvDSndo0SKMpKSTzwliVdHAy4xyRg2eWQTmw.woff2) format('woff2'); }
"""

CASES = [
    dict(key="sift", href="/work/sift", name="REISift",
         title="Turning a list stacker into a real estate CRM",
         tags=["Branding", "Research", "UI/UX design", "UX strategy"],
         kind="Real estate / SaaS B2B",
         brief="A platform for real estate investors that started out as a list-stacking tool. "
               "I joined in 2020 as its first designer.",
         label="Result",
         result="Twelve features, shipped one at a time, turned it into a full CRM. Active "
                "accounts went from under 200 to 1,500 and MRR from $30–40K to $250K+. "
                "Dataflik acquired REISift in July 2025."),
    dict(key="load", href="/work/loadsmart", name="Loadsmart",
         title="Replacing a phone call with a better experience",
         tags=["UI/UX design", "User testing", "Interaction design"],
         kind="Freight / Marketplace",
         brief="Loadsmart’s load board connected carriers with freight, but most bookings "
               "still happened over the phone, with a sales rep.",
         label="Result",
         result="A load board and mobile app that carriers book from without calling. Monthly "
                "views went from under 3K to 12K, and conversion from under 5% to 18%."),
    dict(key="cargo", href="/work/cargosense", name="CargoSense",
         title="The record was the product",
         tags=["Research", "UI/UX design", "Mobile + web"],
         kind="Cold chain / IoT",
         brief="Tracking for cargo where failure isn’t a refund: temperature-controlled "
               "pharmaceuticals, and live animals in the hold of a commercial flight.",
         label="Reframe",
         result="The brief asked for visibility. The product needed evidence: a record that says "
                "where custody broke, and in whose window. I designed the sensor app and the "
                "dashboard around that record, as the only designer."),
    dict(key="terra", href="/work/terranode", name="TerraNode",
         title="The mock is the spec",
         tags=["Design systems", "UI/UX design", "Design engineering"],
         kind="GIS / Field data",
         brief="A map-based field data platform: catalogs, forms and projects on the web, "
               "offline collection on Android.",
         label="Approach",
         result="A picture cannot hold a screen that behaves like a live map, so the mocks live "
                "in the product’s repository and ship as code. Ongoing since July 2026."),
    dict(key="subj", href="/work/subjective", name="Subjective",
         title="A habit tracker that doesn’t try to change your habits",
         tags=["Product design", "Illustration", "SwiftUI"],
         kind="Personal / iOS", progress=True,
         brief="An iOS app for understanding how your habits affect each other, rather than "
               "for changing them.",
         label="Status",
         result="An old client concept I revived and built alone in SwiftUI, with AI in the "
                "workflow and the illustrations drawn and animated by hand. Unreleased."),
]

ROLES = [
    ("TerraNode", "Product Designer", "2026–now",
     "Designing a map-based field data platform alongside two engineers: the web app, the "
     "Android field app and the design system underneath. Design and front-end "
     "implementation, with the mocks living in the product’s repository and shipping as code."),
    ("REISift", "Lead Designer", "2020–2025",
     "Joined as the sole designer and built the product from a single-feature list tool into a "
     "complete CRM platform. Everything from branding to UI/UX, working directly with "
     "engineering and customer teams through the company’s acquisition in 2025."),
    ("Loadsmart", "Senior Designer, then Lead Designer", "2019–2022",
     "Shipped the mobile app and the load board, and helped scale the design team: hiring "
     "processes, team ceremonies, and the groundwork for data-driven design decisions."),
    ("CargoSense", "Product Designer (contract)", "2019",
     "Six months as the only designer on a cold-chain platform for pharmaceuticals and live "
     "animals in transit: the sensor app and the dashboard that tracked custody along the way."),
    ("Guava", "Senior Designer", "",
     "Client projects across US and Brazilian markets at a Recife software house, alongside a "
     "talented team."),
    ("Bemind", "Senior Designer", "",
     "Projects for international clients like Copa Airlines and for Pernambuco brands including Porto "
     "Digital itself, Moura Baterias and Pitú, from Porto Digital’s tech hub."),
    ("Earlier work", "Ad agencies and a software studio", "",
     "Before Bemind, I worked at several smaller ad agencies and at a small local software studio."),
]


def head(title, desc, css, theme):
    return (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>'
        '<meta name="viewport" content="width=device-width, initial-scale=1"/>'
        '<title>' + title + '</title>'
        '<meta name="description" content="' + desc + '"/>'
        '<meta name="theme-color" content="' + theme + '"/>'
        '<meta name="robots" content="noindex"/>'
        '<link href="' + IMG["favicon"] + '" rel="shortcut icon" type="image/x-icon"/>'
        '<link href="' + IMG["webclip"] + '" rel="apple-touch-icon"/>'
        '<style>' + FONT + css + '</style></head>'
    )


def phone(cls=""):
    """The Subjective onboarding loop in a plain CSS phone."""
    return (
        '<div class="phone ' + cls + '"><video class="phone__screen" muted loop playsinline '
        'preload="metadata" poster="' + IMG["subj_poster"] + '" aria-label="Subjective '
        'onboarding: a hand-drawn figure walks in a loop past habit tags">'
        '<source src="' + IMG["subj_clip"] + '" type="video/mp4"/></video></div>'
    )



def screen_phone(src):
    return '<div class="phone"><img class="phone__screen" src="' + src + '" alt="" loading="lazy"/></div>'


# The rolling strip under the names: (case study, tag, tone, media kind, source).
# Media is a 4:3 composition; the card shows its middle square until hovered.
STRIP = [
    ("/work/sift", "REISift · Records", "", "photo", (M + "sift-photo-desk.jpg", "50% 40%")),
    ("/work/subjective", "Subjective · Onboarding", "subj", "clip", ""),
    ("/work/loadsmart", "Loadsmart · Load detail", "paper", "shot", M + "696fb92cf41f7fbf75ff988b_a8b451a75d6deaa3a335904fc69bcce8_Loadboard---Load-Detail-p-800.png"),
    ("/work/cargosense", "CargoSense · Live map", "", "photo", (M + "cargosense-photo-hangar.jpg", "50% 62%")),
    ("/work/terranode", "TerraNode · Field app", "terra", "raw", [M + "terranode-mobile-collect.png", M + "terranode-mobile-sync.png"]),
    ("/work/sift", "REISift · Siftline", "paper", "shot", M + "696bdc113489ad8363e3dfa9_Ui-Siftline-Board-p-800.png"),
    ("/work/loadsmart", "Loadsmart · Load board", "", "photo", (M + "loadsmart-photo-cab.jpg", "50% 45%")),
    ("/work/subjective", "Subjective · Journal", "subj", "duo", [M + "subjective-screen-journal.jpg", M + "subjective-screen-insights.jpg"]),
    ("/work/cargosense", "CargoSense · Scan", "cargo", "ph", M + "cargosense-mobile-scan.png"),
    ("/work/terranode", "TerraNode · Mobile app", "", "photo", (M + "terranode-photo-phone.jpg", "45% 50%")),
    ("/work/sift", "REISift · Record overview", "sift", "shot", M + "696bdc11d248ee5e5d8f0db8_a2924cb7ade5539ca99b95629bf601a2_UI-Record-Overview-p-800.png"),
    ("/work/subjective", "Subjective · Variables", "paper", "ph", M + "subjective-screen-variables.jpg"),
    ("/work/loadsmart", "Loadsmart · Instant loads", "load", "shot", M + "696fb92c3d58231e68fe8383_20cf27c418086593e3f86f9e0303b04a_Instant---Loads-locked-p-800.png"),
    ("/work/terranode", "TerraNode · Field collection", "", "photo", (M + "terranode-photo-tablet.jpg", "50% 52%")),
    ("/work/cargosense", "CargoSense · Shipment", "cargo", "shot", M + "cargosense-shipment-detail.png"),
    ("/work/terranode", "TerraNode · Form builder", "paper", "shot", M + "terranode-form-builder.jpg"),
]

def strip():
    cards = []
    for href, tag, tone, kind, src in STRIP:
        if kind == "photo":  # a photographed mockup fills the whole card
            inner = '<img src="' + src[0] + '" alt="" loading="lazy" style="object-position:' + src[1] + '"/>'
        elif kind == "shot":
            inner = '<img src="' + src + '" alt="" loading="lazy"/>'
        elif kind == "clip":
            kind, inner = "ph", ('<div class="phone"><video class="phone__screen" muted loop playsinline autoplay '
                                 'data-managed preload="metadata" poster="' + IMG["subj_poster"] + '">'
                                 '<source src="' + IMG["subj_clip"] + '" type="video/mp4"/></video></div>')
        elif kind == "duo":
            inner = ''.join(screen_phone(x) for x in src)
        elif kind == "raw":  # screenshots that already carry their own device frame
            inner = ''.join('<img src="' + x + '" alt="" loading="lazy"/>' for x in src)
        else:
            inner = screen_phone(src)
        cards.append('<a class="hc" href="' + href + '" aria-label="' + tag.replace(" · ", ": ") + '">'
                     '<div class="hc-m ' + kind + (' tn-' + tone if tone else '') + '">' + inner + '</div>'
                     '<span class="hc-tag" aria-hidden="true">' + tag + '</span></a>')
    return ('<div class="strip" role="region" aria-label="Selected screens from the case studies">'
            '<div class="strip-track">' + ''.join(cards) + '</div></div>')


# Both strips roll at the same speed: the names right to left on a CSS animation, the
# image strip left to right by script so it can be grabbed and flung. Hover or focus
# stops the image strip. Copies are hidden from screen readers.
STRIP_JS = """
(function () {
  var strip = document.querySelector('.strip'), names = document.querySelector('.names');
  if (!strip) return;
  var vids = [].slice.call(strip.querySelectorAll('video'));
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    vids.forEach(function (v) { v.removeAttribute('autoplay'); v.pause(); });
    return;
  }
  var SPEED = 24, track = strip.querySelector('.strip-track');

  function duplicate(t) {
    var originals = [].slice.call(t.children);
    if (!originals.length) return;
    var a = originals[0].getBoundingClientRect(), b = originals[originals.length - 1].getBoundingClientRect();
    var setW = (b.right - a.left) || 1;
    var sets = Math.min(6, Math.max(1, Math.ceil(Math.max(innerWidth, screen.width) / setW)));
    for (var i = 1; i < sets * 2; i++) originals.forEach(function (o) {
      var c = o.cloneNode(true);
      c.setAttribute('aria-hidden', 'true');
      if (c.matches('a')) c.tabIndex = -1;
      t.appendChild(c);
    });
  }

  if (names) {
    var ul = names.querySelector('ul');
    duplicate(ul);
    var dur = function () { ul.style.setProperty('--dur', (ul.scrollWidth / 2 / SPEED) + 's'); };
    dur(); addEventListener('resize', dur);
    names.classList.add('is-marquee');
  }

  duplicate(track);
  var half = track.scrollWidth / 2;
  addEventListener('resize', function () { half = track.scrollWidth / 2; });
  var x = -half, velocity = 0, dragging = false, startX = 0, startPos = 0, lastX = 0, lastT = 0;
  var hovering = false, moved = false, last = performance.now(), visible = true;

  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) {
    visible = es[0].isIntersecting;
    vids.forEach(function (v) { visible ? v.play().catch(function () {}) : v.pause(); });
  }).observe(strip);
  vids = [].slice.call(strip.querySelectorAll('video'));

  function tick(now) {
    var dt = Math.min(now - last, 100) / 1000;
    last = now;
    if (visible && !dragging) {
      if (Math.abs(velocity) > 5) {
        x += velocity * dt;
        velocity *= Math.pow(0.04, dt);
      } else {
        velocity = 0;
        if (!hovering && !strip.querySelector('.hc:focus-visible')) x += SPEED * dt;
      }
    }
    if (half) { while (x > 0) x -= half; while (x <= -half) x += half; }
    track.style.transform = 'translate3d(' + x + 'px,0,0)';
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);

  strip.addEventListener('pointerdown', function (e) {
    if (e.button !== 0) return;
    dragging = true; moved = false; velocity = 0;
    startX = lastX = e.clientX; startPos = x; lastT = e.timeStamp;
  });
  strip.addEventListener('pointermove', function (e) {
    if (!dragging) return;
    if (!moved && Math.abs(e.clientX - startX) > 6) {
      moved = true;
      strip.classList.add('is-dragging');
      try { strip.setPointerCapture(e.pointerId); } catch (err) {}
    }
    x = startPos + (e.clientX - startX);
    var dt = (e.timeStamp - lastT) / 1000;
    if (dt > 0) velocity = (e.clientX - lastX) / dt;
    lastX = e.clientX; lastT = e.timeStamp;
  });
  function release(e) {
    if (!dragging) return;
    dragging = false;
    strip.classList.remove('is-dragging');
    if (e.timeStamp - lastT > 100) velocity = 0;
    velocity = Math.max(-2500, Math.min(2500, velocity));
  }
  ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (t) { strip.addEventListener(t, release); });
  strip.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') hovering = true; });
  strip.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') hovering = false; });
  strip.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } }, true);
  strip.addEventListener('dragstart', function (e) { e.preventDefault(); });
  strip.addEventListener('focusin', function (e) {
    var card = e.target.closest('.hc');
    if (!card || !card.matches(':focus-visible')) return;
    velocity = 0;
    var items = [].slice.call(track.children);
    x = -items.indexOf(card) * Math.min.apply(null, items.map(function (i) { return i.offsetWidth; }));
  });

  strip.classList.add('is-draggable');
})();
"""

# The three figures in the band count up from zero the first time the band comes into
# view, staggered, each landing on its exact text ("1.5K", "$250K+", "18%"). Without
# script, or with reduced motion, they simply show their final values.
COUNT_JS = """
(function () {
  var nums = [].slice.call(document.querySelectorAll('.band .nums b'));
  if (!nums.length || !window.IntersectionObserver || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var parts = nums.map(function (b) {
    var m = b.textContent.match(/^(\\D*)(\\d+(?:[.,]\\d+)?)(.*)$/);
    if (!m) return null;
    var dec = m[2].match(/[.,](\\d+)$/);
    return { b: b, pre: m[1], post: m[3], end: parseFloat(m[2].replace(',', '.')),
             places: dec ? dec[1].length : 0, sep: dec ? m[2].charAt(m[2].length - dec[1].length - 1) : '.',
             final: b.textContent };
  }).filter(Boolean);
  function show(p, v) { p.b.textContent = p.pre + v.toFixed(p.places).replace('.', p.sep) + p.post; }
  parts.forEach(function (p) { show(p, 0); });
  var io = new IntersectionObserver(function (es) {
    if (!es.some(function (e) { return e.isIntersecting; })) return;
    io.disconnect();
    var t0 = performance.now(), DUR = 1600, STAGGER = 140;
    function frame(now) {
      var running = false;
      parts.forEach(function (p, i) {
        var t = Math.min(1, Math.max(0, (now - t0 - i * STAGGER) / DUR));
        if (t < 1) { running = true; show(p, p.end * (1 - Math.pow(1 - t, 4))); }
        else p.b.textContent = p.final;
      });
      if (running) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }, { threshold: 0.5 });
  io.observe(nums[0].closest('.nums'));
})();
"""

ARROW = ('<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 8h9M8.5 '
         '4.5 12 8l-3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.6" '
         'stroke-linecap="square"/></svg>')
NE = ('<svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true"><path d="M5 11 11 5M6 '
      '5h5v5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>')

# Shared: video plays only while visible, never for reduced motion.
VIDEO_JS = """
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var vids = [].slice.call(document.querySelectorAll('video:not([data-managed])'));
  if (reduce || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { e.isIntersecting ? e.target.play().catch(function(){}) : e.target.pause(); });
  }, { threshold: .25 });
  vids.forEach(function (v) { io.observe(v); });
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState !== 'visible') return;
    vids.forEach(function (v) {
      var r = v.getBoundingClientRect();
      if (r.bottom > 0 && r.top < innerHeight) v.play().catch(function(){});
    });
  });
})();
"""


# ---------------------------------------------------------------------------
# A. Editorial, after mannadesign.net
# ---------------------------------------------------------------------------

CSS_A = """
:root {
  --paper: #E7E7DB; --paper-2: #DCDCCE; --ink: #161815; --ink-2: #3B3E38; --mute: #74776F;
  --line: rgba(22, 24, 21, .14); --dark: #161815; --on-dark: #E7E7DB; --on-dark-mute: #8E9188;
  --line-dark: rgba(231, 231, 219, .14); --green: #29D454; --indigo: #6155F5;
  --mono: ui-monospace, 'SF Mono', Menlo, Consolas, monospace;
  --pad: clamp(16px, 4.5vw, 64px);
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 400 16px/1.5 'GSF', 'Google Sans Flex', system-ui, sans-serif; -webkit-font-smoothing: antialiased; }
a { color: inherit; }
img, video { display: block; max-width: 100%; }
.wrap { max-width: 1440px; margin: 0 auto; padding: 0 var(--pad); }
.label { display: flex; align-items: center; gap: 10px; font: 500 12px/1 var(--mono); letter-spacing: .14em; text-transform: uppercase; }
.label::before { content: ''; width: 7px; height: 7px; border-radius: 50%; background: currentColor; }
.label--green::before { background: var(--green); }
.btn { display: inline-flex; align-items: center; gap: 14px; padding: 6px 6px 6px 14px; background: var(--ink); color: var(--paper); text-decoration: none; font-size: 15px; font-weight: 500; transition: gap .25s; }
.btn span { display: grid; place-items: center; width: 30px; height: 30px; background: var(--paper); color: var(--ink); }
.btn:hover { gap: 20px; }
.btn--light { background: var(--paper); color: var(--ink); }
.btn--light span { background: var(--ink); color: var(--paper); }
.link { display: inline-flex; align-items: center; gap: 8px; font-size: 14px; text-decoration: none; border-bottom: 1px solid currentColor; padding-bottom: 2px; color: var(--ink-2); }
.link:hover { color: var(--ink); }

/* header */
.hd { display: flex; align-items: center; justify-content: space-between; padding-top: 28px; padding-bottom: 28px; }
.brand { display: flex; align-items: center; gap: 12px; text-decoration: none; font-weight: 800; font-size: 22px; letter-spacing: -.02em; text-transform: uppercase; }
.brand i { width: 24px; height: 28px; background: currentColor; -webkit-mask: url(LOGO) center / contain no-repeat; mask: url(LOGO) center / contain no-repeat; }
.nav { display: flex; align-items: center; gap: 36px; font-size: 15px; }
.nav a:not(.btn) { text-decoration: none; }
.nav a:not(.btn):hover { text-decoration: underline; text-underline-offset: 4px; }

/* hero */
.hero { display: grid; grid-template-columns: minmax(0, 1fr) 380px; gap: 64px; align-items: end; padding-top: clamp(48px, 9vw, 140px); padding-bottom: clamp(56px, 7vw, 96px); }
.hero h1 { margin: 0; font-weight: 600; font-size: clamp(48px, 7.4vw, 112px); line-height: .92; letter-spacing: -.035em; }
.hero h1 em { font-style: normal; color: var(--mute); }
.hero p { margin: 0 0 28px; font-size: 18px; line-height: 1.5; color: var(--ink-2); text-wrap: pretty; }
.hero .meta { display: flex; gap: 20px; margin-top: 28px; font: 500 12px/1.4 var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--mute); }

/* names: a marquee rolling right to left */
.names { position: relative; overflow: hidden; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.names ul { display: flex; width: max-content; margin: 0; padding: 0; }
.names li { flex: 0 0 auto; list-style: none; padding: 26px clamp(40px, 5vw, 80px); font-weight: 700; font-size: 20px; letter-spacing: -.02em; color: var(--mute); border-right: 1px solid var(--line); white-space: nowrap; }
.names.is-marquee ul { animation: names-roll var(--dur, 60s) linear infinite; }
@keyframes names-roll { to { transform: translateX(-50%); } }

/* image strip: square cards rolling left to right; hover stops it and opens a card to 4:3 */
.strip { --hc: 25vw; --hc-open: 33.333vw; position: relative; z-index: 3; overflow: clip visible; animation: strip-in 1.2s cubic-bezier(.22, 1, .36, 1) .65s both; }
@keyframes strip-in { from { opacity: 0; transform: translateY(32px); } }
.strip.is-draggable { cursor: grab; touch-action: pan-y; user-select: none; -webkit-user-select: none; }
.strip.is-dragging, .strip.is-dragging .hc { cursor: grabbing; }
.strip-track { display: flex; width: max-content; }
.hc { position: relative; flex: 0 0 auto; display: block; width: var(--hc); height: var(--hc); overflow: hidden; color: inherit; text-decoration: none; -webkit-user-drag: none; transition: width .5s cubic-bezier(.22, 1, .36, 1); }
.hc img { -webkit-user-drag: none; pointer-events: none; }
.hc-m { position: absolute; top: 0; bottom: 0; left: calc(50% - var(--hc-open) / 2); width: var(--hc-open); display: flex; align-items: center; justify-content: center; }
.hc-m.photo { background: #2a2a26; }
.hc-m.photo img { width: 100%; height: 100%; object-fit: cover; }
.hc-m.shot img { width: 80%; height: auto; border-radius: 6px; box-shadow: 0 24px 60px rgba(8, 10, 20, .35); }
.hc-m.ph .phone { --w: calc(var(--hc) * .38); }
.hc-m.duo { gap: 5%; }
.hc-m.duo .phone { --w: calc(var(--hc) * .33); }
.hc-m.duo .phone + .phone { transform: translateY(7%); }
.hc-m.raw { align-items: flex-end; gap: 2%; }
.hc-m.raw img { flex: none; width: calc(var(--hc) * .42); height: auto; filter: drop-shadow(0 18px 28px rgba(30, 24, 10, .28)); }
.hc-m.raw img + img { margin-bottom: -6%; }
.hc::after { content: ''; position: absolute; inset: 0; z-index: 1; background: var(--ink); opacity: .2; pointer-events: none; transition: opacity .4s; }
.hc-tag { position: absolute; left: 16px; bottom: 16px; z-index: 2; padding: 9px 12px; background: var(--paper); color: var(--ink); font: 500 11px/1 var(--mono); letter-spacing: .12em; text-transform: uppercase; white-space: nowrap; opacity: 0; transform: translateY(100%); transition: opacity .3s, transform .4s cubic-bezier(.22, 1, .36, 1); }
@media (hover: hover) {
  .strip:not(.is-dragging) .hc:hover { width: var(--hc-open); }
  .strip:not(.is-dragging) .hc:hover::after { opacity: 0; }
  .strip:not(.is-dragging) .hc:hover .hc-tag { opacity: 1; transform: none; }
}
.hc:focus-visible { width: var(--hc-open); outline: 3px solid var(--paper); outline-offset: -6px; box-shadow: inset 0 0 0 9px var(--ink); }
.hc:focus-visible::after { opacity: 0; }
.hc:focus-visible .hc-tag { opacity: 1; transform: none; }
.tn-sift { background: radial-gradient(120% 100% at 30% 0%, #3B47B5 0%, #1C2263 58%, #10143E 100%); }
.tn-load { background: radial-gradient(120% 100% at 70% 0%, #45555D 0%, #222E33 58%, #151C1F 100%); }
.tn-cargo { background: radial-gradient(120% 100% at 50% 0%, #2F6E68 0%, #174240 60%, #0D2827 100%); }
.tn-terra { background: #CFC8B2; }
.tn-subj { background: radial-gradient(120% 90% at 50% 0%, #8379FD 0%, #4B3FD8 55%, #1F1773 100%); }
.tn-paper { background: var(--paper-2); }
/* phone */
.phone { --w: 160px; flex: none; width: var(--w); padding: calc(var(--w) * .034); border-radius: calc(var(--w) * .158); background: #0d0d10; box-shadow: inset 0 0 0 1.5px #2c2c31, inset 0 0 0 3px #0d0d10, 0 40px 80px -30px rgba(18, 8, 60, .55), 0 14px 30px -14px rgba(0, 0, 0, .45); }
.phone__screen { display: block; width: 100%; height: auto; aspect-ratio: 660 / 1433; object-fit: cover; object-position: top; border-radius: calc(var(--w) * .125); background: #fff; }

/* dark intro */
.dark { background: var(--dark); color: var(--on-dark); }
.intro { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); gap: clamp(40px, 8vw, 140px); padding-top: clamp(72px, 9vw, 130px); padding-bottom: clamp(72px, 9vw, 130px); }
.intro .label { color: var(--on-dark-mute); padding-bottom: 20px; border-bottom: 1px solid var(--line-dark); margin-bottom: 40px; }
.reveal { margin: 0 0 1em; font-weight: 500; font-size: clamp(26px, 2.7vw, 40px); line-height: 1.18; letter-spacing: -.02em; text-wrap: pretty; }
.reveal .w { color: var(--on-dark-mute); transition: color .3s; }
.reveal .w.on { color: var(--on-dark); }
.side .big { font-weight: 500; font-size: clamp(56px, 6vw, 80px); line-height: 1; letter-spacing: -.04em; }
.side h3 { margin: 10px 0 12px; font-size: 20px; font-weight: 500; }
.side p { margin: 0; color: var(--on-dark-mute); font-size: 14px; line-height: 1.55; }
.side hr { border: 0; border-top: 1px solid var(--line-dark); margin: 36px 0; }
.who { display: flex; align-items: center; gap: 16px; margin-bottom: 16px; }
.who i { width: 56px; height: 56px; border-radius: 50%; background: #2A2D27; display: grid; place-items: center; }
.who i::after { content: ''; width: 22px; height: 26px; background: var(--on-dark); -webkit-mask: url(LOGO) center / contain no-repeat; mask: url(LOGO) center / contain no-repeat; }
.who b { display: block; font-size: 18px; font-weight: 500; }
.who small { font: 500 11px/1.4 var(--mono); letter-spacing: .14em; text-transform: uppercase; color: var(--on-dark-mute); }
.side .btn { margin-top: 24px; }

/* numbers band */
.band { background: var(--paper-2); }
.nums { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); padding-top: clamp(56px, 7vw, 100px); padding-bottom: clamp(56px, 7vw, 100px); }
.nums div { padding: 0 32px; border-left: 1px solid var(--line); }
.nums div:first-child { padding-left: 0; border-left: 0; }
.nums b { display: block; font-weight: 600; font-size: clamp(48px, 5.4vw, 80px); line-height: 1; letter-spacing: -.04em; }
.nums span { display: block; margin-top: 14px; font-size: 16px; line-height: 1.4; color: var(--ink-2); max-width: 22em; }
.nums small { display: block; margin-top: 10px; font: 500 11px/1.4 var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--mute); }

/* section head */
.sec { padding-top: clamp(80px, 10vw, 150px); }
.sec > .label { padding-bottom: 20px; border-bottom: 1px solid var(--line); }
.sec-head { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 64px; align-items: end; padding: 40px 0 clamp(56px, 6vw, 88px); }
.sec-head h2 { margin: 0; font-weight: 600; font-size: clamp(40px, 5vw, 72px); line-height: .98; letter-spacing: -.035em; }
.sec-head h2 em { font-style: normal; color: var(--mute); }
.sec-head p { margin: 0; font-size: 18px; color: var(--ink-2); text-wrap: pretty; }

/* cases */
.case { display: grid; grid-template-columns: minmax(0, 1.65fr) minmax(0, 1fr); gap: clamp(32px, 4vw, 64px); padding: 40px 0; border-top: 1px solid var(--line); }
.case:first-child { border-top: 0; padding-top: 0; }
.case__media { display: block; position: relative; overflow: hidden; aspect-ratio: 16 / 10; background: #CFCFC1; }
.case__media img { width: 100%; height: 100%; object-fit: cover; object-position: left top; transition: transform .8s cubic-bezier(.2, .7, .2, 1); }
.case__media:hover img { transform: scale(1.03); }
.case__media.stage { background: radial-gradient(110% 90% at 50% 0%, #8379FD 0%, #4B3FD8 55%, #1F1773 100%); display: grid; place-items: center; }
.case__media.stage { container-type: inline-size; }
.case__media.stage .phone { --w: 26cqw; }
/* Screenshots shown whole on their case's stage (the same as that case's hero) instead of cropped. */
.case__media.framed { display: grid; place-items: center; padding: 0 5.5%; }
.case__media.framed img { height: auto; object-fit: contain; border-radius: 10px; box-shadow: 0 24px 50px -22px rgba(0, 0, 0, .6); }
.case__media.t-sift { background: radial-gradient(120% 100% at 50% 0%, #3B47B5 0%, #1C2263 58%, #10143E 100%); }
.case__media.t-ls { background: radial-gradient(120% 100% at 50% 0%, #3A4651 0%, #1E262C 58%, #13181B 100%); }
.case__media.t-tn { background: radial-gradient(120% 100% at 50% 0%, #2E4A40 0%, #1A2E28 58%, #101D19 100%); }
.case__meta { display: flex; flex-direction: column; }
.tag { align-self: flex-start; padding: 5px 8px; background: var(--paper-2); font: 500 11px/1 var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); }
.tag--live { background: var(--ink); color: var(--paper); }
.case h3 { margin: 18px 0 8px; font-weight: 500; font-size: 30px; letter-spacing: -.02em; line-height: 1.1; }
.case .disc { font: 500 12px/1.6 var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--ink-2); padding-bottom: 20px; border-bottom: 1px solid var(--line); }
.case .brief { margin: 20px 0; font-size: 15px; color: var(--ink-2); padding-bottom: 20px; border-bottom: 1px solid var(--line); }
.case .res-l { font: 500 12px/1 var(--mono); letter-spacing: .12em; text-transform: uppercase; margin-bottom: 12px; }
.case .res { margin: 0 0 24px; font-size: 18px; line-height: 1.45; text-wrap: pretty; }
.case .link { margin-top: auto; align-self: flex-start; }

/* process */
.steps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; }
.steps div { border-top: 1px solid var(--line); padding-top: 28px; }
.steps b { display: block; font-weight: 500; font-size: clamp(56px, 5.5vw, 84px); line-height: 1; letter-spacing: -.04em; }
.steps h3 { margin: 28px 0 10px; font-size: 20px; font-weight: 500; }
.steps p { margin: 0; color: var(--ink-2); font-size: 15px; text-wrap: pretty; }

/* experience accordion */
.roles { border-bottom: 1px solid var(--line); }
.roles details { border-top: 1px solid var(--line); }
.roles summary { list-style: none; cursor: pointer; display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr) 120px 40px; gap: 24px; align-items: baseline; padding: 28px 0; }
.roles summary::-webkit-details-marker { display: none; }
.roles summary b { font-weight: 500; font-size: clamp(28px, 3.2vw, 44px); letter-spacing: -.03em; line-height: 1.05; transition: color .2s; }
.roles summary span { color: var(--ink-2); font-size: 16px; }
.roles summary small { font: 500 12px/1 var(--mono); letter-spacing: .1em; color: var(--mute); }
.roles summary i { justify-self: end; width: 18px; height: 18px; position: relative; }
.roles summary i::before, .roles summary i::after { content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 1.5px; background: currentColor; transition: transform .25s; }
.roles summary i::after { transform: rotate(90deg); }
.roles details[open] summary i::after { transform: rotate(0); }
.roles summary:hover b { color: var(--ink-2); }
.roles details p { margin: 0 0 32px calc((100% - 232px) * 1.2 / 2.2 + 24px); max-width: 36em; color: var(--ink-2); font-size: 16px; }

/* footer */
.ft { margin-top: clamp(80px, 10vw, 150px); padding-top: clamp(72px, 9vw, 130px); padding-bottom: 40px; }
.ft h2 { margin: 0 0 32px; font-weight: 600; font-size: clamp(48px, 8vw, 128px); line-height: .92; letter-spacing: -.04em; }
.ft h2 em { font-style: normal; color: var(--on-dark-mute); }
.ft .cols { display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 32px; margin-top: clamp(64px, 8vw, 120px); padding-top: 32px; border-top: 1px solid var(--line-dark); font-size: 15px; }
.ft .cols small { display: block; margin-bottom: 14px; font: 500 11px/1 var(--mono); letter-spacing: .14em; text-transform: uppercase; color: var(--on-dark-mute); }
.ft .cols a { display: block; text-decoration: none; margin-bottom: 6px; }
.ft .cols a:hover { text-decoration: underline; text-underline-offset: 4px; }
.ft .fine { margin-top: 56px; font: 500 11px/1 var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--on-dark-mute); }

@media (max-width: 991px) {
  .nav a:not(.btn) { display: none; }
  .hero, .intro, .sec-head, .case { grid-template-columns: 1fr; }
  .hero { gap: 32px; }
  .hero p { max-width: 34em; }
  .strip { --hc: 33.333vw; --hc-open: 44.444vw; }
  .sec-head { gap: 20px; }
  .steps { grid-template-columns: 1fr; gap: 0; }
  .steps div { display: grid; grid-template-columns: 110px 1fr; column-gap: 24px; padding-bottom: 32px; }
  .steps b { grid-row: span 2; font-size: 56px; }
  .steps h3 { margin-top: 4px; }
  .roles summary { grid-template-columns: minmax(0, 1fr) 40px; row-gap: 6px; }
  .roles summary b { grid-column: 1; }
  .roles summary span, .roles summary small { grid-column: 1; }
  .roles summary i { grid-column: 2; grid-row: 1; }
  .roles details p { margin-left: 0; }
  .ft .cols { grid-template-columns: 1fr 1fr; }
}
@media (max-width: 767px) {
  .names li { font-size: 16px; padding: 20px 32px; }
  .strip { --hc: 66.667vw; --hc-open: 88.889vw; }
  .nums { grid-template-columns: 1fr; gap: 36px; }
  .nums div { padding: 36px 0 0; border-left: 0; border-top: 1px solid var(--line); }
  .nums div:first-child { padding-top: 0; border-top: 0; }
  .case h3 { font-size: 26px; }
  .case .res { font-size: 16px; }
  .steps div { grid-template-columns: 1fr; }
  .steps b { grid-row: auto; font-size: 48px; }
  .steps h3 { margin-top: 16px; }
  .hero .meta { flex-wrap: wrap; gap: 8px 20px; }
}
@media (prefers-reduced-motion: reduce) {
  .reveal .w { color: var(--on-dark); transition: none; }
  .case__media img, .btn { transition: none; }
  .strip { animation: none; overflow-x: auto; overflow-y: hidden; }
  .hc, .hc *, .hc::after { transition: none; }
  .names ul { width: auto; flex-wrap: wrap; }
}
""".replace("LOGO", IMG["logo"])

JS_A = VIDEO_JS + """
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ps = [].slice.call(document.querySelectorAll('.reveal'));
  var words = [];
  ps.forEach(function (p) {
    var html = p.textContent.trim().split(/\\s+/).map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' ');
    p.innerHTML = html;
    words = words.concat([].slice.call(p.querySelectorAll('.w')));
  });
  if (reduce || !words.length) { words.forEach(function (w) { w.classList.add('on'); }); return; }
  var box = ps[0].parentNode, tick = false;
  function paint() {
    tick = false;
    var r = box.getBoundingClientRect();
    var t = (innerHeight * .85 - r.top) / (r.height * .8 + innerHeight * .2);
    var n = Math.round(Math.max(0, Math.min(1, t)) * words.length);
    words.forEach(function (w, i) { w.classList.toggle('on', i < n); });
  }
  addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(paint); } }, { passive: true });
  addEventListener('resize', paint);
  paint();
})();
"""


# Page entrance (GSAP + SplitText + ScrollTrigger, mirrored in assets/js/gsap), added by
# write() to every editorial page with a hero. The heading rises line by line out of a
# mask, then the crumb, intro, button and meta follow, and the picture under the hero
# (case pages) rises in. On the homepage each case study enters as it scrolls into view:
# the picture wipes up from the bottom while what is in it settles from a slight zoom,
# and the text beside it rises in order. The head script hides all of that before first
# paint, only when motion is allowed; each script shows its part in the same task that
# sets the start state, and a timeout shows everything anyway if GSAP never loads.
HERO_VISUAL = ".hero + .hero-shot > *, .hero + .hero-rec > *, .hero + .stagebar > .dev"
ENTRANCE_HEAD = """<style id="entrance-css">
html.hero-in .hero .crumb, html.hero-in .hero h1, html.hero-in .hero p, html.hero-in .hero .btn,
html.hero-in .hero .meta span, html.hero-in :is(VISUAL) { visibility: hidden; }
html.cases-in .cases .case__media, html.cases-in .cases .case__meta > * { visibility: hidden; }
.hero h1 .ln-mask { padding-bottom: .08em; margin-bottom: -.08em; }
</style>
<script id="entrance-flag">
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.documentElement.classList.add('hero-in', 'cases-in');
  setTimeout(function () { document.documentElement.classList.remove('hero-in', 'cases-in'); }, 3000);
}
</script>""".replace("VISUAL", HERO_VISUAL)

ENTRANCE_JS = """<script src="/assets/js/gsap/gsap.min.js"></script>
<script src="/assets/js/gsap/SplitText.min.js"></script>
<script src="/assets/js/gsap/ScrollTrigger.min.js"></script>
<script id="entrance-js">
(function () {
  var root = document.documentElement, hero = document.querySelector('.hero');
  function show() { root.classList.remove('hero-in'); }
  if (!hero || !root.classList.contains('hero-in') || !window.gsap || !window.SplitText) { show(); return; }
  gsap.registerPlugin(SplitText);
  // Split after the fonts load, so the lines break where they will stay.
  document.fonts.ready.then(function () {
    if (!root.classList.contains('hero-in')) return;  // the fallback already showed it
    var h1 = hero.querySelector('h1'), crumb = hero.querySelector('.crumb'), p = hero.querySelectorAll('p'),
        btn = hero.querySelector('.btn'), meta = hero.querySelectorAll('.meta span'),
        visual = document.querySelectorAll('VISUAL');
    var split = SplitText.create(h1, { type: 'lines', mask: 'lines', linesClass: 'ln', aria: 'auto' });
    split.masks.forEach(function (m) { m.classList.add('ln-mask'); });
    var rest = [crumb, p, btn, btn && btn.querySelector('span'), meta, visual].filter(function (x) { return x && (x.length === undefined || x.length); });
    show();  // same task as the start states below, so nothing paints in between
    var tl = gsap.timeline({
      defaults: { ease: 'expo.out' },
      // Back to plain text, so the heading reflows on resize.
      onComplete: function () { split.revert(); gsap.set(rest, { clearProps: 'all' }); }
    });
    if (crumb) tl.from(crumb, { autoAlpha: 0, y: 12, duration: 0.9 }, 0);
    tl.from(split.lines, { yPercent: 110, duration: 1.3, stagger: 0.11 }, crumb ? 0.08 : 0);
    if (p.length) tl.from(p, { autoAlpha: 0, y: 28, duration: 1.1, stagger: 0.08 }, 0.35);
    if (btn) tl.from(btn, { autoAlpha: 0, y: 20, duration: 1 }, 0.5)
              .from(btn.querySelector('span'), { xPercent: -60, autoAlpha: 0, duration: 0.9 }, 0.7);
    if (meta.length) tl.from(meta, { autoAlpha: 0, y: 14, duration: 0.9, stagger: 0.08 }, 0.62);
    if (visual.length) tl.from(visual, { autoAlpha: 0, y: 90, duration: 1.6, stagger: 0.1 }, 0.5);
  });
})();
(function () {
  var root = document.documentElement, cases = [].slice.call(document.querySelectorAll('.cases .case'));
  function show() { root.classList.remove('cases-in'); }
  if (!cases.length || !root.classList.contains('cases-in') || !window.gsap || !window.ScrollTrigger) { show(); return; }
  gsap.registerPlugin(ScrollTrigger);
  cases.forEach(function (c) {
    var media = c.querySelector('.case__media'), inner = media.firstElementChild,
        text = c.querySelectorAll('.case__meta > *');
    // The picture and the text each wait for their own way in, since they stack on phones.
    gsap.timeline({
      defaults: { ease: 'expo.out' },
      scrollTrigger: { trigger: media, start: 'top 92%', once: true },
      // The image's own hover zoom is a CSS transition; hand it back once this is done.
      onComplete: function () { gsap.set([media, inner], { clearProps: 'all' }); }
    })
      .set(inner, { transition: 'none' })
      .fromTo(media, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 0.75, ease: 'power3.out' })
      .from(inner, { scale: 1.08, duration: 1 }, 0);
    gsap.timeline({
      defaults: { ease: 'expo.out' },
      scrollTrigger: { trigger: c.querySelector('.case__meta'), start: 'top 92%', once: true },
      onComplete: function () { gsap.set(text, { clearProps: 'all' }); }
    })
      .from(text, { autoAlpha: 0, y: 18, duration: 0.7, stagger: 0.04 }, 0.1);
  });
  show();  // the start states above are set, so the cases can be shown
})();
</script>""".replace("VISUAL", HERO_VISUAL)


def add_entrance(html):
    if '<section class="wrap hero">' not in html:
        return html
    return html.replace("</head>", ENTRANCE_HEAD + "</head>", 1).replace("</body>", ENTRANCE_JS + "</body>", 1)


# The experience list as a timeline, on the editorial home and About pages: newest first,
# years on the left, a rail that fills as you scroll and a dot per role that pops as the rail
# reaches it. Roles with no dates on record (Guava, Bemind, the earlier agencies) sit
# together under "Before 2019".
TIMELINE_CSS = """
/* --nh is the role name's size; dots and years sit on the middle of its first line (--mid). */
.tl { --y: 168px; --nh: clamp(28px, 3.2vw, 44px); --mid: calc(var(--nh) * .525); position: relative; list-style: none; margin: clamp(40px, 5vw, 64px) 0 0; padding: 0; }
.tl::before, .tl .fill { content: ''; position: absolute; left: calc(var(--y) + 24px); top: var(--start, var(--mid)); bottom: var(--end, 14px); width: 1px; background: var(--line); }
.tl .fill { bottom: auto; height: 0; background: var(--ink); }
.tl li { position: relative; display: grid; grid-template-columns: var(--y) 48px minmax(0, 1fr); grid-template-areas: "yr dot body"; padding-bottom: clamp(48px, 5vw, 72px); }
.tl li:last-child { padding-bottom: 0; }
.tl .yr { grid-area: yr; padding-top: calc(var(--mid) - 6px); text-align: right; font: 500 12px/1 var(--mono); letter-spacing: .1em; color: var(--mute); }
.tl .dot { grid-area: dot; justify-self: center; position: relative; width: 11px; height: 11px; margin-top: calc(var(--mid) - 5.5px); border: 1px solid var(--ink); border-radius: 50%; background: var(--paper); transition: background-color .3s; }
.tl li.on .dot { background: var(--ink); }
.tl li.now .dot { border-color: var(--green); background: var(--green); }
.tl li.now .dot::after { content: ''; position: absolute; inset: -6px; border: 1px solid var(--green); border-radius: 50%; animation: tl-ping 2.4s cubic-bezier(.22, 1, .36, 1) infinite; }
@keyframes tl-ping { from { transform: scale(.4); opacity: 1; } to { transform: scale(1.6); opacity: 0; } }
.tl .body { grid-area: body; max-width: 40em; }
.tl b { display: block; font-weight: 500; font-size: var(--nh); letter-spacing: -.03em; line-height: 1.05; }
.tl span { display: block; margin-top: 10px; color: var(--ink); font-size: 16px; }
.tl p { margin: 14px 0 0; color: var(--ink-2); font-size: 16px; }
.tl li.era { padding-bottom: clamp(32px, 3.5vw, 48px); }
.tl li.era .yr { padding-top: 0; color: var(--ink); }
.tl li.era .dot { width: 23px; height: 1px; margin-top: 6px; border: 0; border-radius: 0; background: var(--ink); }
@media (max-width: 767px) {
  .tl { --y: 0px; }
  .tl::before, .tl .fill { left: 11px; }
  .tl li { grid-template-columns: 23px minmax(0, 1fr); grid-template-areas: "dot yr" "dot body"; column-gap: 16px; }
  /* On phones the years sit above the name, so the dot drops past them to the name. Roles
     with no dates skip the empty year row. */
  .tl .yr { text-align: left; padding-top: 0; }
  .tl .body { margin-top: 12px; }
  .tl .dot { margin-top: calc(24px + var(--mid) - 5.5px); }
  .tl li.nd .yr { display: none; }
  .tl li.nd .body { margin-top: 0; }
  .tl li.nd .dot { margin-top: calc(var(--mid) - 5.5px); }
  .tl li.era .yr { padding-top: 0; }
}
/* Entrance: each place rises in quickly as it comes into view, its years and lines a beat
   apart, and its dot scales up. Only when the script has marked the list (.anim), so the
   text is never hidden without it. */
.tl.anim li > .yr, .tl.anim li .body > * { opacity: 0; transform: translateY(14px); }
.tl.anim li .dot { transform: scale(0); }
.tl.anim li.era .dot { transform: scaleX(0); transform-origin: left; }
.tl.anim li.in > .yr, .tl.anim li.in .body > * { opacity: 1; transform: none;
  transition: opacity .4s cubic-bezier(.22, 1, .36, 1), transform .5s cubic-bezier(.22, 1, .36, 1); }
.tl.anim li.in .dot { transform: none; transition: transform .4s cubic-bezier(.34, 1.56, .64, 1), background-color .3s; }
.tl.anim li.in > .yr { transition-delay: .04s; }
.tl.anim li.in .body > :nth-child(2) { transition-delay: .06s; }
.tl.anim li.in .body > :nth-child(3) { transition-delay: .12s; }
/* Pop: when the rail reaches a dot it swells and settles, easing out, while two waves ripple
   out of it: a soft halo first, then a thin ring a beat later that travels further. */
.tl .dot { color: var(--ink); }
.tl li.now .dot { color: var(--green); }
.tl .dot::before { content: ''; position: absolute; inset: -1px; border: 1px solid currentColor; border-radius: 50%; opacity: 0; pointer-events: none; }
.tl.anim li.on:not(.era) .dot { animation: tl-pop .8s, tl-halo 1s cubic-bezier(.22, 1, .36, 1); }
.tl.anim li.on:not(.era) .dot::before { animation: tl-ring 1.3s cubic-bezier(.16, 1, .3, 1) .12s both; }
.tl li.era .dot::before { content: none; }
@keyframes tl-pop {
  0% { transform: scale(1); animation-timing-function: cubic-bezier(.22, 1, .36, 1); }
  30% { transform: scale(1.5); animation-timing-function: cubic-bezier(.33, 0, .2, 1); }
  100% { transform: scale(1); }
}
@keyframes tl-halo {
  from { box-shadow: 0 0 0 0 color-mix(in srgb, currentColor 30%, transparent); }
  to { box-shadow: 0 0 0 14px color-mix(in srgb, currentColor 0%, transparent); }
}
@keyframes tl-ring { from { transform: scale(1); opacity: .55; } to { transform: scale(4.4); opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .tl li.now .dot::after { animation: none; } }
"""
TIMELINE_JS = """
(function () {
  var tl = document.querySelector('.tl');
  if (!tl) return;
  var fill = tl.querySelector('.fill'), items = [].slice.call(tl.querySelectorAll('li'));
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches, queued = false;
  if (!still && window.IntersectionObserver) {
    tl.classList.add('anim');
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    items.forEach(function (li) { io.observe(li); });
  }
  function update() {
    queued = false;
    var r = tl.getBoundingClientRect(), line = still ? Infinity : innerHeight * 0.6;
    // The rail stops at the last dot, not at the bottom of the last description.
    var last = items[items.length - 1].querySelector('.dot').getBoundingClientRect();
    var end = r.bottom - (last.top + last.height / 2);
    tl.style.setProperty('--end', end + 'px');
    var first = items[0].querySelector('.dot').getBoundingClientRect(), start = first.top + first.height / 2 - r.top;
    tl.style.setProperty('--start', start + 'px');
    var top = r.top + start, len = r.height - start - end;
    fill.style.height = Math.max(0, Math.min(len, line - top)) + 'px';
    items.forEach(function (li) {
      var d = li.querySelector('.dot').getBoundingClientRect();
      li.classList.toggle('on', d.top + d.height / 2 <= line);
    });
  }
  function queue() { if (!queued) { queued = true; requestAnimationFrame(update); } }
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  update();
})();
"""


def experience_timeline(entries):
    out = ['<ol class="tl"><i class="fill" aria-hidden="true"></i>']
    era = False
    for co, role, yrs, txt in entries:
        if not yrs and not era:
            era = True
            out.append('<li class="era" aria-hidden="true"><small class="yr">Before 2019</small><i class="dot"></i></li>')
        cls = "now" if yrs.endswith("now") else ("" if yrs else "nd")
        out.append('<li' + (' class="%s"' % cls if cls else '') + '>'
                   '<small class="yr">' + (yrs.replace("–", " – ") if yrs else '') + '</small>'
                   '<i class="dot" aria-hidden="true"></i>'
                   '<div class="body"><b>' + co + '</b><span>' + role + '</span><p>' + txt + '</p></div></li>')
    out.append('</ol>')
    return ''.join(out)


def build_a():
    o = []
    a = o.append
    a(head("Bruno Leite – Product Designer (alt: editorial)",
           "Product designer from Recife with 15+ years on B2B and SaaS products.", CSS_A + TIMELINE_CSS, "#E7E7DB"))
    a('<body>')
    a('<header class="wrap hd"><a class="brand" href="/"><i></i>Bruno Leite</a>'
      '<nav class="nav"><a href="#work">Work</a>'
      '<a href="/sobre">About</a>'
      '<a class="btn" href="' + EMAIL + '">Email me<span>' + ARROW + '</span></a></nav></header>')

    a('<section class="wrap hero"><h1>Digital products that actually <em>feel\u00a0right.</em></h1>'
      '<div><p>I’m Bruno Leite, a product designer from Recife with 15+ years on B2B and SaaS '
      'products. I get a kick out of solving problems, and I’ll prototype in whatever it '
      'takes to find the answer, from paper to SwiftUI.</p>'
      '<a class="btn" href="#work">See the work<span>' + ARROW + '</span></a>'
      '<div class="meta"><span>Florianópolis, Brazil</span><span>Design + front-end</span></div>'
      '</div></section>')

    a('<div class="names"><ul aria-label="Where I have worked">' + ''.join(
        '<li>' + n + '</li>' for n in
        ["REISift", "Loadsmart", "CargoSense", "TerraNode", "Guava", "Bemind"]) + '</ul></div>')

    a(strip())

    a('<section class="dark"><div class="wrap intro"><div>'
      '<div class="label label--green">How I think about it</div>'
      '<p class="reveal">Solving problems through design is what gets me out of bed. I’m '
      'obsessed with the moment a solution clicks into place and you can feel it’s right.</p>'
      '<p class="reveal">Prototyping is how I get there. Napkins, paper mockups, JavaScript, '
      'SwiftUI: the faster an idea is in front of people, the faster I learn what works.</p></div>'
      '<div class="side"><div class="label">About Bruno</div>'
      '<div class="big">15+</div><h3>Years designing digital products</h3>'
      '<p>Real estate, freight, cold chain, field GIS and consumer iOS. Usually as the first or '
      'only designer on the product.</p><hr/>'
      '<div class="who"><i></i><div><b>Bruno Leite</b><small>Product designer</small></div></div>'
      '<p>From Recife, based in Florianópolis. Lately I design in the material too: '
      'TerraNode’s mocks ship as code, and I built Subjective in SwiftUI myself.</p>'
      '<a class="btn btn--light" href="' + EMAIL + '">Email me<span>' + ARROW + '</span></a>'
      '</div></div></section>')

    a('<section class="band"><div class="wrap nums">'
      '<div><b>1.5K</b><span>active accounts, from under 200, over about two and a half years.</span><small>REISift</small></div>'
      '<div><b>$250K+</b><span>monthly recurring revenue, from $30–40K, before the 2025 acquisition.</span><small>REISift</small></div>'
      '<div><b>18%</b><span>load board conversion, from under 5%, once carriers could book without calling.</span><small>Loadsmart</small></div>'
      '</div></section>')

    a('<section class="wrap sec" id="work"><div class="label label--green">Selected work</div>'
      '<div class="sec-head"><h2>Five products, from the brief <em>to what shipped.</em></h2>'
      '<p>B2B platforms, field tools and one app of my own. Each case study covers the problem '
      'as it was handed to me, how it changed, and what came out the other side.</p></div>'
      '<div class="cases">')
    n = len(CASES)
    for i, c in enumerate(CASES):
        if c["key"] == "subj":
            media = '<a class="case__media stage" href="' + c["href"] + '" tabindex="-1" aria-hidden="true">' + phone() + '</a>'
        else:
            stage = {"sift": "t-sift", "load": "t-ls", "terra": "t-tn"}.get(c["key"])
            cls = "case__media framed " + stage if stage else "case__media"
            media = ('<a class="' + cls + '" href="' + c["href"] + '" tabindex="-1" aria-hidden="true">'
                     '<img src="' + IMG[c["key"]] + '" alt="" loading="lazy"/></a>')
        tag = ('<span class="tag tag--live">In progress</span>' if c.get("progress")
               else '<span class="tag">Case %02d/%02d</span>' % (i + 1, n))
        a('<article class="case">' + media + '<div class="case__meta">' + tag +
          '<h3>' + c["name"] + '</h3><div class="disc">' + ' / '.join(c["tags"]) + '</div>'
          '<p class="brief">' + c["brief"] + '</p>'
          '<div class="res-l">' + c["label"] + ':</div><p class="res">' + c["result"] + '</p>'
          '<a class="link" href="' + c["href"] + '">Read the case study ' + NE + '</a></div></article>')
    a('</div></section>')

    a('<section class="wrap sec" id="process"><div class="label label--green">How I '
      'work</div><div class="sec-head"><h2>Three habits <em>behind every '
      'project.</em></h2><p>I don’t follow a fixed method, but these three hold whether the '
      'product is a CRM, a freight marketplace or an app of my own.</p></div><div '
      'class="steps"><div><b>01.</b><h3>Find the problem behind the brief</h3><p>Briefs '
      'describe symptoms. CargoSense asked for visibility and needed evidence. Loadsmart '
      'was competing with a phone call to a sales rep. I start by finding out which problem '
      'the product is there to solve.</p></div><div><b>02.</b><h3>Prototype to '
      'think</h3><p>I think by prototyping. I get something in front of people early and '
      'let what they do with it decide.</p></div><div><b>03.</b><h3>Stay through '
      'shipping</h3><p>I work next to engineering, and lately in the code, so what ships is '
      'what was designed. At REISift that meant twelve features shipped one at a time, each '
      'paying for the next.</p></div></div></section>')

    a('<section class="wrap sec" id="experience"><div class="label label--green">Experience</div>'
      '<div class="sec-head"><h2>Where I’ve <em>done it.</em></h2>'
      '<p>From Recife ad agencies and studios to US SaaS companies.</p></div>' + experience_timeline(ROLES) + '</section>')

    a('<footer class="dark ft"><div class="wrap">'
      '<div class="label label--green" style="color:var(--on-dark-mute);margin-bottom:32px">Get in touch</div>'
      '<h2>Got a problem <em>worth solving?</em></h2>'
      '<a class="btn btn--light" href="' + EMAIL + '">bruno@bleite.work<span>' + ARROW + '</span></a>'
      '<div class="cols"><div><small>Based in</small>Florianópolis, Brazil<br/>From Recife, Pernambuco</div>'
      '<div><small>Work</small>' + ''.join('<a href="' + c["href"] + '">' + c["name"] + '</a>' for c in CASES) + '</div>'
      '<div><small>Pages</small><a href="/">Current home</a><a href="/sobre">About</a><a href="/_alt/personal/">Alt: personal</a><a href="/_alt/line/">Alt: line</a></div>'
      '<div><small>Elsewhere</small><a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a></div></div>'
      '<div class="fine">© 2026 Bruno Leite</div></div></footer>')
    a('<script>' + JS_A + STRIP_JS + COUNT_JS + TIMELINE_JS + '</script></body></html>')
    return ''.join(o)


# ---------------------------------------------------------------------------
# B. Personal, after hiartem.com
# ---------------------------------------------------------------------------

CSS_B = """
:root {
  --bg: #000; --fg: #fff; --fg-2: rgba(255, 255, 255, .62); --fg-3: rgba(255, 255, 255, .4);
  --card: #141414; --card-line: rgba(255, 255, 255, .09);
  --paper: #fff; --ink: #0B0B0B; --ink-2: #5E5E5E; --ink-3: #9A9A9A; --soft: #F4F4F3; --soft-line: #E8E8E6;
  --green: #29D454; --green-2: #1FA843; --indigo: #6155F5; --teal: #1FA3A0;
  --col: 880px; --pad: 20px;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; scroll-padding-top: 80px; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 400 16px/1.55 'GSF', 'Google Sans Flex', system-ui, sans-serif; -webkit-font-smoothing: antialiased; }
a { color: inherit; }
img, video { display: block; max-width: 100%; }
.col { max-width: calc(var(--col) + var(--pad) * 2); margin: 0 auto; padding: 0 var(--pad); }
h1, h2 { margin: 0; text-wrap: balance; font-weight: 820; letter-spacing: -.045em; line-height: .9; }
h1 { font-size: clamp(64px, 12vw, 132px); }
h2 { font-size: clamp(48px, 8.4vw, 100px); }

/* floating nav */
.nav { position: fixed; z-index: 10; top: 12px; left: 50%; transform: translateX(-50%); width: min(var(--col), calc(100% - 24px)); display: flex; align-items: center; gap: 14px; padding: 6px 8px 6px 6px; border-radius: 12px; background: rgba(28, 28, 28, .82); -webkit-backdrop-filter: blur(14px) saturate(1.4); backdrop-filter: blur(14px) saturate(1.4); box-shadow: 0 0 0 1px rgba(255, 255, 255, .08), 0 10px 30px rgba(0, 0, 0, .25); font-size: 14px; }
.nav .mark { width: 30px; height: 30px; border-radius: 8px; background: linear-gradient(180deg, #2f2f2f, #161616); display: grid; place-items: center; box-shadow: inset 0 0 0 1px rgba(255, 255, 255, .12); }
.nav .mark::after { content: ''; width: 14px; height: 16px; background: var(--fg); -webkit-mask: url(LOGO) center / contain no-repeat; mask: url(LOGO) center / contain no-repeat; }
.nav a { text-decoration: none; color: var(--fg-2); transition: color .2s; }
.nav a:hover, .nav a.on { color: var(--fg); }
.nav .sp { flex: 1; }
.nav .hi { color: var(--fg); padding-right: 10px; border-right: 1px solid rgba(255, 255, 255, .14); }
.nav svg { display: block; }

/* hero */
.hero { padding-top: clamp(110px, 14vw, 150px); padding-bottom: 84px; overflow: hidden; }
.loc { display: flex; align-items: center; gap: 8px; margin-bottom: 18px; font-size: 13px; color: var(--fg-2); }
.loc::before { content: ''; width: 6px; height: 6px; border-radius: 50%; background: var(--green); box-shadow: 0 0 0 3px rgba(41, 212, 84, .2); }
.lede { margin: 22px 0 0; max-width: 30em; font-size: 19px; line-height: 1.45; color: var(--fg-2); text-wrap: pretty; }
.cards { position: relative; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); margin: 56px -10px 0; container-type: inline-size; }
.card { --r: 0deg; --y: 0px; position: relative; aspect-ratio: 1 / 1.08; margin: 0 -10px; border-radius: 16px; background: linear-gradient(180deg, #1c1c1c, #0f0f0f); box-shadow: inset 0 0 0 1px var(--card-line), 0 30px 60px rgba(0, 0, 0, .6); transform: translateY(var(--y)) rotate(var(--r)); transition: transform .5s cubic-bezier(.2, .8, .2, 1); overflow: hidden; }
.card:nth-child(1) { --r: -5deg; --y: 28px; z-index: 1; }
.card:nth-child(2) { --r: 3deg; --y: -6px; z-index: 2; }
.card:nth-child(3) { --r: 6deg; --y: 22px; z-index: 1; }
.card:hover { transform: translateY(calc(var(--y) - 10px)) rotate(calc(var(--r) * .4)); z-index: 3; }
.card > b { position: absolute; top: 0; left: 0; right: 0; padding: 12px 16px; font-size: 14px; font-weight: 600; border-bottom: 1px solid var(--card-line); background: rgba(255, 255, 255, .02); }
.card .art { position: absolute; inset: 44px 0 0; display: grid; place-items: center; }

/* card 1: chips */
.chips { position: relative; width: 78%; height: 70%; }
.chip { position: absolute; padding: .32em .6em .38em; border-radius: .38em; font-weight: 800; font-size: clamp(18px, 6.2cqw, 40px); letter-spacing: -.02em; line-height: 1; color: #fff; text-shadow: 0 1px 0 rgba(0, 0, 0, .25); box-shadow: inset 0 2px 0 rgba(255, 255, 255, .45), inset 0 -4px 0 rgba(0, 0, 0, .25), 0 12px 24px rgba(0, 0, 0, .45); }
.chip:nth-child(1) { top: 4%; left: 14%; background: linear-gradient(180deg, #6BF08D, #22B848); color: #0B3A18; text-shadow: 0 1px 0 rgba(255, 255, 255, .35); transform: rotate(-9deg); }
.chip:nth-child(2) { top: 36%; left: 0; background: linear-gradient(180deg, #46C9C4, #188B88); transform: rotate(-3deg); }
.chip:nth-child(3) { top: 64%; left: 22%; background: linear-gradient(180deg, #8C83FF, #4A3EE0); transform: rotate(-7deg); }

/* card 2: route */
.route { width: 86%; }
.route text { font: 600 12px 'GSF', sans-serif; fill: #fff; }
.route .yr { fill: var(--fg-3); font-weight: 500; font-size: 10px; }

/* card 3: record */
.rec { position: relative; width: 70%; aspect-ratio: 1; }
.disc { position: absolute; inset: 0; border-radius: 50%; background: repeating-radial-gradient(circle at 50% 50%, #111 0 2px, #1d1d1d 2px 3px), #111; box-shadow: 0 16px 40px rgba(0, 0, 0, .6), inset 0 0 0 1px rgba(255, 255, 255, .06); animation: spin 6s linear infinite; }
.disc::before { content: ''; position: absolute; inset: 0; border-radius: 50%; background: conic-gradient(from 30deg, transparent 0 10%, rgba(255, 255, 255, .14) 14%, transparent 20% 60%, rgba(255, 255, 255, .1) 64%, transparent 70%); }
.disc::after { content: 'B-SIDE'; position: absolute; inset: 33%; border-radius: 50%; background: radial-gradient(circle, #000 0 5%, var(--green) 6%); display: grid; place-items: center; font: 800 clamp(8px, 2.4cqw, 13px)/1 'GSF', sans-serif; letter-spacing: .08em; color: #0B3A18; }
.pan { position: absolute; right: -18%; bottom: -4%; width: 58%; transform: rotate(-18deg); filter: drop-shadow(0 12px 18px rgba(0, 0, 0, .6)); }
@keyframes spin { to { transform: rotate(360deg); } }

/* light sections */
.light { background: var(--paper); color: var(--ink); }
.sec { padding-top: clamp(88px, 12vw, 150px); }
.sec p.sub { margin: 22px 0 0; max-width: 34em; color: var(--ink-2); font-size: 17px; text-wrap: pretty; }
.stats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); margin-top: 56px; }
.stats div { padding: 0 24px; border-left: 1px solid var(--soft-line); }
.stats div:first-child { padding-left: 0; border-left: 0; }
.ico { width: 34px; height: 34px; border-radius: 9px; display: grid; place-items: center; background: #fff; box-shadow: 0 0 0 1px var(--soft-line), 0 2px 4px rgba(0, 0, 0, .06); margin-bottom: 18px; }
.stats b { display: block; font-size: 17px; font-weight: 650; }
.stats span { display: block; margin-top: 8px; color: var(--ink-2); font-size: 15px; line-height: 1.5; }

/* dial */
.how { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 48px; align-items: center; margin-top: 48px; }
.how ol { list-style: none; margin: 0; padding: 0; }
.how li { border-top: 1px solid var(--soft-line); }
.how li:last-child { border-bottom: 1px solid var(--soft-line); }
.how button { all: unset; box-sizing: border-box; width: 100%; cursor: pointer; display: block; padding: 16px 0; font-size: 17px; font-weight: 600; color: var(--ink-3); transition: color .2s; }
.how button:hover { color: var(--ink-2); }
.how button:focus-visible { outline: 2px solid var(--indigo); outline-offset: 4px; border-radius: 4px; }
.how li.on button { color: var(--ink); }
.how li p { margin: 0; max-height: 0; overflow: hidden; color: var(--ink-2); font-size: 15px; transition: max-height .45s ease, padding .45s ease; }
.how li.on p { max-height: 160px; padding-bottom: 18px; }
.dial { --a: -45deg; position: relative; width: min(100%, 340px); aspect-ratio: 1; margin: 0 auto; }
.ticks { position: absolute; inset: 0; border-radius: 50%; background: repeating-conic-gradient(from -135deg, #c9c9c6 0 .6deg, transparent .6deg 6deg); -webkit-mask: radial-gradient(circle, transparent 0 63%, #000 63.5% 68%, transparent 68.5%); mask: radial-gradient(circle, transparent 0 63%, #000 63.5% 68%, transparent 68.5%); clip-path: polygon(50% 50%, 0 100%, 0 0, 100% 0, 100% 100%); }
.nums4 span { position: absolute; font-size: 13px; color: var(--ink-3); font-weight: 600; transform: translate(-50%, -50%); }
.nums4 span.on { color: var(--ink); }
.knob { position: absolute; inset: 17%; border-radius: 50%; background: conic-gradient(from 0deg, #f5f5f5, #9a9a9a 12%, #e9e9e9 25%, #8d8d8d 38%, #f2f2f2 50%, #959595 62%, #ececec 75%, #8f8f8f 88%, #f5f5f5); box-shadow: 0 0 0 6px #1a1a1a, 0 0 0 7px #3a3a3a, 0 24px 50px rgba(0, 0, 0, .35); transform: rotate(var(--a)); transition: transform .7s cubic-bezier(.3, 1.4, .4, 1); }
.knob::before { content: ''; position: absolute; inset: 16%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #fafafa, #c8c8c8 60%, #a9a9a9); box-shadow: inset 0 2px 3px rgba(255, 255, 255, .8), 0 2px 6px rgba(0, 0, 0, .3); }
.knob::after { content: ''; position: absolute; left: 50%; top: 4%; width: 8px; height: 8px; margin-left: -4px; border-radius: 50%; background: var(--green); box-shadow: 0 0 10px var(--green); }

/* work grid */
.grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-top: 48px; }
.w { display: flex; flex-direction: column; text-decoration: none; border-radius: 14px; background: var(--soft); box-shadow: 0 0 0 1px var(--soft-line), 0 2px 6px rgba(0, 0, 0, .04); overflow: hidden; transition: box-shadow .25s, transform .25s; }
.w:hover { transform: translateY(-3px); box-shadow: 0 0 0 1px #dcdcd9, 0 14px 30px rgba(0, 0, 0, .08); }
.w > b { display: flex; justify-content: space-between; align-items: center; padding: 11px 14px; font-weight: 650; font-size: 15px; background: #fff; border-bottom: 1px solid var(--soft-line); }
.w > b small { font-weight: 500; color: var(--ink-3); margin-left: 6px; }
.w .pic { position: relative; aspect-ratio: 1.25; overflow: hidden; }
.w .pic img { position: absolute; left: 12%; top: 14%; width: 112%; max-width: none; border-radius: 8px; box-shadow: 0 0 0 1px rgba(0, 0, 0, .06), 0 20px 40px rgba(0, 0, 0, .14); transition: transform .6s cubic-bezier(.2, .8, .2, 1); }
.w:hover .pic img { transform: translate(-2%, -2%); }
.w .pic.ph { background: radial-gradient(110% 90% at 50% 0%, #8379FD 0%, #4B3FD8 60%, #2A1F9A 100%); display: grid; place-items: center; }
.w .pic.ph .phone { width: 30%; margin-top: 12%; }
.w .pic.ph2 img { left: 50%; top: 12%; width: 46%; transform: translateX(-50%); }
.w:hover .pic.ph2 img { transform: translate(-50%, -2%); }
.w > span { padding: 10px 14px; font-size: 13px; color: var(--ink-3); }
.w--hi .pic { display: grid; place-items: center; background: var(--soft); }
.stk { padding: .2em .45em .28em; border-radius: .3em; font-weight: 850; font-size: clamp(40px, 7vw, 76px); letter-spacing: -.04em; line-height: .9; text-align: center; color: #0B3A18; background: linear-gradient(180deg, #7EF39E, #22B848); box-shadow: inset 0 3px 0 rgba(255, 255, 255, .55), inset 0 -6px 0 rgba(0, 0, 0, .2), 0 0 0 6px #fff, 0 0 0 7px #d8d8d5, 0 24px 40px rgba(0, 0, 0, .18); transform: rotate(-6deg); transition: transform .4s cubic-bezier(.3, 1.5, .4, 1); }
.w--hi:hover .stk { transform: rotate(-2deg) scale(1.04); }

/* phone */
.phone { aspect-ratio: 9 / 19.5; border-radius: 15% / 7%; background: #0d0d10; padding: 3.2%; box-shadow: inset 0 0 0 1.5px #34343a, 0 24px 60px rgba(10, 6, 60, .45); }
.phone__screen { width: 100%; height: 100%; object-fit: cover; border-radius: 12.5% / 5.8%; background: #fff; }

/* gradient into story */
.fade { position: relative; margin-bottom: -1px; height: clamp(160px, 22vw, 260px); background: linear-gradient(180deg, #fff 0%, #CFF6DA 22%, #5ED989 42%, #0E5A4A 66%, #071C22 84%, #000 100%); }
.story { padding-bottom: 40px; }
.story h2 { padding-top: 40px; }
.ch { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 56px; align-items: center; padding: clamp(72px, 9vw, 120px) 0 0; }
.ch h3 { margin: 0 0 18px; font-size: clamp(32px, 4.4vw, 48px); font-weight: 820; letter-spacing: -.04em; line-height: .95; }
.ch h3 small { display: block; margin-bottom: 12px; font-size: 13px; font-weight: 500; letter-spacing: 0; color: var(--fg-3); }
.ch p { margin: 0 0 14px; color: var(--fg-2); font-size: 16px; text-wrap: pretty; }
.ch .vis { position: relative; aspect-ratio: 1.15; }
.ch .vis > * { position: absolute; border-radius: 10px; box-shadow: 0 0 0 5px #fff, 0 24px 50px rgba(0, 0, 0, .6); }
.ch .vis img { object-fit: cover; object-position: left top; background: #fff; }
.ch:nth-of-type(even) .txt { order: 2; }
.pc { width: 70%; aspect-ratio: 1.45; left: 12%; top: 16%; transform: rotate(-5deg); background: linear-gradient(160deg, #F7E7C6, #EBCB8B); color: #3B2A10; padding: 6%; display: flex; flex-direction: column; justify-content: space-between; }
.pc b { font-size: clamp(28px, 4vw, 44px); font-weight: 850; letter-spacing: -.04em; line-height: .9; }
.pc small { font-size: 12px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; opacity: .7; }
.pc i { position: absolute; right: 6%; top: 8%; width: 18%; aspect-ratio: .82; border: 2px dashed rgba(59, 42, 16, .45); border-radius: 4px; background: repeating-linear-gradient(45deg, rgba(41, 212, 84, .35) 0 4px, transparent 4px 8px); }
.v1 { width: 72%; aspect-ratio: 1.6; left: 4%; top: 6%; transform: rotate(-6deg); }
.v2 { width: 34%; aspect-ratio: .5; right: 6%; top: 22%; transform: rotate(7deg); object-position: center top !important; }
.v3 { width: 80%; aspect-ratio: 1.55; left: 8%; top: 14%; transform: rotate(4deg); }
.v4 { width: 64%; aspect-ratio: 1.6; left: 2%; top: 18%; transform: rotate(-4deg); }
.v5.phone { width: 30%; aspect-ratio: 9 / 19.5; right: 10%; top: 4%; transform: rotate(6deg); padding: 1.4%; box-shadow: inset 0 0 0 1.5px #34343a, 0 24px 50px rgba(0, 0, 0, .6); }

/* footer */
.ft { padding-top: clamp(110px, 14vw, 180px); padding-bottom: 32px; }
.ft p { margin: 22px 0 32px; max-width: 30em; color: var(--fg-2); font-size: 18px; }
.say { display: inline-flex; align-items: center; gap: 10px; padding: 14px 22px; border-radius: 999px; background: var(--fg); color: var(--bg); font-weight: 650; text-decoration: none; transition: transform .2s; }
.say:hover { transform: translateY(-2px); }
.ft .row { display: flex; flex-wrap: wrap; gap: 8px 28px; margin-top: clamp(72px, 10vw, 130px); padding-top: 22px; border-top: 1px solid rgba(255, 255, 255, .12); font-size: 14px; color: var(--fg-2); }
.ft .row a { text-decoration: none; }
.ft .row a:hover { color: var(--fg); }
.ft .row .sp { flex: 1; }

@media (max-width: 767px) {
  .nav .lk { display: none; }
  .cards { grid-template-columns: 1fr 1fr; margin-top: 44px; row-gap: 0; }
  .card:nth-child(3) { grid-column: 1 / -1; width: 56%; justify-self: center; margin-top: -18px; }
  .stats { grid-template-columns: 1fr; gap: 28px; }
  .stats div { padding: 28px 0 0; border-left: 0; border-top: 1px solid var(--soft-line); }
  .stats div:first-child { padding-top: 0; border-top: 0; }
  .how { grid-template-columns: 1fr; }
  .dial { width: 240px; order: -1; }
  .grid { grid-template-columns: 1fr; }
  .ch { grid-template-columns: 1fr; gap: 32px; }
  .ch:nth-of-type(even) .txt { order: 0; }
}
@media (prefers-reduced-motion: reduce) {
  .disc { animation: none; }
  .card, .knob, .w, .w .pic img, .how li p { transition: none; }
  html { scroll-behavior: auto; }
}
""".replace("LOGO", IMG["logo"])

JS_B = VIDEO_JS + """
(function () {
  // dial
  var items = [].slice.call(document.querySelectorAll('.how li'));
  var dial = document.querySelector('.dial'), labels = [].slice.call(document.querySelectorAll('.nums4 span'));
  var angles = [-120, -40, 40, 120];
  function pick(i) {
    items.forEach(function (li, j) { li.classList.toggle('on', i === j); li.querySelector('button').setAttribute('aria-expanded', i === j); });
    labels.forEach(function (l, j) { l.classList.toggle('on', i === j); });
    dial.style.setProperty('--a', angles[i] + 'deg');
  }
  items.forEach(function (li, i) { li.querySelector('button').addEventListener('click', function () { pick(i); }); });
  // place the numbers on the dial
  labels.forEach(function (l, j) {
    var a = (angles[j] - 90) * Math.PI / 180;
    l.style.left = (50 + 46 * Math.cos(a)) + '%'; l.style.top = (50 + 46 * Math.sin(a)) + '%';
  });
  pick(0);
  // nav state
  var links = [].slice.call(document.querySelectorAll('.nav .lk'));
  if (!('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      links.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id); });
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  ['work', 'story', 'contact'].forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
})();
"""

ICON_LI = ('<svg viewBox="0 0 16 16" width="15" height="15" aria-hidden="true"><path fill="currentColor" '
           'd="M3.6 5.6h-2V14h2V5.6zM2.6 1.8a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM14.4 9.3c0-2.3-1.3-3.8-3.2-3.8-1 '
           '0-1.7.5-2.1 1.1V5.6h-2V14h2V9.6c0-1.1.5-1.9 1.5-1.9.9 0 1.4.7 1.4 1.9V14h2.4V9.3z"/></svg>')
ICON_BE = ('<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path fill="currentColor" '
           'd="M6.1 7.6c.6-.3 1-.8 1-1.6 0-1.5-1.1-1.9-2.4-1.9H1v7.7h3.8c1.4 0 2.7-.7 2.7-2.3 0-1-.5-1.7-1.4-1.9zM2.7 '
           '5.4h1.6c.6 0 1.2.2 1.2.9s-.4.9-1 .9H2.7V5.4zm1.8 5.1H2.7V8.4h1.9c.8 0 1.2.3 1.2 1.1s-.6 1-1.3 1zM12.9 '
           '6.1c-1.8 0-3 1.3-3 3s1.1 3 3 3c1.4 0 2.4-.6 2.8-2h-1.5c-.2.5-.7.8-1.3.8-.9 0-1.4-.5-1.4-1.4h4.3c.1-1.9-1-3.4-2.9-3.4zm-1.4 '
           '2.4c0-.8.6-1.2 1.3-1.2.8 0 1.2.4 1.3 1.2h-2.6zM11 4.5h3.5v.9H11z"/></svg>')

STAT_ICONS = [
    '<svg viewBox="0 0 16 16" width="16" height="16"><path d="M9 1 3 9h4l-1 6 6-8H8l1-6z" fill="#0B0B0B"/></svg>',
    '<svg viewBox="0 0 16 16" width="16" height="16"><path d="M2 13h2V9H2v4zm4 0h2V6H6v7zm4 0h2V3h-2v10z" fill="#0B0B0B"/></svg>',
    '<svg viewBox="0 0 16 16" width="16" height="16"><path d="M8 2a6 6 0 1 0 0 12A6 6 0 0 0 8 2zm-1 9L4.5 8.5l1-1L7 9l3.5-3.5 1 1L7 11z" fill="#0B0B0B"/></svg>',
]


def build_b():
    o = []
    a = o.append
    a(head("Bruno Leite – Product Designer (alt: personal)",
           "Product designer from Recife with 15+ years on B2B and SaaS products.", CSS_B, "#000000"))
    a('<body>')
    a('<nav class="nav"><a class="mark" href="/" aria-label="Bruno Leite, current home"></a>'
      '<a class="lk" href="#work">Work</a><a class="lk" href="#story">Story</a>'
      '<a class="lk" href="/sobre">About</a><span class="sp"></span>'
      '<a class="hi" href="' + EMAIL + '">Say hi!</a>'
      '<a href="' + LINKEDIN + '" target="_blank" rel="noopener" aria-label="LinkedIn">' + ICON_LI + '</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener" aria-label="Behance">' + ICON_BE + '</a></nav>')

    # route card: four stops along a dashed curve
    route = (
        '<svg class="route" viewBox="0 0 220 200" aria-hidden="true">'
        '<path d="M24 172 C 60 150, 30 110, 80 104 S 150 98, 140 60 S 180 22, 198 26" fill="none" '
        'stroke="rgba(255,255,255,.28)" stroke-width="1.5" stroke-dasharray="4 5"/>'
        '<circle cx="24" cy="172" r="5" fill="#fff"/><circle cx="80" cy="104" r="5" fill="#fff"/>'
        '<circle cx="140" cy="60" r="5" fill="#fff"/><circle cx="198" cy="26" r="7" fill="#29D454"/>'
        '<text x="36" y="176">Recife studios</text><text class="yr" x="36" y="190">Bemind, Guava</text>'
        '<text x="92" y="108">Loadsmart</text><text class="yr" x="92" y="122">Freight</text>'
        '<text x="74" y="56" text-anchor="end">REISift</text><text class="yr" x="74" y="70" text-anchor="end">2020–2025</text>'
        '<text x="186" y="52" text-anchor="end">Now</text></svg>')
    pan = ('<svg class="pan" viewBox="0 0 120 60" aria-hidden="true"><ellipse cx="40" cy="30" rx="36" ry="26" '
           'fill="#2a2a2a"/><ellipse cx="40" cy="28" rx="30" ry="21" fill="#1a1a1a"/><ellipse cx="34" cy="26" '
           'rx="9" ry="7" fill="#fff"/><circle cx="36" cy="26" r="4" fill="#FFC53D"/><rect x="72" y="25" width="46" '
           'height="9" rx="4.5" fill="#3a3a3a"/></svg>')

    a('<header class="hero col"><div class="loc">Florianópolis, BR · Remote · Product designer</div>'
      '<h1>Bruno Leite</h1>'
      '<p class="lede">Product designer who gets a kick out of solving problems, and prototypes in '
      'whatever it takes to find the answer, from napkins to SwiftUI.</p>'
      '<div class="cards" aria-hidden="true">'
      '<div class="card"><b>What I design</b><div class="art"><div class="chips">'
      '<span class="chip">B2B</span><span class="chip">SaaS</span><span class="chip">iOS</span></div></div></div>'
      '<div class="card"><b>How I got here</b><div class="art">' + route + '</div></div>'
      '<div class="card"><b>Off-screen</b><div class="art"><div class="rec"><div class="disc"></div>' + pan +
      '</div></div></div></div></header>')

    a('<main class="light">')
    a('<section class="col sec" id="work"><h2>Where I’ve made a dent</h2>'
      '<p class="sub">Since 2019 I’ve designed B2B products end to end, usually as the first or '
      'only designer: research, flows, UI, and lately the front-end too.</p>'
      '<div class="stats">'
      '<div><i class="ico">' + STAT_ICONS[0] + '</i><b>15+ years in digital products</b><span>From '
      'Recife’s Porto Digital to US SaaS teams.</span></div>'
      '<div><i class="ico">' + STAT_ICONS[1] + '</i><b>$250K+ MRR at REISift</b><span>From '
      '$30–40K, as its first designer, through the 2025 acquisition.</span></div>'
      '<div><i class="ico">' + STAT_ICONS[2] + '</i><b>18% conversion at Loadsmart</b><span>Up from '
      'under 5%, once carriers could book a load without calling.</span></div>'
      '</div></section>')

    how = [
        ("Find the problem behind the brief",
         "Briefs describe symptoms. CargoSense asked for visibility and needed evidence; "
         "Loadsmart was competing with a phone call to a sales rep."),
        ("Prototype to think",
         "Prototyping isn’t a step in the process for me, it’s how I think. Napkins, "
         "paper, JavaScript, SwiftUI: whatever gets the idea in front of people fastest."),
        ("Design in the material",
         "When a screen is a live map or a gesture, a picture can’t hold it. TerraNode’s "
         "mocks ship as code, and I built Subjective in SwiftUI myself."),
        ("Ship one step at a time",
         "At REISift, twelve features shipped one at a time took the product from under 200 "
         "accounts to 1,500. Each one paid for the next."),
    ]
    a('<section class="col sec"><h2>How I work</h2><div class="how"><ol>' + ''.join(
        '<li><button type="button" aria-expanded="false">' + t + '</button><p>' + d + '</p></li>'
        for t, d in how) + '</ol>'
      '<div class="dial" aria-hidden="true"><div class="ticks"></div><div class="nums4">'
      '<span>1</span><span>2</span><span>3</span><span>4</span></div><div class="knob"></div></div>'
      '</div></section>')

    a('<section class="col sec"><h2>Selected work</h2><div class="grid">')
    for c in CASES:
        if c["key"] == "subj":
            pic = '<div class="pic ph">' + phone() + '</div>'
        else:
            pic = '<div class="pic"><img src="' + IMG[c["key"]] + '" alt="" loading="lazy"/></div>'
        a('<a class="w" href="' + c["href"] + '"><b><span>' + c["name"] +
          ('<small>In progress</small>' if c.get("progress") else '') + '</span>' + NE + '</b>' + pic +
          '<span>' + c["kind"] + '</span></a>')
    a('<a class="w w--hi" href="' + EMAIL + '"><b><span>What’s next?</span>' + NE + '</b>'
      '<div class="pic"><div class="stk">SAY<br/>HI!</div></div><span>bruno@bleite.work</span></a>')
    a('</div></section>')
    a('<div class="fade" style="margin-top:clamp(88px,12vw,150px)"></div></main>')

    a('<section class="col story" id="story"><h2>How I got here</h2>')
    chapters = [
        ("Recife", "Where it started",
         ["I’m a product designer from Recife, Pernambuco. My first years were at Bemind, in "
          "the Porto Digital tech hub, designing for international clients like Copa Airlines and for local "
          "brands like Moura Baterias and Pitú.",
          "Then Guava, a Recife software house, on client work across the US and Brazil."],
         '<div class="pc"><small>Porto Digital · PE</small><b>Greetings<br/>from Recife</b><i></i></div>'),
        ("Freight", "Loadsmart",
         ["Senior Designer, then Lead. For a while I was the only product designer there. I "
          "shipped the load board and the mobile app, and helped grow the team that came after: "
          "hiring, rituals, data-driven reviews."],
         '<img class="v1" src="' + IMG["load"] + '" alt="" loading="lazy"/>'
         '<img class="v2" src="' + IMG["load2"] + '" alt="" loading="lazy"/>'),
        ("Five years, one product", "REISift, 2020–2025",
         ["I joined as the only designer and helped turn a single-feature list tool into a full "
          "CRM, from the brand to the UI, until Dataflik acquired it in July 2025."],
         '<img class="v3" src="' + IMG["sift2"] + '" alt="" loading="lazy"/>'),
        ("In the material", "Now",
         ["Lately I design where the thing runs. TerraNode’s mocks live in its repository and "
          "ship as code. Subjective I built alone in SwiftUI, with AI in the workflow and the "
          "illustrations drawn by hand.",
          "Off-screen I make food and music. Same lesson as design: solid fundamentals, relentless "
          "iteration, and knowing when something needs more time."],
         '<img class="v4" src="' + IMG["terra"] + '" alt="" loading="lazy"/>' +
         phone("v5")),
    ]
    for t, k, ps, vis in chapters:
        a('<div class="ch"><div class="txt"><h3><small>' + k + '</small>' + t + '</h3>' +
          ''.join('<p>' + p + '</p>' for p in ps) + '</div><div class="vis" aria-hidden="true">' + vis + '</div></div>')
    a('</section>')

    a('<footer class="col ft" id="contact"><h2>Let’s build something</h2>'
      '<p>Got a problem that needs solving, or a product that should feel better than it does? '
      'I’d like to hear about it.</p>'
      '<a class="say" href="' + EMAIL + '">Say hi! ' + ARROW + '</a>'
      '<div class="row"><span>© 2026 Bruno Leite</span><span class="sp"></span>'
      '<a href="/">Current home</a><a href="/_alt/editorial/">Alt: editorial</a><a href="/_alt/line/">Alt: line</a>'
      '<a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a></div></footer>')
    a('<script>' + JS_B + '</script></body></html>')
    return ''.join(o)


# ---------------------------------------------------------------------------
# C. Line, after specia1ne.com
# ---------------------------------------------------------------------------

CSS_C = """
:root {
  --paper: #F2F1EB; --ink: #121212; --ink-2: #55554F; --ink-3: #8C8B84; --line: rgba(18, 18, 18, .12);
  --green: #29D454; --g-ink: #0B2A14; --g-line: rgba(11, 42, 20, .2);
  --mono: ui-monospace, 'SF Mono', Menlo, Consolas, monospace;
  --pad: clamp(16px, 2.6vw, 40px);
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 400 15px/1.55 'GSF', 'Google Sans Flex', system-ui, sans-serif; -webkit-font-smoothing: antialiased; }
a { color: inherit; }
img, video { display: block; max-width: 100%; }
.wrap { max-width: 1440px; margin: 0 auto; padding: 0 var(--pad); }
.mono { font: 500 11px/1.4 var(--mono); letter-spacing: .1em; text-transform: uppercase; }
.axis { background: linear-gradient(var(--line), var(--line)) 50% 0 / 1px 100% no-repeat; }
.mk { display: flex; gap: 12px; font: 500 11px/1 var(--mono); letter-spacing: .04em; }
.mk b { font-weight: 500; color: var(--green-text, #1A9E3C); }
.mk span { color: var(--ink-3); }
.br::before { content: '[ '; color: var(--br, #1A9E3C); }
.br::after { content: ' ]'; color: var(--br, #1A9E3C); }
h1, h2 { margin: 0; font-weight: 720; letter-spacing: -.04em; line-height: .98; }
h1 { font-size: clamp(44px, 7vw, 104px); }
h2 { font-size: clamp(34px, 3.6vw, 52px); line-height: 1.02; }

/* header */
.hd { display: flex; align-items: center; justify-content: space-between; height: 64px; border-bottom: 1px solid var(--line); }
.hd .name { font-weight: 650; font-size: 17px; letter-spacing: -.02em; text-decoration: none; }
.hd nav { display: flex; gap: 28px; }
.hd nav a { text-decoration: none; color: var(--ink-2); font: 500 11px/1 var(--mono); letter-spacing: .1em; text-transform: uppercase; }
.hd nav a:hover { color: var(--ink); }
.hd nav i { display: inline-grid; grid-template-columns: 4px 4px; gap: 2px; margin-left: 8px; vertical-align: -1px; }
.hd nav i::before, .hd nav i::after { content: ''; width: 4px; height: 4px; background: var(--green); box-shadow: 0 6px 0 var(--green); }

/* hero */
.hero { position: relative; min-height: calc(100svh - 64px); display: flex; flex-direction: column; padding-top: clamp(40px, 6vw, 88px); padding-bottom: 28px; }
.hero h1 { margin-top: 28px; max-width: 13.5em; }
.hero p { margin: 28px 0 0; max-width: 31em; color: var(--ink-2); font-size: 16px; }
.hero .foot { margin-top: auto; padding-top: 48px; display: flex; align-items: flex-end; justify-content: space-between; }
.where { display: flex; align-items: center; gap: 20px; color: var(--ink-2); }
.where::before { content: ''; width: 8px; height: 8px; background: var(--green); }
.talk { display: block; text-decoration: none; text-align: right; font-weight: 720; font-size: clamp(22px, 2.2vw, 30px); line-height: 1; letter-spacing: -.03em; }
.talk span { color: #1A9E3C; font-weight: 400; }
.talk:hover { color: #1A9E3C; }

/* work, on green */
.work { background: var(--green); color: var(--g-ink); --line: var(--g-line); --ink-3: rgba(11, 42, 20, .55); --green-text: var(--g-ink); --br: var(--g-ink); }
.shead { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; padding-top: 28px; }
.shead .mk { grid-column: 1; }
.shead .cnt { justify-self: end; color: var(--ink-3); }
.shead h2 { grid-column: 1; margin-top: 20px; }
.shead p { grid-column: 2; align-self: end; justify-self: end; margin: 0; max-width: 24em; text-align: right; color: var(--ink-2); }
.work .shead p { color: rgba(11, 42, 20, .75); }
.list { position: relative; margin-top: clamp(40px, 6vw, 80px); border-top: 1px solid var(--line); padding-bottom: clamp(80px, 10vw, 140px); }
.row { position: relative; display: grid; grid-template-columns: 1fr 44px 1fr; align-items: center; min-height: clamp(84px, 8.5vw, 116px); border-bottom: 1px solid var(--line); text-decoration: none; }
.row .nm { justify-self: end; padding-right: 18px; font-weight: 650; font-size: clamp(26px, 2.7vw, 40px); letter-spacing: -.035em; line-height: 1; color: var(--ink-3); transition: color .3s; }
.row .no { justify-self: center; width: 28px; height: 20px; display: grid; place-items: center; font: 500 10px/1 var(--mono); border: 1px solid var(--line); color: var(--ink-3); background: inherit; transition: background .3s, color .3s; }
.row .tx { padding-left: 18px; display: flex; align-items: center; gap: 24px; }
.row .tx div { flex: 1; }
.row .kd { color: var(--ink-3); transition: color .3s; }
.row .ln { margin: 6px 0 0; max-width: 30em; font-size: 14px; line-height: 1.45; opacity: 0; transform: translateY(4px); transition: opacity .3s, transform .3s; }
.row .ar { opacity: 0; transition: opacity .3s; }
.row .mt { position: absolute; left: 0; top: 50%; transform: translateY(-50%); max-width: calc(50% - 260px); opacity: 0; transition: opacity .3s; color: rgba(11, 42, 20, .7); }
.row.on .nm, .row:hover .nm { color: var(--g-ink); }
.row.on .no { background: var(--paper); color: var(--ink); border-color: var(--paper); }
.row.on .kd { color: var(--g-ink); }
.row.on .ln, .row.on .ar, .row.on .mt { opacity: 1; transform: none; }
.prev { position: absolute; left: 0; width: clamp(240px, 24vw, 340px); aspect-ratio: 16 / 10; pointer-events: none; z-index: 2; opacity: 0; transition: top .45s cubic-bezier(.2, .8, .2, 1), opacity .3s; }
.prev.on { opacity: 1; }
.prev > * { position: absolute; inset: 0; opacity: 0; transition: opacity .35s; box-shadow: 0 0 0 1px rgba(11, 42, 20, .25), 0 20px 40px rgba(11, 42, 20, .25); background: #fff; }
.prev > .on { opacity: 1; }
.prev img { width: 100%; height: 100%; object-fit: cover; object-position: left top; }
.prev .st { background: radial-gradient(110% 90% at 50% 0%, #8379FD 0%, #4B3FD8 60%, #2A1F9A 100%); display: grid; place-items: center; }
.prev .st .phone { width: 28%; margin-top: 18%; }
.phone { aspect-ratio: 9 / 19.5; border-radius: 15% / 7%; background: #0d0d10; padding: 3.2%; box-shadow: inset 0 0 0 1.5px #34343a; }
.phone__screen { width: 100%; height: 100%; object-fit: cover; border-radius: 12.5% / 5.8%; background: #fff; }
.row .mt { display: none; }

/* practice */
.prac { padding-bottom: clamp(80px, 10vw, 140px); }
.prac .shead .cnt { color: var(--ink-3); }
.prac .row { cursor: default; }
.prac .row .nm { color: var(--ink); }
.prac .row .no { background: #1A9E3C; color: #fff; border-color: #1A9E3C; }
.prac .row .ln { opacity: 1; transform: none; margin: 0; color: var(--ink-2); }
.prac .row.on .no { background: var(--ink); border-color: var(--ink); }
.prac .row::after { content: ''; position: absolute; left: calc(50% - .5px); top: 0; width: 1px; height: 100%; background: var(--ink); transform: scaleY(0); transform-origin: top; transition: transform .6s; }
.prac .row.on::after { transform: scaleY(1); }
.duo { display: grid; grid-template-columns: 1fr 44px 1fr; align-items: center; padding: 26px 0; border-bottom: 1px solid var(--line); }
.duo div:first-child { text-align: right; padding-right: 18px; }
.duo div:last-child { padding-left: 18px; }
.duo .mono { display: block; margin-bottom: 8px; color: #1A9E3C; }
.duo p { margin: 0; color: var(--ink-2); max-width: 26em; }
.duo div:first-child p { margin-left: auto; }
.duo i { justify-self: center; font: 500 11px/1 var(--mono); color: var(--ink-3); }
.duo i b { display: inline-block; width: 7px; height: 7px; background: var(--ink); margin: 0 4px; vertical-align: 0; }

/* about: the line */
.about { padding-bottom: clamp(80px, 10vw, 140px); }
.about .shead p { color: var(--ink-2); }
.tl { position: relative; margin-top: clamp(56px, 7vw, 96px); }
.tl::before { content: ''; position: absolute; left: calc(50% - 1px); top: 0; bottom: 0; width: 2px; background: var(--ink); transform: scaleY(var(--p, 0)); transform-origin: top; }
.tl .end { position: relative; z-index: 1; display: table; margin: 0 auto; padding: 6px 10px; background: var(--paper); border: 1px solid var(--ink); }
.tl .end.now { background: var(--green); border-color: var(--green); color: var(--g-ink); }
.st-row { display: grid; grid-template-columns: 1fr 44px 1fr; align-items: center; padding: clamp(28px, 3.4vw, 44px) 0; }
.st-row .dot { justify-self: center; width: 12px; height: 12px; background: var(--paper); border: 2px solid var(--ink); position: relative; z-index: 1; transition: background .3s; }
.st-row.on .dot { background: var(--green); border-color: var(--g-ink); }
.st-row .c { padding: 0 18px; }
.st-row .c:first-child { text-align: right; }
.st-row h3 { margin: 6px 0 6px; font-size: clamp(22px, 2.1vw, 30px); font-weight: 680; letter-spacing: -.03em; line-height: 1.05; }
.st-row p { margin: 0; color: var(--ink-2); max-width: 26em; font-size: 14px; }
.st-row .c:first-child p { margin-left: auto; }
.st-row .mono { color: var(--ink-3); }
.tl .sig { position: relative; z-index: 1; margin: clamp(28px, 3.4vw, 44px) auto; max-width: 30em; text-align: center; background: var(--paper); padding: 18px 8px; }
.tl .sig b { display: block; text-wrap: balance; font-size: clamp(22px, 2.1vw, 30px); font-weight: 700; letter-spacing: -.03em; line-height: 1.1; }
.tl .sig span { display: block; margin-top: 10px; color: var(--ink-2); }

/* contact */
.contact { border-top: 1px solid var(--line); }
.contact .box { display: block; width: min(100%, 440px); margin: clamp(56px, 8vw, 110px) auto; padding: 40px 28px 28px; background: var(--green); color: var(--g-ink); text-align: center; text-decoration: none; transition: transform .3s cubic-bezier(.2, .8, .2, 1); }
.contact .box:hover { transform: translateY(-4px); }
.contact .box b { display: block; font-size: clamp(22px, 2.2vw, 28px); font-weight: 700; letter-spacing: -.03em; padding-bottom: 24px; border-bottom: 1px solid var(--g-line); --br: rgba(11, 42, 20, .55); }
.contact .box span { display: block; margin-top: 18px; font: 500 11px/1 var(--mono); letter-spacing: .06em; }
.contact .box u { text-underline-offset: 3px; }
.ft { display: flex; justify-content: space-between; align-items: center; gap: 20px; padding: 22px 0; border-top: 1px solid var(--line); color: var(--ink-2); }
.ft div { display: flex; flex-wrap: wrap; gap: 8px 24px; }
.ft a { text-decoration: none; }
.ft a:hover { color: var(--ink); }

@media (max-width: 860px) {
  .axis { background: none; }
  .hd nav a:not(:last-child) { display: none; }
  .shead { grid-template-columns: 1fr; gap: 0; }
  .shead .cnt { display: none; }
  .shead p { grid-column: 1; justify-self: start; text-align: left; margin-top: 18px; }
  .row { grid-template-columns: 40px 1fr; grid-template-areas: 'no nm' '. tx'; row-gap: 4px; padding: 22px 0; align-items: baseline; }
  .row .no { grid-area: no; justify-self: start; }
  .row .nm { grid-area: nm; justify-self: start; padding: 0; color: var(--g-ink); }
  .row .tx { grid-area: tx; padding: 0; }
  .row .kd { color: var(--g-ink); }
  .row .ln, .row .ar { opacity: 1; transform: none; }
  .row .ar { display: none; }
  .prev { display: none; }
  .row .thumb { display: block; margin-top: 14px; aspect-ratio: 16 / 10; overflow: hidden; box-shadow: 0 0 0 1px rgba(11, 42, 20, .25); background: #fff; }
  .row .thumb img { width: 100%; height: 100%; object-fit: cover; object-position: left top; }
  .row .thumb.st { background: radial-gradient(110% 90% at 50% 0%, #8379FD 0%, #4B3FD8 60%, #2A1F9A 100%); display: grid; place-items: center; }
  .row .thumb.st .phone { width: 26%; margin-top: 16%; }
  .prac .row::after { display: none; }
  .duo { grid-template-columns: 1fr; gap: 20px; }
  .duo div:first-child { text-align: left; padding: 0; }
  .duo div:first-child p { margin-left: 0; }
  .duo div:last-child { padding: 0; }
  .duo i { display: none; }
  .tl::before { left: 5px; }
  .tl .end { margin: 0; }
  .st-row { grid-template-columns: 12px 1fr; column-gap: 20px; }
  .st-row .dot { grid-column: 1; grid-row: 1; justify-self: start; }
  .st-row .c { grid-column: 2; grid-row: 1; padding: 0; text-align: left !important; }
  .st-row .c:empty { display: none; }
  .st-row .c:first-child p { margin-left: 0; }
  .tl .sig { text-align: left; margin-left: 32px; padding-left: 0; }
  .hero .foot { flex-direction: column; align-items: flex-start; gap: 28px; }
  .talk { text-align: left; }
  .ft { flex-direction: column; align-items: flex-start; }
}
@media (min-width: 861px) { .row .thumb { display: none; } }
@media (prefers-reduced-motion: reduce) {
  .row *, .prev, .prev > *, .contact .box, .prac .row::after { transition: none !important; }
}
"""

JS_C = VIDEO_JS + """
(function () {
  // local time, Florianopolis
  var fmt = new Intl.DateTimeFormat('en-GB', { timeZone: 'America/Sao_Paulo', hour: '2-digit', minute: '2-digit' });
  var clocks = [].slice.call(document.querySelectorAll('[data-clock]'));
  function t() { var s = fmt.format(new Date()); clocks.forEach(function (c) { c.textContent = s; }); }
  t(); setInterval(t, 20000);

  var wide = matchMedia('(min-width: 861px)');
  // the row nearest the middle of the screen is active, in each list
  function lists() {
    [].forEach.call(document.querySelectorAll('[data-list]'), function (list) {
      var rows = [].slice.call(list.querySelectorAll('.row'));
      var mid = innerHeight / 2, best = 0, bd = 1e9;
      rows.forEach(function (r, i) { var b = r.getBoundingClientRect(); var d = Math.abs(b.top + b.height / 2 - mid); if (d < bd) { bd = d; best = i; } });
      if (list._hover != null) best = list._hover;
      rows.forEach(function (r, i) { r.classList.toggle('on', i === best); });
      var cnt = document.querySelector(list.getAttribute('data-list'));
      if (cnt) cnt.textContent = ('0' + (best + 1)).slice(-2) + ' / ' + ('0' + rows.length).slice(-2);
      var prev = list.querySelector('.prev');
      if (prev) {
        var lb = list.getBoundingClientRect(), rb = rows[best].getBoundingClientRect();
        var inView = lb.top < innerHeight * .7 && lb.bottom > innerHeight * .3;
        prev.classList.toggle('on', inView && wide.matches);
        var top = rb.top - lb.top + rb.height / 2 - prev.offsetHeight / 2;
        prev.style.top = Math.max(0, Math.min(top, list.offsetHeight - prev.offsetHeight)) + 'px';
        var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
        [].forEach.call(prev.children, function (c, i) {
          c.classList.toggle('on', i === best);
          var v = c.querySelector('video[data-managed]');
          if (v) { (i === best && inView && !still) ? v.play().catch(function(){}) : v.pause(); }
        });
      }
    });
  }
  [].forEach.call(document.querySelectorAll('[data-list]'), function (list) {
    [].forEach.call(list.querySelectorAll('.row'), function (r, i) {
      r.addEventListener('mouseenter', function () { list._hover = i; lists(); });
      r.addEventListener('focus', function () { list._hover = i; lists(); });
    });
    list.addEventListener('mouseleave', function () { list._hover = null; lists(); });
  });

  // the about line draws as you scroll
  var tl = document.querySelector('.tl'), stops = [].slice.call(document.querySelectorAll('.st-row'));
  function line() {
    if (!tl) return;
    var b = tl.getBoundingClientRect();
    var p = Math.max(0, Math.min(1, (innerHeight * .6 - b.top) / b.height));
    tl.style.setProperty('--p', p);
    stops.forEach(function (s) { var d = s.querySelector('.dot').getBoundingClientRect(); s.classList.toggle('on', d.top < innerHeight * .6); });
  }
  var tick = false;
  function frame() { tick = false; lists(); line(); }
  addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(frame); } }, { passive: true });
  addEventListener('resize', frame);
  frame();
})();
"""

LINE_META = {
    "sift": "2020–2025 · Lead designer",
    "load": "Senior designer, then lead",
    "cargo": "Sole designer · about six months",
    "terra": "July 2026 to now · Design + front-end",
    "subj": "Solo · Unreleased",
}
LINE_ONE = {
    "sift": "From a list-stacking tool to a full CRM: 200 to 1,500 accounts, $30–40K to $250K+ MRR.",
    "load": "A load board carriers book from without calling. Conversion from under 5% to 18%.",
    "cargo": "A cold-chain platform where the record of custody turned out to be the product.",
    "terra": "A map-based field data platform whose mocks live in the repository and ship as code.",
    "subj": "An iOS app for understanding how your habits affect each other. Built in SwiftUI.",
}
LINE_KIND = {"sift": "Real estate CRM", "load": "Freight marketplace", "cargo": "Cold chain · IoT",
             "terra": "GIS · Field data", "subj": "Personal · iOS"}


def build_c():
    o = []
    a = o.append
    a(head("Bruno Leite – Product Designer (alt: line)",
           "Product designer from Recife with 15+ years on B2B and SaaS products.", CSS_C, "#F2F1EB"))
    a('<body>')
    a('<div class="wrap"><header class="hd"><a class="name" href="/">Bruno Leite</a>'
      '<nav><a href="#work">Work</a><a href="#practice">Practice</a><a href="#about">About</a>'
      '<a href="#contact">Contact<i></i></a></nav></header></div>')

    a('<section class="wrap axis hero"><div class="mk"><b>01</b><span>/</span>Hello</div>'
      '<h1>Digital products that actually feel right, from the first sketch to the shipped build.</h1>'
      '<p>I’m Bruno Leite, a product designer from Recife with 15+ years on B2B and SaaS '
      'products. Research, interface and, lately, the front-end too.</p>'
      '<div class="foot"><div class="where mono"><span>Based in Brazil</span><span><span data-clock>--:--</span> Florianópolis</span></div>'
      '<a class="talk" href="' + EMAIL + '"><span>[</span> Let’s<br/>talk <span>]</span></a></div></section>')

    # work
    a('<section class="work" id="work"><div class="wrap axis">'
      '<div class="shead"><div class="mk"><b>02</b><span>/</span>Selected work</div>'
      '<div class="mono cnt">Active <span id="wc">01 / 05</span></div>'
      '<h2>Selected work,<br/>from brief to build.</h2>'
      '<p>Five products: three B2B platforms, a field tool, and an app of my own.</p></div>'
      '<div class="list" data-list="#wc">')
    prev = []
    for i, c in enumerate(CASES):
        k = c["key"]
        if k == "subj":
            media = '<div class="st">' + phone() + '</div>'
            thumb = '<div class="thumb st">' + phone() + '</div>'
        else:
            media = '<img src="' + IMG[k] + '" alt="" loading="lazy"/>'
            thumb = '<div class="thumb"><img src="' + IMG[k] + '" alt="" loading="lazy"/></div>'
        prev.append('<div>' + media + '</div>')
        a('<a class="row" href="' + c["href"] + '"><span class="nm">' + c["name"] + '</span>'
          '<span class="no">%02d</span>' % (i + 1) +
          '<span class="tx"><div><span class="mono kd">' + LINE_KIND[k] +
          (' · In progress' if c.get("progress") else '') + '</span>'
          '<p class="ln">' + LINE_ONE[k] + '</p>' + thumb + '</div><span class="ar">' + NE + '</span></span></a>')
    a('<div class="prev" aria-hidden="true">' + ''.join(prev) + '</div>')
    a('</div></div></section>')

    # practice
    prac = [
        ("Find the problem behind the brief", "Briefs describe symptoms. I find the one the product is there to solve."),
        ("Prototype to think", "Paper, JavaScript, SwiftUI: whatever puts the idea in front of people fastest."),
        ("Design in the material", "When a screen is a live map or a gesture, I design it where it runs."),
        ("Ship one step at a time", "Small releases, each one paying for the next."),
    ]
    a('<section class="wrap axis prac" id="practice">'
      '<div class="shead"><div class="mk"><b>03</b><span>/</span>Practice</div>'
      '<div class="mono cnt">In focus <span id="pc">01 / 04</span></div>'
      '<h2>People see the screen.<br/>The problem is what it’s for.</h2>'
      '<p>I work on both: the problem a product exists to solve, and the interface people use every day.</p></div>'
      '<div class="list" data-list="#pc" style="padding-bottom:0">')
    for i, (t, d) in enumerate(prac):
        a('<div class="row"><span class="nm">' + t + '</span><span class="no">%02d</span>' % (i + 1) +
          '<span class="tx"><p class="ln">' + d + '</p></span></div>')
    a('</div><div class="duo"><div><span class="mono">Problem</span><p>Research, reframes and flows that '
      'decide what the product is for.</p></div><i>[<b></b>]</i><div><span class="mono">Interface</span>'
      '<p>Hierarchy, rhythm and interaction that make it clear to use.</p></div></div></section>')

    # about
    stops = [
        ("Bemind", "Senior Designer · Recife",
         "Porto Digital’s tech hub: Copa Airlines, Moura Baterias, Pitú.", 0),
        ("Guava", "Senior Designer · Recife",
         "Client projects for US and Brazilian markets at a Recife software house.", 1),
        ("Loadsmart", "Senior, then Lead Designer",
         "Shipped the load board and the mobile app, and helped grow the design team.", 0),
        ("REISift", "Lead Designer · 2020–2025",
         "The only designer, from list tool to full CRM, through the 2025 acquisition.", 1),
        ("TerraNode & Subjective", "Now",
         "Designs that ship as code, and an iOS app I built myself in SwiftUI.", 0),
    ]
    a('<section class="wrap axis about" id="about">'
      '<div class="shead"><div class="mk"><b>04</b><span>/</span>About</div><span></span>'
      '<h2>One line, from Recife<br/>to the shipped build.</h2>'
      '<p>Fifteen years of product design, usually as the first or only designer in the room.</p></div>'
      '<div class="tl"><div class="end mono">Recife, PE</div>')
    for n, (t, k, d, side) in enumerate(stops):
        c = '<div class="c"><span class="mono">' + k + '</span><h3>' + t + '</h3><p>' + d + '</p></div>'
        a('<div class="st-row">' + (c if side == 0 else '<div class="c"></div>') + '<i class="dot"></i>' +
          (c if side == 1 else '<div class="c"></div>') + '</div>')
        if n == 3:
            a('<div class="sig"><b>Solving problems through design is what gets me out of bed.</b>'
              '<span>Outside of design I make food and music. Same fundamentals, same iterating.</span></div>')
    a('<div class="end now mono">Now</div></div></section>')

    # contact
    a('<section class="contact" id="contact"><div class="wrap axis" style="padding-top:28px">'
      '<div class="shead"><div class="mk"><b>05</b><span>/</span>Contact</div><span></span>'
      '<h2>Let’s make something<br/>that feels right.</h2>'
      '<p>For product work that needs a clear problem and a careful build.</p></div>'
      '<a class="box" href="' + EMAIL + '"><b class="br">Start a conversation</b>'
      '<span>or write directly <u>bruno@bleite.work</u></span></a>'
      '<footer class="ft mono"><div><span>Bruno Leite © 2026</span>'
      '<a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a>'
      '<a href="/">Current home</a><a href="/_alt/editorial/">Alt: editorial</a>'
      '<a href="/_alt/personal/">Alt: personal</a></div>'
      '<div class="where"><span>Based in Brazil</span><span><span data-clock>--:--</span> Florianópolis</span></div>'
      '</footer></div></section>')
    a('<script>' + JS_C + '</script></body></html>')
    return ''.join(o)


# Every page with an editorial version, and where that version lives. Editorial pages link
# to one another through this map; a page's own "current version" link is left alone.
EDITORIAL = {
    "/work/sift": "/_alt/editorial/sift/",
    "/work/loadsmart": "/_alt/editorial/loadsmart/",
    "/work/cargosense": "/_alt/editorial/cargosense/",
    "/work/terranode": "/_alt/editorial/terranode/",
    "/work/subjective": "/_alt/editorial/subjective/",
    "/sobre": "/_alt/editorial/about/",
}


def editorialize(html, rel):
    """Point an editorial page's links at the other editorial pages, except its own original."""
    own = {"_alt/editorial/about/index.html": "/sobre"}.get(rel)
    if own is None and rel.startswith("_alt/editorial/") and rel.count("/") == 3:
        own = "/work/" + rel.split("/")[2]
    for src, dst in EDITORIAL.items():
        if src != own:
            html = html.replace('href="%s"' % src, 'href="%s"' % dst)
    return html


# The EN | PT switch in the editorial menu. Both languages share paths: an English page at
# /_alt/editorial/<page>/ has its Portuguese twin at /_alt/editorial/pt/<page>/.
LANG_CSS = """<style id="lang-switch">
.lang { position: relative; display: inline-flex; padding: 3px; border: 1px solid var(--line); border-radius: 999px; font: 500 11px/1 var(--mono); letter-spacing: .12em; }
.lang::before { content: ''; position: absolute; top: 3px; bottom: 3px; left: 3px; width: 40px; border-radius: 999px; background: var(--ink); transition: transform .3s cubic-bezier(.22, 1, .36, 1); }
.lang.pt::before { transform: translateX(40px); }
.nav .lang a { position: relative; z-index: 1; display: inline-flex; align-items: center; justify-content: center; width: 40px; height: 26px; border-radius: 999px; color: var(--mute); text-decoration: none; transition: color .2s; }
.nav .lang a:hover { color: var(--ink); text-decoration: none; }
.nav .lang a[aria-current] { color: var(--paper); }
.nav .lang a:focus-visible { outline: 2px solid var(--ink); outline-offset: 2px; }
.hd .nav a[aria-current="page"] { text-decoration: underline; text-underline-offset: 4px; }
/* One width for "Email me" and "Fale comigo", so switching language doesn't resize the
   button and shift the switch beside it. */
.hd .nav .btn { min-width: 10em; justify-content: space-between; }
@media (max-width: 991px) { .nav .lang a { display: inline-flex; } }
@media (max-width: 767px) {
  .hd .brand, .hd .nav .btn { white-space: nowrap; }
  .hd .nav { gap: 12px; }
}
/* Up to 479px, which covers the widest phones (440px), the button keeps only its arrow;
   with the full label the nav runs past the screen and the page pans sideways. */
@media (max-width: 479px) {
  .hd .brand { font-size: 18px; gap: 8px; }
  .hd .nav .btn { min-width: 0; font-size: 0; gap: 0; padding: 6px; }
}
@media (prefers-reduced-motion: reduce) { .lang::before { transition: none; } }
</style>"""
LANG_JS = """<script>
document.querySelectorAll('.lang a:not([aria-current])').forEach(function (a) {
  a.addEventListener('click', function (e) {
    if (e.metaKey || e.ctrlKey || e.shiftKey || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    e.preventDefault();
    var sw = a.parentNode;
    sw.classList.toggle('pt'); sw.classList.toggle('en');
    setTimeout(function () { location.href = a.href; }, 240);
  });
});
</script>"""


def lang_paths(rel):
    """The English and Portuguese URLs of an editorial page, from either language's file path."""
    page = rel[len("_alt/editorial/"):-len("index.html")]
    if page.startswith("pt/"):
        page = page[3:]
    return "/_alt/editorial/" + page, "/_alt/editorial/pt/" + page


def lang_switch(rel, lang):
    en, pt = lang_paths(rel)
    cur = ' aria-current="true"'
    return ('<span class="lang %s" role="group" aria-label="Language / Idioma">'
            '<a href="%s" lang="en" hreflang="en"%s>EN</a>'
            '<a href="%s" lang="pt-BR" hreflang="pt-BR"%s>PT</a></span>'
            % (lang, en, cur if lang == "en" else "", pt, cur if lang == "pt" else ""))


def add_lang_switch(html, rel, lang):
    nav = html.index('<nav class="nav">')
    btn = html.index('<a class="btn"', nav)
    html = html[:btn] + lang_switch(rel, lang) + html[btn:]
    return html.replace("</head>", LANG_CSS + "</head>", 1).replace("</body>", LANG_JS + "</body>", 1)


# The sticky header, over the original site's progressive blur (assets/css/site.css,
# .progressive-blur_wrap): a fixed strip of ten backdrop-blurred bands, 3rem at the
# top falling off by 1.9x a band, each masked to its slice so the blur fades out
# downward, with the original navbar's faint dark tint over the top.
PBLUR_MASKS = [
    "#000 0% 10%, #0000 30%",
    "#0000 0%, #000 10% 20%, #0000 40%",
    "#0000 0%, #000 20% 30%, #0000 50%",
    "#0000 10%, #000 30% 40%, #0000 60%",
    "#0000 20%, #000 40% 50%, #0000 70%",
    "#0000 30%, #000 50% 60%, #0000 80%",
    "#0000 40%, #000 60% 70%, #0000 90%",
    "#0000 50%, #000 70% 80%, #0000 100%",
    "#0000 60%, #000 80% 90%, #0000 100%",
    "#0000 70%, #000 90%, #0000 100%",
]
STICKY_CSS = ('<style id="sticky-nav">\n'
              '/* The page runs under the phone status bar (viewport-fit=cover), so the blur reaches\n'
              '   up behind it; the page and the header start below it. */\n'
              'html { scroll-padding-top: calc(112px + env(safe-area-inset-top, 0px)); }\n'
              'body { padding-top: env(safe-area-inset-top, 0px); }\n'
              '.wrap, .hero-rec { padding-left: max(var(--pad), env(safe-area-inset-left, 0px)); '
              'padding-right: max(var(--pad), env(safe-area-inset-right, 0px)); }\n'
              '.hd { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 60; }\n'
              '.hd .brand, .hd .nav { color: var(--ink); transition: color .3s; }\n'
              '/* Over a dark section the logo and the menu each turn light, as the original nav did\n'
              '   on dark heroes. */\n'
              '.hd .on-dark { --ink: #E7E7DB; --paper: #161815; --line: rgba(231, 231, 219, .24); --mute: #A3A69C; }\n'
              '.hd .btn, .hd .lang::before { transition: background-color .3s, color .3s, gap .25s, transform .3s cubic-bezier(.22, 1, .36, 1); }\n'
              '.pblur { position: fixed; inset: 0 0 auto; z-index: 59; height: calc(10vw + env(safe-area-inset-top, 0px)); '
              'min-height: calc(12rem + env(safe-area-inset-top, 0px)); '
              'pointer-events: none; overflow: clip; }\n'
              '.pblur::after { content: ""; position: absolute; inset: 0 0 auto; height: 96px; '
              'background: linear-gradient(#0000001a, #fff0); }\n'
              '.pblur i { position: absolute; inset: 0; }\n'
              '/* Safari on iOS 26 keeps the status bar out of the page and fills it with the background\n'
              '   of a fixed element at the top. A blur has no colour to lend, so without this strip the\n'
              '   page shows through there unblurred. Safari ignores a strip under about 8px, and reads\n'
              '   its colour once, at load. The strip sits under the blur, and the script keeps it the\n'
              '   colour of what is behind, so it never shows as a band of its own. */\n'
              '.sbar { position: fixed; top: 0; left: 0; right: 0; height: 8px; z-index: 58; '
              'pointer-events: none; background: var(--paper); transition: background-color .3s; }\n'
              '@supports (-webkit-touch-callout: none) { .pblur::after { display: none; } }\n'
              '/* The name shows only at the very top. Once the page scrolls it wipes back into the\n'
              '   carton, and it comes back only when the page is at the top again. */\n'
              '.hd .brand .bn { display: inline-block; clip-path: inset(0); transition: clip-path .55s '
              'cubic-bezier(.22, 1, .36, 1), transform .55s cubic-bezier(.22, 1, .36, 1), opacity .4s; }\n'
              '.hd.away .brand .bn { clip-path: inset(0 100% 0 0); transform: translateX(-12px); opacity: 0; '
              'pointer-events: none; transition-duration: .45s, .45s, .3s; }\n'
              '/* Hovering the logo picks the milk carton up and shakes it: it grows, then wobbles\n'
              '   in quick bursts for as long as the pointer stays. Size and shake are separate\n'
              '   properties, so letting go eases it back down instead of snapping. */\n'
              '.hd .brand i { transform-origin: 50% 60%; transition: scale .45s cubic-bezier(.34, 1.56, .64, 1); }\n'
              '.hd .brand:hover i, .hd .brand:focus-visible i { scale: 1.3; '
              'animation: carton-shake 1.5s cubic-bezier(.36, .07, .19, .97) .08s infinite; }\n'
              '@keyframes carton-shake {\n'
              '  0%, 52%, 100% { rotate: 0deg; translate: 0 0; }\n'
              '  6% { rotate: -16deg; translate: -1px -3px; }\n'
              '  13% { rotate: 14deg; translate: 1px 1px; }\n'
              '  20% { rotate: -12deg; translate: -1px -2px; }\n'
              '  27% { rotate: 9deg; translate: 1px 1px; }\n'
              '  34% { rotate: -6deg; translate: 0 -1px; }\n'
              '  41% { rotate: 3deg; translate: 0 0; }\n'
              '  47% { rotate: -1deg; }\n'
              '}\n'
              '@media (prefers-reduced-motion: reduce) { .hd .brand .bn { transition: opacity .2s; } '
              '.hd.away .brand .bn { clip-path: none; transform: none; } '
              '.hd .brand:hover i, .hd .brand:focus-visible i { animation: none; } }\n' +
              ''.join('.pblur i:nth-child(%d) { -webkit-backdrop-filter: blur(%.4frem); backdrop-filter: blur(%.4frem); '
                      '-webkit-mask: linear-gradient(%s); mask: linear-gradient(%s); }\n'
                      % (n + 1, 3 / 1.9 ** n, 3 / 1.9 ** n, m, m) for n, m in enumerate(PBLUR_MASKS)) +
              '</style>')
PBLUR = ('<div class="sbar" aria-hidden="true"></div>'
         '<div class="pblur" aria-hidden="true">' + '<i></i>' * len(PBLUR_MASKS) + '</div>')
# Reads the background behind the logo and behind the menu (the nearest ancestor that
# paints one; a gradient counts by its first colour; pictures count as light, SVG shapes
# by their fill) and marks each of them on-dark on its own.
STICKY_JS = """<script id="sticky-nav-js">
(function () {
  var hd = document.querySelector('.hd'), brand = hd && hd.querySelector('.brand'), nav = hd && hd.querySelector('.nav');
  if (!hd || !document.elementsFromPoint) return;
  function lum(c) {
    var m = c && c.match(/rgba?\\(([\\d.]+),\\s*([\\d.]+),\\s*([\\d.]+)(?:,\\s*([\\d.]+))?/);
    if (!m || (m[4] !== undefined && +m[4] < .5)) return null;
    return (.2126 * m[1] + .7152 * m[2] + .0722 * m[3]) / 255;
  }
  function darkAt(x, y) {
    var els = document.elementsFromPoint(x, y);
    for (var i = 0; i < els.length; i++) {
      if (hd.contains(els[i]) || els[i].closest('.pblur')) continue;
      var t = els[i].tagName.toLowerCase();
      // Screenshots and other pictures count as light; an SVG shape by its fill.
      if (/^(img|video|canvas|image|picture)$/.test(t)) return false;
      if (els[i] instanceof SVGElement && t !== 'svg') {
        var f = lum(getComputedStyle(els[i]).fill);
        if (f !== null) return f < .4;
      }
      for (var el = els[i]; el && el.nodeType === 1; el = el.parentElement) {
        var cs = getComputedStyle(el);
        var l = /gradient/.test(cs.backgroundImage) ? lum(cs.backgroundImage) : lum(cs.backgroundColor);
        if (l !== null) return l < .4;
      }
      return false;
    }
    return false;
  }
  // The colour of the page at the top edge, for the status bar strip: the first element
  // there that paints a background, looking past pictures and the nav itself.
  var sbar = document.querySelector('.sbar');
  function colorAt(x, y) {
    var els = document.elementsFromPoint(x, y);
    for (var i = 0; i < els.length; i++) {
      if (hd.contains(els[i]) || els[i].closest('.pblur, .sbar')) continue;
      for (var el = els[i]; el && el.nodeType === 1; el = el.parentElement) {
        var cs = getComputedStyle(el), g = cs.backgroundImage.match(/rgba?\\([^)]*\\)/);
        if (/gradient/.test(cs.backgroundImage) && g && lum(g[0]) !== null) return g[0];
        if (lum(cs.backgroundColor) !== null) return cs.backgroundColor;
      }
    }
    return '';
  }
  var queued = false;
  function check() {
    queued = false;
    hd.classList.toggle('away', scrollY > 4);
    if (sbar) sbar.style.backgroundColor = colorAt(innerWidth / 2, 1);
    var b = brand.getBoundingClientRect(), n = nav.getBoundingClientRect(), y = b.top + b.height / 2;
    brand.classList.toggle('on-dark', darkAt(b.left + b.width / 2, y));
    nav.classList.toggle('on-dark', darkAt(n.left + n.width / 2, y));
  }
  function queue() { if (!queued) { queued = true; requestAnimationFrame(check); } }
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  check();
})();
</script>"""


def add_sticky_nav(html):
    return (html.replace("</head>", STICKY_CSS + "</head>", 1)
                .replace('content="width=device-width, initial-scale=1"',
                         'content="width=device-width, initial-scale=1, viewport-fit=cover"', 1)
                .replace('<header class="wrap hd">', PBLUR + '<header class="wrap hd">', 1)
                .replace('<a class="brand" href=', '<a class="brand" aria-label="Bruno Leite" href=', 1)
                .replace('<i></i>Bruno Leite</a>', '<i></i><span class="bn">Bruno Leite</span></a>', 1)
                .replace("</body>", STICKY_JS + "</body>", 1))


# One footer for every editorial page: where Bruno is, the five cases, the two other pages,
# and his profiles. It replaces whatever columns a builder wrote, so the pages can't drift.
FOOTER_COLS = (
    '<div class="cols">'
    '<div><small>Based in</small>Florianópolis, Brazil<br/>From Recife, Pernambuco</div>'
    '<div><small>Work</small>' + ''.join(
        '<a href="/_alt/editorial/%s/">%s</a>' % (slug, name) for slug, name in
        [("sift", "REISift"), ("loadsmart", "Loadsmart"), ("cargosense", "CargoSense"),
         ("terranode", "TerraNode"), ("subjective", "Subjective")]) + '</div>'
    '<div><small>Pages</small><a href="/_alt/editorial/">Home</a><a href="/_alt/editorial/about/">About</a></div>'
    '<div><small>Elsewhere</small>'
    '<a href="https://www.linkedin.com/in/brunoleitelima/" target="_blank" rel="noopener">LinkedIn</a>'
    '<a href="https://www.behance.net/brunoleite" target="_blank" rel="noopener">Behance</a></div>'
    '</div>')


def unify_footer(html):
    html, n = re.subn(r'<div class="cols">(?:<div>.*?</div>)+</div>(?=<div class="fine">)', FOOTER_COLS, html, count=1)
    if n != 1:
        raise SystemExit("no footer columns to replace")
    return html


def write(rel, html):
    if rel.startswith("_alt/editorial/"):
        html = editorialize(html, rel)
        html = unify_footer(html)
        html = add_footer_motion(html, IMG["logo"])
        html = add_lang_switch(html, rel, "en")
        html = add_sticky_nav(html)
        html = add_entrance(html)
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", rel, "(%d KB)" % (len(html.encode()) // 1024))


if __name__ == "__main__":
    write("_alt/editorial/index.html", build_a())
    write("_alt/personal/index.html", build_b())
    write("_alt/line/index.html", build_c().replace('href="/work/subjective"', 'href="/_alt/line/subjective/"'))

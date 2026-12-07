#!/usr/bin/env python3
"""Compose the Subjective case study from the site's own components.

    python3 tools/build_subjective.py

Like CargoSense and TerraNode, this page is authored here rather than mirrored
from Webflow. The page chrome — nav, hero title, overview, section pills,
statement bands, insight boxes, footer — uses the classes site.css already
ships, so it sits alongside the other case studies.

Unlike them, it adds one block of its own CSS and JS, the SHOWCASE below,
because Subjective is the only native mobile app in the portfolio and flat
screenshots undersold it. The showcase follows the presentation on avec.ai:
colour stages with real iPhone frames rising from their bottom edge, a sticky
scroll story where the phone changes screen as the steps go by, and headlines
that fill in word by word. The frames are CSS around the raw screens, not baked
into the images, so they stay sharp at any size. Everything degrades to static
when the visitor prefers reduced motion, and to a stacked layout on phones.

The section icons are lifted out of the mirrored Loadsmart page by their label
rather than retyped. Run tools/mirror.py first if work/loadsmart/ is missing.

Deliberately omitted from the Webflow markup: data-w-id attributes,
style="opacity:0" and the lottie embed. Those drive per-page Webflow
interactions keyed to a page id this page does not have, and without them the
elements would stay invisible.

Everything on this page is drawn from the subjective-ios repository: its
SwiftUI views, its SwiftData model and its onboarding copy. The screens are the
app itself, running in the iOS simulator in light mode on its built-in sample
data, not mockups. The app is unreleased, so there is no outcome data, and the
page says so rather than inventing any. See REVIEW.md for what still needs
Bruno.
"""
import os, re, sys

import screens_carousel as sc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DONOR = os.path.join(ROOT, "work/loadsmart/index.html")
OUT = os.path.join(ROOT, "work/subjective/index.html")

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
        sys.exit("build_subjective: no section icon for %r, have %s"
                 % (label, sorted(_ICONS)))
    return _ICONS[label]


def pill(label, icon_label=None):
    return ('<div class="section-title"><div class="section-title-icon w-embed">%s</div>'
            '<div>%s<br/></div><div class="section-title-bg"></div></div>'
            % (icon(icon_label or label).replace('fill="#29d454"', 'fill="currentColor"'),
               label))


def statement(label, heading):
    """The full-width darker band the site uses for its How-might-we moment."""
    return ('<section class="section-overview darker"><div class="container">'
            '<div class="statement-wrapper"><div class="insight-header">%s<br/></div>'
            '<h4 class="heading-3">%s<br/></h4></div></div></section>' % (label, heading))


def box(header, body, cls="insight-box"):
    return ('<div class="%s"><div class="insight-header">%s<br/></div>'
            '<div>%s</div></div>' % (cls, header, body))


def takeaway(header, body):
    """The wider four-up card the outcome section uses."""
    return ('<div class="insight-box marginless"><div class="insight-header m-bottom">%s'
            '<br/></div><div class="copy-regular-h">%s</div></div>' % (header, body))


def caption(text):
    return '<div class="statement-wrapper"><div class="caption">%s</div></div>' % text


# ---------------------------------------------------------------- showcase --

SCREEN = "/assets/media/subjective-screen-%s.jpg"

# What each screen shows, for alt text. Keyed by the name in SCREEN.
ALT = {
    "sign-in": "The sign-in screen: Track What Matters to You, the Subjective logo, "
               "and Apple, Google and email sign-in",
    "onboarding": "Onboarding step one, Track Your Habits, with a hand-drawn figure "
                  "walking past Exercise Hours and Outdoor Walking tags",
    "empty-state": "The empty journal: a hand-drawn face, the line Wow, it's quiet in "
                   "here, and buttons to create a first variable or start with presets",
    "journal": "The journal: a week strip, then variables with their latest value as "
               "a coloured dot, a check or cross, an emoji, or a number with its change",
    "swipe": "A journal row swiped left, revealing three round buttons, 1, 3 and 5, "
             "in red, yellow and blue",
    "variables": "The journal scrolled down, each variable type summarised differently: "
                 "dots, checkmarks, totals and percentage changes",
    "dial": "The numeric check-in sheet: Reading Time at 25 minutes, set on a "
            "horizontal ruler dial, with a Check-in button",
    "insights": "The Insights tab: Outside Your Norm cards for stress, screen hours, "
                "sleep quality and energy, each with a sparkline",
    "detail": "Sleep Quality detail: a weekly average of 3.5, all-time peak and "
              "average, check-ins and streak, and two AI insights",
    "new-variable": "The New Variable sheet: Coffee, measured in cups, a five-way type "
                    "picker, an Is more better toggle and a live preview of the row",
    "connect": "Onboarding step three, Connect The Dots: See how your variables relate "
               "to each other, over a cluster of linked circles, and a Get Started button",
    "settings": "Settings: an Enable Notifications toggle, Connect Apple Health, Apple "
                "Watch and Oura Ring, a note on how health data is used, and Log out",
}


# Screen recordings from the simulator, trimmed and joined, 660px wide, no
# audio. Each plays over its still screen, which doubles as the poster.
CLIP = "/assets/media/subjective-clip-%s.mp4"
CLIP_ALT = {
    "onboarding": "Screen recording: onboarding step one, Track Your Habits, where a "
                  "hand-drawn figure walks in a loop past Exercise Hours and Outdoor "
                  "Walking tags",
    "swipe": "Screen recording: a scale row is swiped left and checked in with 5, "
             "then a yes-or-no row is swiped and checked in with a tick",
    "dial": "Screen recording: Reading Time is swiped open, the dial is scrubbed "
            "from 1 to 22 minutes, and Check-in updates the row from 45 to 22",
    "empty-state": "Screen recording: the empty journal, where a hand-drawn face "
                   "glances around and blinks in front of a softly pulsing circle, "
                   "above the line Wow, it's quiet in here and buttons to create a "
                   "first variable or start with presets",
    "connect": "Screen recording: onboarding step three, Connect The Dots, where "
               "circles drift apart and dashed lines draw between them",
}


def _screen(name, active):
    cls = ' class="is-active"' if active else ""
    if name.startswith("clip:"):
        n = name[5:]
        return ('<video%s src="%s" poster="%s" muted loop playsinline preload="metadata" '
                'aria-label="%s"></video>' % (cls, CLIP % n, SCREEN % n, CLIP_ALT[n]))
    return '<img src="%s" alt="%s" loading="lazy"%s/>' % (SCREEN % name, ALT[name], cls)


def device(*names, cls="", lead=False):
    """An iPhone frame around one screen, or several stacked to cross-fade.

    A name of the form "clip:<n>" is a screen recording, with screen <n> as its
    poster.
    """
    imgs = "".join(_screen(n, k == 0) for k, n in enumerate(names))
    return ('<div class="sj-device%s%s"><div class="sj-screen">%s</div></div>'
            % (" sj-lead" if lead else "", " " + cls if cls else "", imgs))


def stage(tone, inner, title=None):
    t = ('<p class="sj-stage__title sj-reveal">%s</p>' % title) if title else ""
    return '<div class="sj-stage sj-stage--%s">%s%s</div>' % (tone, t, inner)


def row(*devices):
    return '<div class="sj-row">%s</div>' % "".join(devices)


def scrolly(steps):
    """Steps on the left, a pinned phone on the right that follows them.

    `steps` is a list of (screen, header, body). On narrow screens the pin is
    hidden and every step carries its own phone instead.
    """
    text = "".join(
        '<div class="sj-step%s"><div class="insight-header">%s<br/></div>'
        '<h3 class="heading-3">%s</h3><div class="copy-regular-h">%s</div>%s</div>'
        % (" is-active" if k == 0 else "", "%d / %d" % (k + 1, len(steps)), h, b,
           device(s, cls="sj-step__device"))
        for k, (s, h, b) in enumerate(steps))
    dots = "".join('<i%s></i>' % (' class="is-active"' if k == 0 else "")
                   for k in range(len(steps)))
    return ('<div class="sj-scrolly"><div class="sj-steps">%s</div>'
            '<div class="sj-pin"><div class="sj-dots" aria-hidden="true">%s</div>%s</div>'
            '</div>' % (text, dots, device(*[s for s, _, _ in steps])))


SHOWCASE_CSS = '''<style id="subjective-showcase">
/* Subjective showcase. Brand indigo is the app's own (Color asset, #6155F5);
   plum, lilac and coral come from the hand-drawn illustrations. */
:root { --sj-indigo:#6155F5; --sj-indigo-deep:#2A1F8F; --sj-plum:#33093D;
        --sj-lilac:#E9E6FF; --sj-sand:#F3EFE8; --sj-coral:#F2807B; }

/* The site keys its accent to one variable per project, as .body-3.sift does
   for Sift's blue. Subjective's is the app's indigo. The pill icons are drawn
   in currentColor so they follow it. */
.body-3.subjective { --_project-colors---brand-color: var(--sj-indigo); }

/* The site's horizontal grid has four columns, and every row on this page holds
   three cards, which left a hole on the right. Keep each card at the four-up
   width and centre the row, and centre the odd card at the two-up size too. */
.grid-4.horizontal.sj-three { --g: 40px; display: flex; flex-wrap: wrap;
  justify-content: center; gap: var(--g); }
.sj-three > .insight-box { flex: 0 1 calc((100% - 3 * var(--g)) / 4); }
@media screen and (max-width: 991px) { .grid-4.horizontal.sj-three { --g: 20px; } }
@media screen and (max-width: 767px) {
  .sj-three > .insight-box { flex-basis: calc((100% - var(--g)) / 2); } }
@media screen and (max-width: 479px) { .sj-three > .insight-box { flex-basis: 100%; } }

/* Hero bento. Tiles are size containers so the phones inside scale with
   them (cqw) and keep their frame proportions at every width. */
.sj-hero { padding-top: 170px; background: linear-gradient(180deg, #313A42 0%, #171717 100%); }
.sj-hero__head { display: flex; justify-content: space-between; align-items: flex-end; gap: 48px; }
.sj-hero__title { display: flex; flex-direction: column; gap: 24px; min-width: 0; }
.sj-crumb { display: flex; gap: 16px; font-size: 18px; letter-spacing: .08em; text-transform: uppercase; }
.sj-crumb span:first-child { color: #B3BAC2; font-weight: 500; }
/* One line beside the tagline, as in the design. At 76px the line is ~1010px,
   wider than the page's 1120px column leaves, so it scales with the space
   that is left (100vw minus gutters, tagline and gap) and tops out at 58px. */
.sj-hero .heading-2 { margin: 0; white-space: nowrap; line-height: 1.02; letter-spacing: -.01em;
  font-weight: 300; font-size: clamp(40px, calc((100vw - 428px) * .075), 58px); }
.sj-hero .heading-2 strong { font-weight: 700; }
.sj-hero__tag { flex: 0 0 300px; margin: 0 0 8px; font-size: 20px; line-height: 1.5;
  color: #C3C9D0; letter-spacing: 0; text-wrap: pretty; }
/* 340 / 400 / 340 in the page's 1120px column, scaling together below it. */
.sj-bento { display: grid; grid-template-columns: minmax(0, 340fr) minmax(0, 400fr) minmax(0, 340fr);
  gap: 20px; margin-top: clamp(40px, 7vw, 96px); height: clamp(170px, 42vw, 500px); }
.sj-tile { position: relative; overflow: hidden; container-type: inline-size; border-radius: 32px 32px 0 0;
  background: linear-gradient(180deg, #6C60F5 0%, #3A2CC0 55%, #171717 100%); }
.sj-tile--lead { background: linear-gradient(180deg, #8379FD 0%, #5E52F1 45%, #2B1E9A 75%, #171717 100%); }
.sj-tile .sj-device { position: absolute; left: 50%; transform: translateX(-50%); }
.sj-tile--side .sj-device { --w: min(250px, 74cqw); bottom: calc(var(--w) * -.24); }
.sj-tile--lead .sj-device { --w: min(320px, 80cqw); top: clamp(16px, 4vw, 56px);
  box-shadow: inset 0 0 0 1.5px #2c2c31, inset 0 0 0 3px #0d0d10, 0 30px 80px rgba(20, 10, 90, .5); }

/* Device: a CSS iPhone frame around a raw 660x1433 screen. --w drives every
   proportion, so a frame can be sized with one custom property. */
.sj-device { --w: 280px; flex: none; position: relative; width: var(--w);
  padding: calc(var(--w) * .034); border-radius: calc(var(--w) * .158);
  background: #0d0d10;
  box-shadow: inset 0 0 0 1.5px #2c2c31, inset 0 0 0 3px #0d0d10,
              0 40px 80px -30px rgba(18, 8, 60, .55), 0 14px 30px -14px rgba(0, 0, 0, .45); }
.sj-screen { position: relative; aspect-ratio: 660 / 1433; overflow: hidden;
  border-radius: calc(var(--w) * .125); background: #fff; }
.sj-screen img, .sj-screen video { position: absolute; inset: 0; width: 100%; height: 100%;
  object-fit: cover; opacity: 0; transition: opacity .45s ease; }
.sj-screen .is-active, .sj-screen > :only-child { opacity: 1; }
/* The Dynamic Island, measured off the simulator: 30% wide, 2.2% from the top. */
.sj-screen::after { content: ""; position: absolute; z-index: 2; top: 2.16%; left: 35%;
  width: 30%; height: 4.06%; border-radius: 999px; background: #000; }

/* Stage: a rounded colour panel the phones rise out of. */
.sj-stage { position: relative; overflow: hidden; border-radius: 32px;
  margin: 48px 0 16px; padding: clamp(40px, 6vw, 80px) clamp(20px, 4vw, 56px) 0; text-align: center; }
.sj-stage--indigo { background: radial-gradient(120% 90% at 50% 0%, #8379FF 0%, var(--sj-indigo) 38%, var(--sj-indigo-deep) 100%); color: #fff; }
.sj-stage--plum   { background: radial-gradient(90% 120% at 85% 20%, #5B1A6B 0%, var(--sj-plum) 60%); color: #fff; }
.sj-stage--sand   { background: var(--sj-sand); color: #17171a; }
.sj-stage--coral  { background: radial-gradient(110% 90% at 50% 0%, #FFA49C 0%, var(--sj-coral) 55%, #D95F66 100%); color: #2a0b1f; }
.sj-stage__title { max-width: 17em; margin: 0 auto clamp(32px, 5vw, 56px);
  font-size: clamp(26px, 3.4vw, 46px); line-height: 1.12; letter-spacing: -.02em; font-weight: 500; }

/* Phones bottom-aligned and cut by the stage's lower edge. */
.sj-row { display: flex; justify-content: center; align-items: flex-end; gap: clamp(14px, 3vw, 48px); }
.sj-row .sj-device { --w: clamp(150px, 21vw, 270px); margin-bottom: calc(var(--w) * -.62); }
.sj-row .sj-device.sj-lead { --w: clamp(180px, 25vw, 320px); margin-bottom: calc(var(--w) * -.42); }
.sj-stage--indigo .sj-row, .sj-stage--sand .sj-row, .sj-stage--coral .sj-row { padding-bottom: 0; }

/* Split stage: words on one side, a tilted phone on the other. */
.sj-split { display: grid; grid-template-columns: 1fr 1fr; align-items: center; gap: 32px;
  text-align: left; padding-bottom: clamp(40px, 6vw, 80px); }
.sj-split .sj-stage__title { margin: 0 0 20px; }
.sj-split .sj-sub { max-width: 26em; opacity: .72; font-size: 17px; line-height: 1.55; }
.sj-tilt { display: flex; justify-content: center; perspective: 1800px; }
.sj-tilt .sj-device { --w: clamp(200px, 22vw, 290px);
  transform: rotateX(16deg) rotateY(-18deg) rotateZ(6deg); transition: transform 1.1s cubic-bezier(.2, .7, .2, 1); }
.sj-tilt.is-in .sj-device { transform: rotateX(10deg) rotateY(-12deg) rotateZ(4deg); }

/* Scroll story. */
.sj-scrolly { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(32px, 6vw, 96px); margin-top: 24px; }
.sj-steps { padding: 14vh 0; }
.sj-step { min-height: 68vh; display: flex; flex-direction: column; justify-content: center;
  opacity: .3; transition: opacity .4s ease; }
.sj-step.is-active { opacity: 1; }
.sj-step .heading-3 { margin: 8px 0 12px; }
.sj-step__device { display: none; }
.sj-pin { position: sticky; top: 12vh; height: 76vh; display: flex; align-items: center; justify-content: center;
  border-radius: 32px; background: var(--sj-lilac); overflow: hidden; }
.sj-pin .sj-device { --w: min(290px, calc((76vh - 80px) / 2.24)); }
.sj-dots { position: absolute; right: 22px; top: 50%; transform: translateY(-50%); display: grid; gap: 10px; }
.sj-dots i { display: block; width: 6px; height: 6px; border-radius: 6px; background: rgba(42, 31, 143, .25);
  transition: height .3s ease, background .3s ease; }
.sj-dots i.is-active { height: 22px; background: var(--sj-indigo); }

/* Headlines that fill in word by word as they cross the viewport. */
.sj-reveal .w { opacity: .22; transition: opacity .25s linear; }
.sj-reveal .w.on, .sj-reveal.is-done .w { opacity: 1; }

@media (max-width: 991px) {
  .sj-hero__head { flex-direction: column; align-items: flex-start; gap: 20px; }
  .sj-hero .heading-2 { white-space: normal; font-size: clamp(40px, 7.4vw, 66px); }
  .sj-hero__tag { flex: none; max-width: 30em; font-size: 18px; }
  .sj-bento { gap: 12px; }
}
@media (max-width: 767px) {
  .sj-hero { padding-top: 120px; }
  .sj-crumb { font-size: 14px; gap: 10px; }
  .sj-hero__tag { font-size: 16px; }
  .sj-bento { gap: 8px; }
  .sj-tile { border-radius: 18px 18px 0 0; }
  .sj-stage { border-radius: 24px; padding-left: 14px; padding-right: 14px; }
  .sj-row { gap: 8px; }
  .sj-row .sj-device { --w: 24vw; }
  .sj-row .sj-device.sj-lead { --w: 30vw; }
  .sj-row .sj-device:first-child:nth-last-child(2),
  .sj-row .sj-device:first-child:nth-last-child(2) ~ .sj-device { --w: 36vw; }
  .sj-row .sj-device.sj-lead:nth-child(2):last-child { --w: 42vw; }
  .sj-split { grid-template-columns: 1fr; text-align: center; }
  .sj-split .sj-sub { margin: 0 auto; }
  .sj-scrolly { grid-template-columns: 1fr; }
  .sj-pin { display: none; }
  .sj-steps { padding: 0; }
  .sj-step { min-height: 0; opacity: 1; padding: 28px 0; }
  .sj-step__device { display: block; --w: 62vw; margin: 28px auto 0; }
}
@media (prefers-reduced-motion: reduce) {
  .sj-screen img, .sj-screen video, .sj-step, .sj-dots i, .sj-tilt .sj-device, .sj-reveal .w { transition: none; }
  .sj-reveal .w { opacity: 1; }
}
</style>'''

SHOWCASE_JS = '''<script>
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Screen recordings play only while on screen and, inside a stack, only
  // while they are the active layer. With reduced motion they stay on the poster.
  var seen = new WeakMap();
  function sync(v) {
    if (reduce) return;
    var stacked = v.parentNode.children.length > 1;
    if (seen.get(v) && (!stacked || v.classList.contains("is-active"))) {
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    } else { v.pause(); }
  }
  var vio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { seen.set(e.target, e.isIntersecting); sync(e.target); });
  }, { threshold: .25 });
  [].forEach.call(document.querySelectorAll(".sj-screen video"), function (v) { vio.observe(v); });
  // Chrome pauses muted video while the tab is hidden and does not resume
  // video that script started, so restart whatever should be playing.
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState !== "visible") return;
    [].forEach.call(document.querySelectorAll(".sj-screen video"), sync);
  });

  // Scroll story: whichever step crosses the middle of the viewport wins.
  [].forEach.call(document.querySelectorAll(".sj-scrolly"), function (s) {
    var steps = [].slice.call(s.querySelectorAll(".sj-step"));
    var shots = [].slice.call(s.querySelectorAll(".sj-pin .sj-screen > *"));
    var dots = [].slice.call(s.querySelectorAll(".sj-dots i"));
    function show(i) {
      [steps, shots, dots].forEach(function (list) {
        list.forEach(function (el, k) { el.classList.toggle("is-active", k === i); });
      });
      shots.forEach(function (el, k) {
        if (el.tagName === "VIDEO") { if (k === i) el.currentTime = 0; sync(el); }
      });
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) show(steps.indexOf(e.target)); });
    }, { rootMargin: "-45% 0px -45% 0px" });
    steps.forEach(function (el) { io.observe(el); });
  });

  // Tilted phones settle as they come into view.
  var tio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { e.target.classList.toggle("is-in", e.isIntersecting); });
  }, { threshold: .35 });
  [].forEach.call(document.querySelectorAll(".sj-tilt"), function (el) { tio.observe(el); });

  // Word-by-word headlines.
  var heads = [].slice.call(document.querySelectorAll(".sj-reveal"));
  heads.forEach(function (el) {
    el.innerHTML = el.textContent.trim().split(/\\s+/).map(function (w) {
      return '<span class="w">' + w + "</span>";
    }).join(" ");
  });
  if (reduce) { heads.forEach(function (el) { el.classList.add("is-done"); }); return; }
  var ticking = false;
  function paint() {
    ticking = false;
    var vh = window.innerHeight;
    heads.forEach(function (el) {
      var r = el.getBoundingClientRect();
      // 0 when the headline enters the lower fifth, 1 once it reaches 45% height.
      var p = Math.min(1, Math.max(0, (vh * .85 - r.top) / (vh * .4)));
      var words = el.querySelectorAll(".w"), lit = Math.round(p * words.length);
      [].forEach.call(words, function (w, k) { w.classList.toggle("on", k < lit); });
    });
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(paint); }
  }, { passive: true });
  window.addEventListener("resize", paint);
  paint();
})();
</script>'''


HEAD = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>
<title>Subjective</title>
<meta content="Subjective" property="og:title"/>
<meta content="Subjective" name="twitter:title"/>
<meta content="A habit tracker built to understand your habits, not to change them. Designed and built solo, from concept to SwiftUI." name="description"/>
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
''' + SHOWCASE_CSS + '''
<style id="screens-carousel">''' + sc.CSS + '''
.sj-screens .sc { --sc-bg: #161616; --sc-ink: #fff; --sc-mute: #B3BAC2; --sc-line: rgba(255, 255, 255, .2); margin-top: 8px; }
</style>
</head>'''

NAV = '''<div data-animation="default" data-collapse="tiny" data-duration="400" data-easing="ease" data-easing2="ease" role="banner" class="navbar w-nav"><div class="nav-wrapper"><a href="/" class="link-block w-inline-block"><img src="/assets/media/687d36ffaf47bc39dbb82896_bruno-logo.svg" loading="lazy" alt="Bruno Leite" class="image-2"/></a><nav role="navigation" class="nav-menu-wrapper w-nav-menu"><div class="div-block-10"><a href="/" class="nav-link">Work</a><a href="/sobre" class="nav-link">About</a></div></nav><div class="div-block-11"><a href="/" class="nav-link-2">Work</a><a href="/sobre" class="nav-link-2">About</a></div></div></div>'''

FOOTER = '''<section class="section-2"><div class="container"><div class="w-layout-grid lynx-grid-footer-dark"><div class="lynx-block-footer"><img src="/assets/media/687d36ffaf47bc39dbb82896_bruno-logo.svg" loading="lazy" alt="Bruno Leite" class="lynx-logo-footer"/></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Quick Links</div><a href="/" class="lynx-link-footer-large-white">Home</a><a href="/sobre" class="lynx-link-footer-large-white">About Me</a></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Work</div><a href="/work/sift" class="lynx-link-footer-large-white">Sift</a><a href="/work/loadsmart" class="lynx-link-footer-large-white">Loadsmart</a><a href="/work/cargosense" class="lynx-link-footer-large-white">CargoSense</a><a href="/work/terranode" class="lynx-link-footer-large-white">TerraNode</a><a href="/work/subjective" aria-current="page" class="lynx-link-footer-large-white w--current">Subjective</a></div><div class="lynx-block-footer"><div class="lynx-heading-footer-white">Follow</div><a href="https://www.linkedin.com/in/brunoleitelima/" class="lynx-link-footer-large-white">Linkedin</a><a href="https://www.behance.net/brunoleite" class="lynx-link-footer-large-white">behance</a></div></div></div></section>
<script src="/assets/js/jquery-3.5.1.min.js" type="text/javascript"></script>
<script src="/assets/js/webflow.schunk.36b8fb49256177c8.js" type="text/javascript"></script>
<script src="/assets/js/webflow.schunk.c42549641b7d4501.js" type="text/javascript"></script>
<script src="/assets/js/webflow.eb33c478.034d6ce532490e7b.js" type="text/javascript"></script>
''' + SHOWCASE_JS + '<script>' + sc.JS + '</script>'


def build():
    P = []
    a = P.append

    a(HEAD)
    a('<body class="body-3 subjective">')
    a(NAV)

    # ---------------- hero ----------------
    # Bento: the title on the left, the onboarding's own line on the right, then
    # three indigo tiles the phones rise out of. The left phone is the walk
    # cycle from onboarding step one, recorded as a seamless 4.8 s loop.
    a('<section class="section-hero sj-hero"><div class="container">'
      '<div class="sj-hero__head"><div class="sj-hero__title">'
      '<div class="sj-crumb"><span>Case Studies</span><span>/</span>'
      '<span>Subjective</span></div>'
      '<h1 class="heading-2"><strong>Subjective:</strong> Connect the Dots</h1></div>'
      '<p class="sj-hero__tag">Sleep quality, mood, exercise, what you eat — if you '
      'can track it, you can understand it.</p></div>'
      '<div class="sj-bento">'
      '<div class="sj-tile sj-tile--side">' + device("clip:onboarding") + '</div>'
      '<div class="sj-tile sj-tile--lead">' + device("journal") + '</div>'
      '<div class="sj-tile sj-tile--side">' + device("detail") + '</div>'
      '</div></div></section>')

    # ---------------- overview ----------------
    a('<section class="section-overview"><div class="container">'
      '<div class="div-block"><h2 class="heading-5">A Habit Tracker That Does Not Try '
      'to Change Your Habits</h2></div>'
      '<div class="grid-2-horizontal"><div>'
      '<h3 class="heading-3">Overview</h3>'
      '<div class="copy-regular-h">Subjective is an iOS app for understanding '
      'yourself. You choose what to track (sleep, coffee, mood, screen time, a '
      'workout) and check in on it in seconds. Over time the app shows how those '
      'things move together.<br/><br/>Most trackers exist to make you do more of the '
      'good thing. Subjective asks how, and why, one habit affects another, or '
      'affects you.<br/></div>'
      '<div class="insight-box border m-bottom"><div class="insight-header">PROBLEM TO '
      'SOLVE<br/></div><div class="smaller-copy">Personal data comes in every shape: '
      'numbers, yes-or-no, feelings on a scale. Make it fast enough to log every day, '
      'and structured enough to compare.</div></div>'
      '</div><div class="div-block-2">'
      '<div class="overview-row"><div class="overview-bio-header">Role</div>'
      '<div class="copy-regular-h">Designer and front-end developer. Solo.</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Responsibilities</div>'
      '<div class="copy-regular-h">Product design, illustration, motion, and the '
      'SwiftUI app itself.</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Workflow</div>'
      '<div class="copy-regular-h">AI-assisted from end to end. The illustrations '
      'are the exception: drawn and animated by hand.</div></div>'
      '<div class="overview-row"><div class="overview-bio-header">Timeline</div>'
      '<div class="copy-regular-h">An old client concept, revived and built in '
      'November 2025. Unreleased.</div></div>'
      '</div></div></div></section>')

    # ---------------- the problem ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE PROBLEM", "IDEATION") +
      '<h4 class="heading-5">Streaks Answer the Wrong Question<br/></h4>'
      '<div class="copy-regular-h">The questions people actually ask about themselves '
      'are about relationships. Why do I sleep badly some nights and not others? Does '
      'the second coffee change my mood? Am I stressed because I skipped the gym, or '
      'did I skip it because I was stressed?<br/><br/>A streak counter cannot answer '
      'any of them. It records whether you did a thing and has no idea what the '
      'thing did to you.<br/></div>'
      '</div></div></div></section>')

    a(statement("THE REFRAME",
                "The goal changed from building a better habit to understanding the "
                "ones you already have."))

    # ---------------- why now ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("WHY NOW", "RESEARCH") +
      '<h4 class="heading-5">An Idea That Waited for the Analysis<br/></h4>'
      '<div class="copy-regular-h">Subjective started as a client idea years ago and '
      'stalled on the analysis. Finding out how one habit affects another means '
      'correlating personal data that nobody logs consistently, then explaining the '
      'result in plain language. A small team could not build that then.<br/><br/>AI '
      'changed two things. It put the analysis within reach, and it let a designer '
      'build the whole front end without waiting on engineers. So I brought the '
      'project back and organised it around the three promises the onboarding '
      'makes:<br/></div></div>'
      '<div class="grid-4 horizontal sj-three">'
      + box("1 TRACK YOUR HABITS",
            "Anything you can name, you can track, as a variable you define "
            "yourself.")
      + box("2 CHECK-IN REGULARLY",
            "Logging takes seconds. The more consistent the data, the clearer the "
            "pattern.")
      + box("3 CONNECT THE DOTS",
            "See how your variables move together, and what drives how you feel.")
      + '</div>'
      '</div></div></section>')

    # ---------------- the model ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE MODEL", "USER JOURNEY") +
      '<h4 class="heading-5">Five Ways to Measure a Day<br/></h4>'
      '<div class="copy-regular-h">The first problem was the data model. Hours of '
      'sleep is a number. A workout is yes or no. Energy is a feeling on a scale. Mood '
      'is a label. Coffees are a count. Forcing all of them into one input would make '
      'the tracking dishonest and the comparisons meaningless.<br/><br/>So the core '
      'object became the variable, and every variable has a type: numeric, boolean, '
      'ordinal, categorical or count.<br/></div></div>'
      + stage("plum",
              '<div class="sj-split"><div>'
              '<p class="sj-stage__title sj-reveal">More is not always better.</p>'
              '<p class="sj-sub">Ten glasses of water is good. Ten drinks is not. One '
              'toggle, Is more better, tells the app which way is up.</p></div>'
              '<div class="sj-tilt">' + device("new-variable") + '</div></div>')
      + caption("Creating a variable: a name, one of five types, a unit, and which "
                "direction counts as better.")
      + '<div class="grid-4 horizontal sj-three">'
      + box("1 MORE IS NOT ALWAYS BETTER",
            "Each variable carries a direction, so a rise can be read as progress or "
            "as a warning.")
      + box("2 THE PREVIEW EXPLAINS THE CHOICE",
            "Type and unit mean little until you see them, so a live preview shows "
            "the journal row you will get before you save.")
      + box("3 YOU DECIDE WHAT COUNTS",
            "Sopranos episodes is as valid a variable as sleep. The app never "
            "decides what matters to you.")
      + '</div>'
      '</div></div></section>')

    # ---------------- the check-in ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE CHECK-IN", "FINAL DESIGN") +
      '<h4 class="heading-5">Logging Has to Take Seconds<br/></h4>'
      '<div class="copy-regular-h">If a check-in feels like a chore, the data dries up '
      'and the insights go with it. So you check in from the list itself, one swipe '
      'away, with controls that change with the type of the variable.<br/></div></div>'
      + scrolly([
          ("clip:swipe", "Swipe to answer",
           "Swipe a row left and its answers appear in place: a check or a cross for "
           "yes-or-no, plus and minus for counts, 1, 3 and 5 for scales. The first "
           "time the list appears, an animated hand shows the swipe once."),
          ("clip:dial", "Numbers get a dial",
           "You scrub a ruler, with a haptic tick on every value and a number that "
           "rolls as you go. No keyboard comes up."),
          ("variables", "The row answers back",
           "Each type summarises itself. Numbers show the change since last time, "
           "counts a running total, booleans a check, scales a coloured dot, so you "
           "can read the whole list without opening a variable."),
      ])
      + '</div></div></section>')

    a(statement("THE PRINCIPLE",
                "Insights are built from check-ins. If checking in is slow, there is "
                "nothing to analyse."))

    # ---------------- the payoff ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE PAYOFF", "IMPACT") +
      '<h4 class="heading-5">From Logging to Understanding<br/></h4></div>'
      '<div class="grid-2-horizontal _50-50"><div>'
      '<h3 class="heading-3">Outside your norm<br/></h3>'
      '<div class="copy-regular-h">The Insights tab opens with what is unusual right '
      'now, each variable with its own sparkline. It answers "is today different?" '
      'before it tries to answer "why?".<br/><br/>Each variable also has a detail view: '
      'an average for the day, week, month, six months or year, the all-time peak, '
      'total check-ins and the longest streak.<br/></div>'
      '</div><div>'
      '<h3 class="heading-3">Then the connections<br/></h3>'
      '<div class="copy-regular-h">Below the numbers, AI insights say in plain words '
      'how one variable moves with another, and when in the week it tends to peak. '
      'This is what the original client project could not build.<br/><br/>It is not '
      'finished either. The screens are built, but the analysis behind them runs on '
      'the app&#x27;s sample data for now.<br/></div>'
      '</div></div>'
      + stage("sand", row(device("insights"), device("detail", lead=True)),
              title="Is today different? Then: why?")
      + caption("The Insights tab and a variable&#x27;s detail view, shown on sample "
                "data.")
      + '</div></div></section>')

    # ---------------- the craft ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE CRAFT", "USER TESTING") +
      '<h4 class="heading-5">Built With AI, Drawn by Hand<br/></h4>'
      '<div class="copy-regular-h">Everything in Subjective went through an AI-assisted '
      'workflow, from the SwiftData model to the SwiftUI screens. The illustrations '
      'did not. The walking figure in the onboarding and the face in the empty state '
      'are drawn and animated by hand.<br/><br/>I kept them manual on purpose. The '
      'app asks about your own patterns, so it should feel made by a person from the '
      'first screen, and the copy is written in the same voice as the drawings.'
      '<br/></div></div>'
      + stage("coral", row(device("sign-in"), device("clip:empty-state", lead=True)),
              title="&ldquo;Wow, it&#x27;s quiet in here.&rdquo;")
      + caption("First contact: the sign-in, and the journal before anything is "
                "tracked.")
      + '<div class="grid-4 horizontal sj-three">'
      + box("1 REAL MATERIAL",
            "Building it myself meant tuning haptics, springs and scroll physics "
            "directly in the app instead of describing them in a handoff.")
      + box("2 NATIVE FIRST",
            "SwiftUI, SwiftData and Swift Charts, with Liquid Glass on iOS 26 and a "
            "fallback for earlier versions.")
      + box("3 MOTION WITH A JOB",
            "Animations teach the swipe, carry you between onboarding steps, and roll "
            "numbers as they change.")
      + '</div>'
      '</div></div></section>')

    a(statement("THE LESSON",
                "AI took the handoff out of the process: the person who designed it "
                "also built it."))

    # ---------------- every screen ----------------
    a('<section class="section sj-screens"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("THE SCREENS", "FINAL DESIGN") +
      '<h4 class="heading-5">Every Screen, in the Order You Meet Them<br/></h4>'
      '<div class="copy-regular-h">' + sc.INTRO + '<br/></div></div>'
      '</div></div>' + sc.carousel(ALT, CLIP_ALT) + '</section>')

    # ---------------- outcome ----------------
    a('<section class="section"><div class="container"><div class="research-wrapper">'
      '<div class="statement-wrapper">' + pill("OUTCOME", "IMPACT") +
      '<h4 class="heading-5">What Exists, and What Does Not Yet<br/></h4>'
      '<div class="copy-regular-h">Subjective runs. Sign-in, onboarding, the journal, '
      'all five variable types, swipe check-ins, the dial, the detail views and the '
      'Insights tab are built, and every screen on this page is a capture of the '
      'running app.<br/><br/>It is not released, so there is no usage data, and the '
      'correlation layer still runs on sample data. What I would measure first, in '
      'order:<br/></div></div>'
      '<div class="grid-4 tight _4">'
      + takeaway("DO PEOPLE KEEP CHECKING IN",
                 "Check-ins per day after the first two weeks. Every insight depends "
                 "on this number, so it comes first.")
      + takeaway("HOW LONG A CHECK-IN TAKES",
                 "The onboarding promises seconds. Swipe-to-answer is the bet; the "
                 "timing would say whether it pays.")
      + takeaway("WHICH TYPES PEOPLE CREATE",
                 "If nearly everything ends up numeric, five types is too many. If "
                 "people stretch them, it is too few.")
      + takeaway("WHETHER AN INSIGHT CHANGES ANYTHING",
                 "Whether people say an insight helped them understand a habit. "
                 "Understanding is what the app is for, so this is the real test.")
      + '</div>'
      '</div></div></section>')

    a(FOOTER)
    a("</body></html>")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write("".join(P))
    print("wrote %s (%d KB)" % (os.path.relpath(OUT, ROOT), len(open(OUT).read()) // 1024))


if __name__ == "__main__":
    build()

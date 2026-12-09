#!/usr/bin/env python3
"""Build the Subjective case study in the styles of two alternative homepages.

    python3 tools/build_subjective_alts.py

Writes _alt/editorial/subjective/index.html, in the style of
_alt/editorial/ (after mannadesign.net), and _alt/line/subjective/index.html,
in the style of _alt/line/ (after specia1ne.com). Each page starts from its
homepage's stylesheet and adds only what a case study needs: the iPhone frame,
colour stages and long-form sections.

The copy is the same as /work/subjective, built by tools/build_subjective.py,
and the screen alt text is imported from there, so the three versions say the
same thing in different layouts.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home_alts import (  # noqa: E402
    ROOT, IMG, EMAIL, LINKEDIN, BEHANCE, ARROW, NE, head, CSS_A, JS_A, CSS_C, JS_C)
from build_subjective import ALT, CLIP_ALT  # noqa: E402
import screens_carousel as sc  # noqa: E402

SCREEN = "/assets/media/subjective-screen-%s.jpg"
CLIP = "/assets/media/subjective-clip-%s.mp4"
DESC = ("Subjective, an iOS app for understanding how your habits affect each other. "
        "Designed and built solo by Bruno Leite.")


def dev(name, w=None, managed=False, cls=""):
    """An iPhone frame around a screen, or a looping clip over its still."""
    style = ' style="--w:%s"' % w if w else ""
    if name.startswith("clip:"):
        n = name[5:]
        scr = ('<video muted loop playsinline preload="metadata"%s poster="%s" aria-label="%s">'
               '<source src="%s" type="video/mp4"/></video>'
               % (" data-managed" if managed else "", SCREEN % n, CLIP_ALT[n], CLIP % n))
    else:
        scr = '<img src="%s" alt="%s" loading="lazy"/>' % (SCREEN % name, ALT[name])
    return '<div class="dev%s"%s><div class="scr">%s</div></div>' % (
        (" " + cls) if cls else "", style, scr)


def dev_stack(names):
    """One phone whose screens are stacked layers; the scroll story shows one at a time."""
    out = []
    for k, n in enumerate(names):
        on = " is-on" if k == 0 else ""
        hid = "" if k == 0 else ' aria-hidden="true"'
        if n.startswith("clip:"):
            c = n[5:]
            out.append('<video class="layer%s"%s muted loop playsinline preload="metadata" data-managed '
                       'poster="%s" aria-label="%s"><source src="%s" type="video/mp4"/></video>'
                       % (on, hid, SCREEN % c, CLIP_ALT[c], CLIP % c))
        else:
            out.append('<img class="layer%s"%s src="%s" alt="%s" loading="lazy"/>'
                       % (on, hid, SCREEN % n, ALT[n]))
    return '<div class="dev"><div class="scr">' + "".join(out) + '</div></div>'


DEV_CSS = """
.dev { --w: 240px; flex: none; position: relative; width: var(--w); padding: calc(var(--w) * .034);
  border-radius: calc(var(--w) * .158); background: #0d0d10;
  box-shadow: inset 0 0 0 1.5px #2c2c31, inset 0 0 0 3px #0d0d10, 0 40px 80px -30px rgba(18, 8, 60, .55), 0 14px 30px -14px rgba(0, 0, 0, .45); }
.dev .scr { position: relative; aspect-ratio: 660 / 1433; overflow: hidden; border-radius: calc(var(--w) * .125); background: #fff; }
.dev img, .dev video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.t-indigo { background: radial-gradient(120% 90% at 50% 0%, #8379FF 0%, #6155F5 38%, #2A1F8F 100%); color: #fff; }
.t-plum { background: radial-gradient(90% 120% at 85% 20%, #5B1A6B 0%, #33093D 60%); color: #fff; }
.t-sand { background: #E8E2D6; }
.t-coral { background: radial-gradient(110% 90% at 50% 0%, #FFA49C 0%, #F2807B 55%, #D95F66 100%); color: #2a0b1f; }
.t-lilac { background: #E2DEFF; }
"""

STEPS = [
    ("clip:swipe", "Swipe to answer",
     "Swipe a row left and its answers appear in place: a check or a cross for yes-or-no, "
     "plus and minus for counts, 1, 3 and 5 for scales. The first time the list appears, "
     "an animated hand shows the swipe once."),
    ("clip:dial", "Numbers get a dial",
     "You scrub a ruler, with a haptic tick on every value and a number that rolls as you "
     "go. No keyboard comes up."),
    ("variables", "The row answers back",
     "Each type summarizes itself. Numbers show the change since last time, counts a "
     "running total, booleans a check, scales a colored dot, so you can read the whole "
     "list without opening a variable."),
]
PROMISES = [
    ("Track your habits", "Anything you can name, you can track, as a variable you define yourself."),
    ("Check in regularly", "Logging takes seconds. The more consistent the data, the clearer the pattern."),
    ("Connect the dots", "See how your variables move together, and what drives how you feel."),
]
TYPES = [
    ("Numeric", "Hours of sleep"), ("Boolean", "A workout, yes or no"),
    ("Ordinal", "Energy, on a scale"), ("Categorical", "Mood, as a label"), ("Count", "Coffees"),
]
MODEL_POINTS = [
    ("More is not always better", "Each variable carries a direction, so a rise can be read as "
     "progress or as a warning. Ten glasses of water is good. Ten drinks is not."),
    ("The preview explains the choice", "Type and unit mean little until you see them, so a "
     "live preview shows the journal row you will get before you save."),
    ("You decide what counts", "Sopranos episodes is as valid a variable as sleep. The app "
     "never decides what matters to you."),
]
CRAFT = [
    ("Real material", "Building it myself meant tuning haptics, springs and scroll physics "
     "directly in the app instead of describing them in a handoff."),
    ("Native first", "SwiftUI, SwiftData and Swift Charts, with Liquid Glass on iOS 26 and a "
     "fallback for earlier versions."),
    ("Motion with a job", "Animations teach the swipe, carry you between onboarding steps, and "
     "roll numbers as they change."),
]
MEASURE = [
    ("Do people keep checking in", "Check-ins per day after the first two weeks. Every insight "
     "depends on this number, so it comes first."),
    ("How long a check-in takes", "The onboarding promises seconds. Swipe-to-answer is the bet; "
     "the timing would say whether it pays."),
    ("Which types people create", "If nearly everything ends up numeric, five types is too many. "
     "If people stretch them, it is too few."),
    ("Whether an insight changes anything", "Whether people say an insight helped them understand a habit. Understanding is what "
                                            "the app is for, so this one matters most."),
]
META = [
    ("Role", "Designer and front-end developer. Solo."),
    ("Responsibilities", "Product design, illustration, motion, and the SwiftUI app itself."),
    ("Workflow", "AI-assisted from end to end. The illustrations are the exception: drawn and "
     "animated by hand."),
    ("Timeline", "An old client concept, revived and built in November 2025. Unreleased."),
]
OVERVIEW = ("Subjective is an iOS app for understanding yourself. You choose what to track "
            "(sleep, coffee, mood, screen time, a workout) and check in on it in seconds. Over "
            "time the app shows how those things move together.")
OVERVIEW_2 = ("Most trackers exist to make you do more of the good thing. Subjective asks how, "
              "and why, one habit affects another, or affects you.")
PROBLEM_TO_SOLVE = ("Personal data comes in every shape: numbers, yes-or-no, feelings on a "
                    "scale. Make it fast enough to log every day, and structured enough to "
                    "compare.")
WHY_NOW = ("Subjective started as a client idea years ago and stalled on the analysis. Finding "
           "out how one habit affects another means correlating personal data that nobody logs "
           "consistently, then explaining the result in plain language. A small team could not "
           "build that then.")
WHY_NOW_2 = ("AI changed two things. It put the analysis within reach, and it let a designer "
             "build the whole front end without waiting on engineers. So I brought the project "
             "back and organized it around the three promises the onboarding makes.")
MODEL = ("The first problem was the data model. Hours of sleep is a number. A workout is yes or "
         "no. Energy is a feeling on a scale. Mood is a label. Coffees are a count. Forcing all "
         "of them into one input would make the tracking dishonest and the comparisons "
         "meaningless. So the core object became the variable, and every variable has a type.")
CHECKIN = ("If a check-in feels like a chore, the data dries up and the insights go with it. So "
           "you check in from the list itself, one swipe away, with controls that change with "
           "the type of the variable.")
NORM = ("The Insights tab opens with what is unusual right now, each variable with its own "
        "sparkline. It answers “is today different?” before it tries to answer "
        "“why?”. Each variable also has a detail view: an average for the day, week, "
        "month, six months or year, the all-time peak, total check-ins and the longest streak.")
CONNECT = ("Below the numbers, AI insights say in plain words how one variable moves with "
           "another, and when in the week it tends to peak. This is what the original client "
           "project could not build. It is not finished either. The screens are built, but the "
           "analysis behind them runs on the app’s sample data for now.")
CRAFT_TXT = ("Everything in Subjective went through an AI-assisted workflow, from the SwiftData "
             "model to the SwiftUI screens. The illustrations did not. The walking figure in the "
             "onboarding and the face in the empty state are drawn and animated by hand. I kept "
             "them manual on purpose. The app asks about your own patterns, so it should feel "
             "made by a person from the first screen, and the copy is written in the same voice "
             "as the drawings.")
OUTCOME = ("Subjective runs. Sign-in, onboarding, the journal, all five variable types, swipe "
           "check-ins, the dial, the detail views and the Insights tab are built, and every "
           "screen on this page is a capture of the running app. It is not released, so there "
           "is no usage data, and the correlation layer still runs on sample data. What I would "
           "measure first, in order:")
REFRAME = "The goal changed from building a better habit to understanding the ones you already have."
PRINCIPLE = "Insights are built from check-ins. If checking in is slow, there is nothing to analyze."
LESSON = "AI took the handoff out of the process: the person who designed it also built it."


# ---------------------------------------------------------------------------
# Editorial
# ---------------------------------------------------------------------------

CSS_E = CSS_A + DEV_CSS + sc.CSS + """
/* Check-in scroll story, after the original case study: the steps scroll on the
   left, a sticky stage on the right swaps the phone screen to the step in the
   middle of the viewport. Below 992px every step carries its own phone. */
.story { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.2fr); gap: clamp(32px, 5vw, 88px); margin-top: 8px; }
.story__steps { padding: 18vh 0; }
.story__step { min-height: 72vh; display: flex; flex-direction: column; justify-content: center;
  opacity: .28; transition: opacity .45s ease; }
.story__step.is-on { opacity: 1; }
.story__step h3 { margin: 18px 0 12px; font-weight: 500; font-size: clamp(28px, 2.6vw, 38px); letter-spacing: -.02em; line-height: 1.08; }
.story__step p { margin: 0; max-width: 30em; font-size: 18px; line-height: 1.5; color: var(--ink-2); text-wrap: pretty; }
.story__dev { display: none; }
.story__pin { position: sticky; top: 10vh; height: 80vh; margin: 10vh 0; display: flex; align-items: center; justify-content: center; overflow: hidden; }
.story__pin .dev { --w: min(300px, calc((80vh - 96px) / 2.09)); }
.story__pin .scr > .layer { opacity: 0; transition: opacity .45s ease; }
.story__pin .scr > .layer.is-on { opacity: 1; }
.story__dots { position: absolute; right: 22px; top: 50%; transform: translateY(-50%); display: grid; gap: 10px; }
.story__dots i { display: block; width: 6px; height: 6px; border-radius: 6px; background: rgba(42, 31, 143, .25); transition: height .3s ease, background .3s ease; }
.story__dots i.is-on { height: 22px; background: var(--indigo); }
@media (max-width: 991px) {
  .story { grid-template-columns: 1fr; }
  .story__pin { display: none; }
  .story__steps { padding: 0; }
  .story__step { min-height: 0; opacity: 1; padding: 32px 0; border-top: 1px solid var(--line); }
  .story__dev { display: flex; justify-content: center; margin-top: 28px; padding: 40px 0; }
  .story__dev .dev { --w: min(260px, 58vw); }
}
@media (prefers-reduced-motion: reduce) { .story__step, .story__pin .scr > .layer, .story__dots i { transition: none; } }
.screens .sc { --sc-bg: #E7E7DB; --sc-ink: #161815; --sc-mute: #74776F; --sc-line: rgba(22, 24, 21, .2); margin-top: 8px; }
.crumb { display: flex; gap: 10px; align-items: center; margin-bottom: 28px; font: 500 12px/1 var(--mono); letter-spacing: .14em; text-transform: uppercase; color: var(--mute); }
.crumb a { text-decoration: none; }
.crumb a:hover { color: var(--ink); }
.crumb::before { content: ''; width: 7px; height: 7px; border-radius: 50%; background: #6155F5; }
.hero h1 { font-size: clamp(44px, 6.4vw, 96px); }
.hero .meta { flex-wrap: wrap; }

.stagebar { position: relative; overflow: hidden; display: flex; justify-content: center; align-items: flex-start; gap: clamp(14px, 4vw, 64px); padding: clamp(48px, 6vw, 96px) var(--pad) 0; height: clamp(380px, 50vw, 700px); }
.stagebar .dev { --w: clamp(130px, 19vw, 290px); }
.stagebar .dev.lead { --w: clamp(150px, 22vw, 330px); margin-top: calc(-1 * clamp(16px, 2vw, 32px)); }
.stagebar .dev:not(.lead) { margin-top: clamp(30px, 5vw, 80px); }
.stagebar .ttl { position: absolute; left: var(--pad); top: clamp(24px, 3vw, 40px); margin: 0; font: 500 12px/1 var(--mono); letter-spacing: .14em; text-transform: uppercase; opacity: .7; }
.cap { margin: 14px 0 0; font: 500 11px/1.5 var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--mute); }

.ov { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: clamp(40px, 7vw, 120px); padding-top: clamp(72px, 9vw, 130px); }
.ov .lead { margin: 0 0 1em; font-weight: 500; font-size: clamp(22px, 2.2vw, 32px); line-height: 1.25; letter-spacing: -.02em; text-wrap: pretty; }
.ov .lead + .lead { color: var(--ink-2); }
.box { margin-top: 36px; padding: 24px; background: var(--paper-2); }
.box .label { margin-bottom: 14px; }
.box p { margin: 0; font-size: 17px; line-height: 1.5; }
.tbl > div { display: grid; grid-template-columns: 150px 1fr; gap: 20px; padding: 18px 0; border-top: 1px solid var(--line); }
.tbl > div:last-child { border-bottom: 1px solid var(--line); }
.tbl small { font: 500 11px/1.6 var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--mute); }
.tbl span { font-size: 16px; color: var(--ink-2); }

.dark .stmt { padding-top: clamp(72px, 9vw, 130px); padding-bottom: clamp(72px, 9vw, 130px); }
.stmt .label { color: var(--on-dark-mute); margin-bottom: 32px; }
.stmt p { margin: 0; max-width: 20em; font-weight: 600; font-size: clamp(34px, 4.6vw, 68px); line-height: 1.02; letter-spacing: -.035em; text-wrap: balance; }
.stmt p em { font-style: normal; color: var(--on-dark-mute); }
.intro .reveal { font-size: clamp(24px, 2.4vw, 36px); }
.intro .side .big { font-size: clamp(32px, 3.2vw, 46px); line-height: 1.05; letter-spacing: -.03em; }

.types { margin: 0; padding: 0; list-style: none; }
.types li { display: grid; grid-template-columns: 40px 1fr auto; align-items: baseline; gap: 12px; padding: 14px 0; border-top: 1px solid var(--line); }
.types li:last-child { border-bottom: 1px solid var(--line); }
.types b { font-weight: 500; font-size: 22px; letter-spacing: -.02em; }
.types small { font: 500 11px/1 var(--mono); letter-spacing: .1em; color: var(--mute); }
.types span { color: var(--ink-2); font-size: 14px; }

/* Taller than the homepage's 16:10 so the whole phone shows: the swipe row and
   the dial sheet sit at the bottom of the screen, which a crop would hide. */
.case__media.stg { display: flex; justify-content: center; align-items: center; container-type: inline-size; aspect-ratio: 5 / 4; padding: 0; }
.case__media.stg .dev { --w: 30cqw; }
.case__media.stg .dev + .dev { margin-left: 4cqw; margin-top: 6cqw; }

.quote { background: var(--paper-2); }
.quote > div { padding-top: clamp(72px, 9vw, 130px); padding-bottom: clamp(72px, 9vw, 130px); display: grid; justify-items: center; text-align: center; }
.quote p { margin: 0 0 28px; max-width: 22em; font-weight: 500; font-size: clamp(28px, 3.4vw, 50px); line-height: 1.12; letter-spacing: -.025em; text-wrap: balance; }
.quote .label { color: var(--mute); }

.two { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(32px, 5vw, 80px); margin-top: clamp(40px, 5vw, 64px); }
.two h3 { margin: 0 0 14px; font-size: 24px; font-weight: 500; letter-spacing: -.02em; }
.two p:not(.cap) { margin: 0; color: var(--ink-2); font-size: 16px; text-wrap: pretty; }
.full { margin-left: calc(-1 * var(--pad)); margin-right: calc(-1 * var(--pad)); }

.measures { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 32px; }
.measures div { border-top: 1px solid var(--ink); padding-top: 22px; }
.measures b { display: block; font: 500 12px/1 var(--mono); letter-spacing: .12em; color: var(--mute); }
.measures h3 { margin: 22px 0 10px; font-size: 20px; font-weight: 500; letter-spacing: -.01em; line-height: 1.2; }
.measures p { margin: 0; color: var(--ink-2); font-size: 15px; }

.roles.compact summary { grid-template-columns: 1fr 40px 24px; }
.roles.compact summary b { font-size: clamp(24px, 2.2vw, 32px); }
.next { display: grid; grid-template-columns: 1fr auto; align-items: end; gap: 24px; padding-top: clamp(64px, 8vw, 110px); text-decoration: none; }
.next small { display: block; margin-bottom: 16px; }
.next b { font-weight: 600; font-size: clamp(44px, 7vw, 104px); line-height: .92; letter-spacing: -.04em; transition: color .2s; }
.next:hover b { color: var(--ink-2); }
.next .btn { margin-bottom: 8px; }

@media (max-width: 991px) {
  .roles.compact summary { grid-template-columns: minmax(0, 1fr) 40px; }
  .ov, .two { grid-template-columns: 1fr; }
  .measures { grid-template-columns: 1fr 1fr; }
}
@media (max-width: 767px) {
  .tbl > div { grid-template-columns: 1fr; gap: 6px; }
  .measures { grid-template-columns: 1fr; }
  .stagebar { height: 360px; }
  /* One column stacks the button under the title; without this the grid
     stretches it edge to edge and it reads as a bar, not a button. */
  .next { grid-template-columns: 1fr; }
  .next .btn { justify-self: start; }
}
"""


STORY_JS = r"""
(function () {
  [].forEach.call(document.querySelectorAll(".story"), function (s) {
    var steps = [].slice.call(s.querySelectorAll(".story__step"));
    var pin = s.querySelector(".story__pin");
    var layers = [].slice.call(pin.querySelectorAll(".scr > .layer"));
    var dots = [].slice.call(pin.querySelectorAll(".story__dots i"));
    var still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    var cur = 0, inView = false;
    function sync() {
      layers.forEach(function (el, k) {
        if (el.tagName !== "VIDEO") return;
        if (k === cur && inView && !still && document.visibilityState === "visible" && pin.offsetParent) {
          var p = el.play(); if (p && p.catch) p.catch(function () {});
        } else { el.pause(); }
      });
    }
    function show(i) {
      if (i < 0 || i === cur) return;
      cur = i;
      [steps, layers, dots].forEach(function (list) {
        list.forEach(function (el, k) { el.classList.toggle("is-on", k === i); });
      });
      layers.forEach(function (el, k) {
        if (k === i) { el.removeAttribute("aria-hidden"); if (el.tagName === "VIDEO") el.currentTime = 0; }
        else el.setAttribute("aria-hidden", "true");
      });
      sync();
    }
    // The step whose middle is closest to the middle of the viewport wins. Checked
    // on every scroll frame, so a fast scroll or a jump never skips a step.
    var ticking = false;
    function pick() {
      ticking = false;
      if (!pin.offsetParent) return;
      var sr = s.getBoundingClientRect();
      if (sr.bottom < 0 || sr.top > innerHeight) return;
      var mid = innerHeight / 2, best = -1, bd = Infinity;
      steps.forEach(function (el, k) {
        var r = el.getBoundingClientRect(), d = Math.abs(r.top + r.height / 2 - mid);
        if (d < bd) { bd = d; best = k; }
      });
      show(best);
    }
    addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(pick); }
    }, { passive: true });
    addEventListener("resize", pick);
    pick();
    new IntersectionObserver(function (es) { inView = es[0].isIntersecting; sync(); }, { threshold: .2 }).observe(pin);
    document.addEventListener("visibilitychange", sync);
  });
})();
"""


def build_e():
    o = []
    a = o.append
    a(head("Subjective – Bruno Leite (alt: editorial)", DESC, CSS_E, "#E7E7DB"))
    a('<body>')
    a('<header class="wrap hd"><a class="brand" href="/_alt/editorial/"><i></i>Bruno Leite</a>'
      '<nav class="nav"><a href="/_alt/editorial/#work">Work</a>'
      '<a href="/sobre">About</a>'
      '<a class="btn" href="' + EMAIL + '">Email me<span>' + ARROW + '</span></a></nav></header>')

    a('<section class="wrap hero"><div><div class="crumb"><a href="/_alt/editorial/#work">Selected work</a>'
      '<span>/</span><span>Case 05/05</span></div>'
      '<h1>A habit tracker that doesn’t try to <em>change your habits.</em></h1></div>'
      '<div><p>Sleep quality, mood, exercise, what you eat. If you can track it, you can '
      'understand it. Subjective is an iOS app I designed and built alone.</p>'
      '<a class="btn" href="#overview">Read the case<span>' + ARROW + '</span></a>'
      '<div class="meta"><span>iOS · SwiftUI</span><span>November 2025</span><span>Unreleased</span></div>'
      '</div></section>')

    a('<div class="stagebar t-indigo">' + dev("clip:onboarding") +
      dev("journal", cls="lead") + dev("detail") + '</div>')

    a('<section class="wrap ov" id="overview"><div>'
      '<div class="label label--green" style="margin-bottom:32px">Overview</div>'
      '<p class="lead">' + OVERVIEW + '</p><p class="lead">' + OVERVIEW_2 + '</p>'
      '<div class="box"><div class="label">Problem to solve</div><p>' + PROBLEM_TO_SOLVE + '</p></div></div>'
      '<div><div class="label" style="margin-bottom:32px">Project</div><div class="tbl">' +
      ''.join('<div><small>' + k + '</small><span>' + v + '</span></div>' for k, v in META) +
      '</div></div></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap intro"><div>'
      '<div class="label label--green">The problem</div>'
      '<p class="reveal">The questions people actually ask about themselves are about '
      'relationships. Why do I sleep badly some nights and not others? Does the second coffee '
      'change my mood? Am I stressed because I skipped the gym, or did I skip it because I was '
      'stressed?</p>'
      '<p class="reveal">A streak counter cannot answer any of them. It records whether you did '
      'a thing and has no idea what the thing did to you.</p></div>'
      '<div class="side"><div class="label">The reframe</div>'
      '<div class="big">' + REFRAME + '</div></div></div></section>')

    a('<section class="wrap sec" id="why"><div class="label label--green">Why now</div>'
      '<div class="sec-head"><h2>An idea that waited <em>for the analysis.</em></h2>'
      '<p>' + WHY_NOW + '</p></div>'
      '<p style="margin:0 0 56px;max-width:40em;font-size:18px;color:var(--ink-2)">' + WHY_NOW_2 + '</p>'
      '<div class="steps">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(PROMISES)) + '</div></section>')

    a('<section class="wrap sec" id="model"><div class="label label--green">The model</div>'
      '<div class="sec-head"><h2>Five ways <em>to measure a day.</em></h2><p>' + MODEL + '</p></div>'
      '<article class="case"><div><div class="case__media stg t-plum">' + dev("new-variable") + '</div>'
      '<p class="cap">Creating a variable: a name, one of five types, a unit, and which direction counts as better.</p></div>'
      '<div class="case__meta"><span class="tag">Five types</span><h3>Every variable has a type</h3>'
      '<ul class="types">' + ''.join(
          '<li><small>%02d</small><b>%s</b><span>%s</span></li>' % (i + 1, t, e)
          for i, (t, e) in enumerate(TYPES)) + '</ul></div></article>'
      '<div class="steps" style="margin-top:24px">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(MODEL_POINTS)) + '</div></section>')

    a('<section class="wrap sec" id="checkin"><div class="label label--green">The check-in</div>'
      '<div class="sec-head"><h2>Logging has to <em>take seconds.</em></h2><p>' + CHECKIN + '</p></div>'
      '<div class="story"><div class="story__steps">')
    for i, (s, t, d) in enumerate(STEPS):
        a('<div class="story__step' + (' is-on' if i == 0 else '') + '">'
          '<span class="tag">Step %02d/%02d</span>' % (i + 1, len(STEPS)) +
          '<h3>' + t + '</h3><p>' + d + '</p>'
          '<div class="story__dev t-lilac">' + dev(s) + '</div></div>')
    a('</div><div class="story__pin t-lilac"><div class="story__dots" aria-hidden="true">' +
      ''.join('<i%s></i>' % (' class="is-on"' if i == 0 else '') for i in range(len(STEPS))) +
      '</div>' + dev_stack([s for s, _, _ in STEPS]) + '</div></div></section>')

    a('<section class="quote" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap">'
      '<p>“' + PRINCIPLE + '”</p><div class="label">The principle</div></div></section>')

    a('<section class="wrap sec" id="payoff"><div class="label label--green">The payoff</div>'
      '<div class="sec-head"><h2>From logging <em>to understanding.</em></h2>'
      '<p>Is today different? Then: why?</p></div>'
      '<div class="full"><div class="stagebar t-sand" style="color:var(--ink)">' + dev("insights") +
      dev("detail", cls="lead") + '</div></div>'
      '<p class="cap">The Insights tab and a variable’s detail view, shown on sample data.</p>'
      '<div class="two"><div><h3>Outside your norm</h3><p>' + NORM + '</p></div>'
      '<div><h3>Then the connections</h3><p>' + CONNECT + '</p></div></div></section>')

    a('<section class="wrap sec" id="craft"><div class="label label--green">The craft</div>'
      '<div class="sec-head"><h2>Built with AI, <em>drawn by hand.</em></h2>'
      '<p>The walking figure and the empty-state face are the two things in the app no tool touched.</p></div>'
      '<div class="full"><div class="stagebar t-coral"><p class="ttl">“Wow, it’s quiet in here.”</p>' +
      dev("sign-in") + dev("clip:empty-state", cls="lead") + '</div></div>'
      '<p class="cap">First contact: the sign-in, and the journal before anything is tracked.</p>'
      '<div class="two"><div><p style="font-size:18px">' + CRAFT_TXT + '</p></div><div class="roles compact">')
    for i, (t, d) in enumerate(CRAFT):
        a('<details' + (' open' if i == 0 else '') + '><summary><b>' + t + '</b>'
          '<small>%02d</small><i></i></summary><p style="margin-left:0">' % (i + 1) + d + '</p></details>')
    a('</div></div></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap stmt">'
      '<div class="label label--green">The lesson</div>'
      '<p>AI took the handoff out of the process: <em>the person who designed it also built it.</em></p>'
      '</div></section>')

    a('<section class="screens" id="screens"><div class="wrap sec"><div class="label label--green">The screens</div>'
      '<div class="sec-head"><h2>Every screen, <em>in order.</em></h2><p>' + sc.INTRO + '</p></div></div>'
      + sc.carousel(ALT, CLIP_ALT) + '</section>')

    a('<section class="wrap sec" id="outcome"><div class="label label--green">Outcome</div>'
      '<div class="sec-head"><h2>What exists, <em>and what doesn’t yet.</em></h2><p>' + OUTCOME + '</p></div>'
      '<div class="measures">' + ''.join(
          '<div><b>%02d</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(MEASURE)) + '</div>'
      '<a class="next" href="/work/sift"><div><small class="label">Next case</small><b>REISift</b></div>'
      '<span class="btn">Read it<span>' + ARROW + '</span></span></a></section>')

    a('<footer class="dark ft"><div class="wrap">'
      '<div class="label label--green" style="color:var(--on-dark-mute);margin-bottom:32px">Get in touch</div>'
      '<h2>Got a problem <em>worth solving?</em></h2>'
      '<a class="btn btn--light" href="' + EMAIL + '">bruno@bleite.work<span>' + ARROW + '</span></a>'
      '<div class="cols"><div><small>Based in</small>Florianópolis, Brazil<br/>From Recife, Pernambuco</div>'
      '<div><small>This case</small><a href="/work/subjective">Current version</a>'
      '<a href="/_alt/line/subjective/">Alt: line</a></div>'
      '<div><small>Pages</small><a href="/_alt/editorial/">Alt home: editorial</a><a href="/sobre">About</a></div>'
      '<div><small>Elsewhere</small><a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a></div></div>'
      '<div class="fine">© 2026 Bruno Leite</div></div></footer>')
    a('<script>' + JS_A + sc.JS + STORY_JS + '</script></body></html>')
    return ''.join(o)


# ---------------------------------------------------------------------------
# Line
# ---------------------------------------------------------------------------

CSS_L = CSS_C + DEV_CSS + sc.CSS + """
.screens .sc { --sc-bg: #F2F1EB; --sc-ink: #121212; --sc-mute: #55554F; --sc-line: rgba(18, 18, 18, .16); --sc-mono: var(--mono); }
.hero { min-height: auto; padding-bottom: 40px; }
.hero h1 { max-width: 11em; text-wrap: balance; }
.mk b.ix { color: #6155F5; }
.ind { --line: rgba(255, 255, 255, .2); --ink-3: rgba(255, 255, 255, .55); --green-text: #fff; --br: #fff; --g-ink: #fff; background: #6155F5; color: #fff; }
.ind .shead p { color: rgba(255, 255, 255, .78); }
.trio { display: flex; justify-content: center; align-items: flex-start; gap: clamp(12px, 3vw, 44px); padding-top: clamp(40px, 5vw, 72px); height: clamp(360px, 46vw, 640px); overflow: hidden; }
.trio .dev { --w: clamp(120px, 17vw, 260px); margin-top: clamp(30px, 5vw, 70px); }
.trio .dev.lead { --w: clamp(140px, 20vw, 300px); margin-top: 0; }

.kv { border-top: 1px solid var(--line); margin-top: clamp(40px, 5vw, 64px); }
.kv > div { display: grid; grid-template-columns: 1fr 44px 1fr; align-items: baseline; padding: 20px 0; border-bottom: 1px solid var(--line); }
.kv small { justify-self: end; padding-right: 18px; font: 500 11px/1.4 var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--ink-3); }
.kv i { justify-self: center; width: 7px; height: 7px; background: var(--ink); align-self: center; }
.kv span { padding-left: 18px; max-width: 30em; color: var(--ink-2); font-size: 16px; }
.kv > div.hi { background: rgba(97, 85, 245, .07); }
.kv > div.hi i { background: #6155F5; }
.kv > div.hi span { color: var(--ink); font-size: 18px; line-height: 1.45; }

.say { position: relative; z-index: 1; max-width: 720px; margin: clamp(56px, 7vw, 96px) auto; padding: 22px 12px; text-align: center; background: var(--paper); }
.say .mono { display: block; margin-bottom: 14px; color: #1A9E3C; }
.say b { display: block; font-size: clamp(24px, 2.6vw, 38px); font-weight: 720; letter-spacing: -.035em; line-height: 1.08; text-wrap: balance; }

.body2 { display: grid; grid-template-columns: 1fr 44px 1fr; margin-top: clamp(32px, 4vw, 48px); }
.body2 p { margin: 0; color: var(--ink-2); font-size: 16px; text-wrap: pretty; }
.body2 > div:first-child { grid-column: 1; text-align: right; padding-right: 18px; }
.body2 > div:first-child p { margin-left: auto; max-width: 30em; }
.body2 > div:last-child { grid-column: 3; padding-left: 18px; }
.body2 > div:last-child p { max-width: 30em; }

.pair { display: grid; grid-template-columns: 1fr 44px 1fr; align-items: start; margin-top: clamp(40px, 5vw, 64px); }
.pair > .dev:first-child { justify-self: end; margin-right: 18px; margin-top: clamp(30px, 4vw, 60px); }
.pair > .dev:last-child { grid-column: 3; justify-self: start; margin-left: 18px; }
.pair .dev { --w: clamp(150px, 19vw, 280px); }
.pair .lbl { grid-column: 1 / -1; margin-top: 18px; text-align: center; }
.pair-txt { grid-template-columns: 1fr 44px 1fr; }

.ind .list { padding-bottom: clamp(60px, 8vw, 110px); }
.ind .row { min-height: clamp(150px, 13vw, 180px); }
.ind .row .no { color: rgba(255, 255, 255, .7); }
.ind .row.on .no { background: #fff; color: #6155F5; border-color: #fff; }
.ind .row .ln { color: rgba(255, 255, 255, .85); }
.ind .prev { width: auto; height: auto; aspect-ratio: auto; }
.ind .prev > * { position: absolute; inset: auto; left: 0; top: 0; background: #0d0d10; box-shadow: inset 0 0 0 1.5px #2c2c31, 0 30px 60px rgba(20, 10, 90, .45); }
.ind .prev { --w: clamp(170px, 15vw, 220px); width: var(--w); height: calc(var(--w) * 2.09); }
.ind .prev > .dev { --w: inherit; }
.ind .row .thumb { aspect-ratio: auto; box-shadow: none; background: none; padding: 8px 0 0; }

.types .row .nm { color: var(--ink); text-align: right; }
.types.long .row .nm { font-size: clamp(22px, 2vw, 30px); max-width: 14em; }
.types .row .ln { opacity: 1; transform: none; margin: 0; color: var(--ink-2); }
.types .row .no { background: #6155F5; color: #fff; border-color: #6155F5; }
.types .row.on .no { background: var(--ink); border-color: var(--ink); }

@media (max-width: 860px) {
  .kv > div, .body2, .pair { grid-template-columns: 1fr; }
  .kv small { justify-self: start; padding: 0 0 6px; }
  .kv i { display: none; }
  .kv span { padding: 0; }
  .body2 > div:first-child, .body2 > div:last-child { grid-column: 1; text-align: left; padding: 0; }
  .body2 > div:first-child { margin-bottom: 20px; }
  .body2 > div:first-child p { margin-left: 0; }
  .pair { display: flex; justify-content: center; gap: 12px; }
  .pair > .dev:first-child, .pair > .dev:last-child { margin: 0; }
  .pair > .dev:first-child { margin-top: 30px; }
  .pair .dev { --w: 42vw; }
  .pair .lbl { display: none; }
  .ind .row .thumb .dev { --w: 160px; }
  .types .row .nm { color: var(--ink); }
  .say { text-align: left; margin-left: 0; }
  .types .row .nm { text-align: left; }
  .mpair { flex-direction: column; align-items: center; }
  .mpair .kv { width: 100%; margin-top: 32px !important; }
  .mpair .kv span { padding-left: 0 !important; }
}
"""


def shead(n, label, h2, p, cnt=None, cid=None):
    return ('<div class="shead"><div class="mk"><b>%s</b><span>/</span>%s</div>' % (n, label) +
            ('<div class="mono cnt">%s <span id="%s"></span></div>' % (cnt, cid) if cnt else '<span></span>') +
            '<h2>' + h2 + '</h2><p>' + p + '</p></div>')


def build_l():
    o = []
    a = o.append
    a(head("Subjective – Bruno Leite (alt: line)", DESC, CSS_L, "#F2F1EB"))
    a('<body>')
    a('<div class="wrap"><header class="hd"><a class="name" href="/_alt/line/">Bruno Leite</a>'
      '<nav><a href="/_alt/line/#work">Work</a><a href="#model">Model</a><a href="#checkin">Check-in</a>'
      '<a href="#contact">Contact<i></i></a></nav></header></div>')

    a('<section class="wrap axis hero"><div class="mk"><b>05</b><span>/</span>Case study</div>'
      '<h1>Subjective: connect the dots.</h1>'
      '<p>Sleep quality, mood, exercise, what you eat. If you can track it, you can understand '
      'it. An iOS app for understanding how your habits affect each other, designed and built '
      'by me, alone.</p>'
      '<div class="foot"><div class="where mono"><span>iOS · SwiftUI</span><span>November 2025 · Unreleased</span></div>'
      '<a class="talk" href="#overview"><span>[</span> Read<br/>the case <span>]</span></a></div></section>')

    a('<section class="ind"><div class="wrap axis"><div class="trio">' + dev("clip:onboarding") +
      dev("journal", cls="lead") + dev("detail") + '</div></div></section>')

    a('<section class="wrap axis" id="overview" style="padding-top:28px;padding-bottom:clamp(80px,10vw,140px)">' +
      shead("01", "Overview", "A habit tracker that<br/>doesn’t try to change<br/>your habits.", OVERVIEW_2) +
      '<div class="body2"><div><p>' + OVERVIEW + '</p></div><div></div></div>'
      '<div class="kv">' + ''.join('<div><small>' + k + '</small><i></i><span>' + v + '</span></div>' for k, v in META) +
      '<div class="hi"><small>Problem to solve</small><i></i><span>' + PROBLEM_TO_SOLVE + '</span></div></div></section>')

    qs = [("Sleep", "Why do I sleep badly some nights and not others?"),
          ("Coffee", "Does the second coffee change my mood?"),
          ("Stress", "Am I stressed because I skipped the gym, or did I skip it because I was stressed?")]
    a('<section class="wrap axis" id="problem" style="border-top:1px solid var(--line);padding-top:28px">' +
      shead("02", "The problem", "Streaks answer<br/>the wrong question.",
            "The questions people ask about themselves are about relationships.", "Question", "qc") +
      '<div class="list types" data-list="#qc" style="padding-bottom:0">' + ''.join(
          '<div class="row"><span class="nm">%s</span><span class="no">%02d</span><span class="tx"><p class="ln">%s</p></span></div>'
          % (t, i + 1, q) for i, (t, q) in enumerate(qs)) + '</div>'
      '<div class="duo"><div><span class="mono">A streak counter</span><p>Records whether you did a thing.</p></div>'
      '<i>[<b></b>]</i><div><span class="mono">Subjective</span><p>Asks what the thing did to you.</p></div></div>'
      '<div class="say"><span class="mono">The reframe</span><b>' + REFRAME + '</b></div></section>')

    a('<section class="wrap axis" id="why" style="border-top:1px solid var(--line);padding-top:28px;padding-bottom:clamp(80px,10vw,140px)">' +
      shead("03", "Why now", "An idea that waited<br/>for the analysis.", WHY_NOW, "Promise", "pc") +
      '<div class="body2"><div></div><div><p>' + WHY_NOW_2 + '</p></div></div>'
      '<div class="list types" data-list="#pc" style="padding-bottom:0">' + ''.join(
          '<div class="row"><span class="nm">%s</span><span class="no">%02d</span><span class="tx"><p class="ln">%s</p></span></div>'
          % (t, i + 1, d) for i, (t, d) in enumerate(PROMISES)) + '</div></section>')

    a('<section class="wrap axis" id="model" style="border-top:1px solid var(--line);padding-top:28px;padding-bottom:clamp(80px,10vw,140px)">' +
      shead("04", "The model", "Five ways<br/>to measure a day.",
            "Forcing every kind of data into one input would make the comparisons meaningless.", "Type", "tc") +
      '<div class="body2"><div><p>' + MODEL + '</p></div><div></div></div>'
      '<div class="list types" data-list="#tc" style="padding-bottom:0">' + ''.join(
          '<div class="row"><span class="nm">%s</span><span class="no">%02d</span><span class="tx"><p class="ln">%s</p></span></div>'
          % (t, i + 1, e) for i, (t, e) in enumerate(TYPES)) + '</div>'
      '<div class="pair mpair">' + dev("new-variable") + '<div class="kv" style="grid-column:3;margin:0;border-top:0">' +
      ''.join('<div style="grid-template-columns:1fr"><span style="padding-left:18px"><b style="display:block;color:var(--ink);font-weight:650;margin-bottom:4px">' + t + '</b>' + d + '</span></div>'
              for t, d in MODEL_POINTS) +
      '</div></div></section>')

    a('<section class="ind" id="checkin"><div class="wrap axis" style="padding-top:28px">' +
      shead("05", "The check-in", "Logging has to<br/>take seconds.", CHECKIN, "Step", "sc") +
      '<div class="list" data-list="#sc">')
    prev = []
    for i, (s, t, d) in enumerate(STEPS):
        prev.append(dev(s, managed=True))
        a('<div class="row"><span class="nm">' + t + '</span><span class="no">%02d</span>' % (i + 1) +
          '<span class="tx"><div><p class="ln">' + d + '</p><div class="thumb">' + dev(s) + '</div></div></span></div>')
    a('<div class="prev" aria-hidden="true">' + ''.join(prev) + '</div></div></div></section>')

    a('<section class="wrap axis" style="padding:1px var(--pad)"><div class="say"><span class="mono">The principle</span><b>' +
      PRINCIPLE + '</b></div></section>')

    a('<section class="wrap axis" id="payoff" style="border-top:1px solid var(--line);padding-top:28px;padding-bottom:clamp(80px,10vw,140px)">' +
      shead("06", "The payoff", "From logging<br/>to understanding.", "Is today different? Then: why?") +
      '<div class="pair">' + dev("insights") + dev("detail") +
      '<p class="lbl mono" style="color:var(--ink-3)">Insights and a detail view, on sample data</p></div>'
      '<div class="duo" style="margin-top:40px;border-top:1px solid var(--line)"><div><span class="mono">Outside your norm</span><p>' + NORM +
      '</p></div><i>[<b></b>]</i><div><span class="mono">Then the connections</span><p>' + CONNECT + '</p></div></div></section>')

    a('<section class="wrap axis" id="craft" style="border-top:1px solid var(--line);padding-top:28px;padding-bottom:clamp(80px,10vw,140px)">' +
      shead("07", "The craft", "Built with AI,<br/>drawn by hand.", "“Wow, it’s quiet in here.”", "Detail", "cc") +
      '<div class="pair">' + dev("sign-in") + dev("clip:empty-state") +
      '<p class="lbl mono" style="color:var(--ink-3)">The sign-in, and the journal before anything is tracked</p></div>'
      '<div class="body2"><div><p>' + CRAFT_TXT + '</p></div><div></div></div>'
      '<div class="list types" data-list="#cc" style="padding-bottom:0">' + ''.join(
          '<div class="row"><span class="nm">%s</span><span class="no">%02d</span><span class="tx"><p class="ln">%s</p></span></div>'
          % (t, i + 1, d) for i, (t, d) in enumerate(CRAFT)) + '</div>'
      '<div class="say"><span class="mono">The lesson</span><b>' + LESSON + '</b></div></section>')

    a('<section class="screens" id="screens" style="padding-bottom:clamp(80px,10vw,140px)">'
      '<div class="wrap axis" style="border-top:1px solid var(--line);padding-top:28px">' +
      shead("08", "The screens", "Every screen,<br/>in order.", sc.INTRO) + '</div>'
      + sc.carousel(ALT, CLIP_ALT) + '</section>')

    a('<section class="wrap axis" id="outcome" style="border-top:1px solid var(--line);padding-top:28px;padding-bottom:clamp(80px,10vw,140px)">' +
      shead("09", "Outcome", "What exists, and<br/>what doesn’t yet.", "Nothing is released, so there is no usage data yet.", "Measure", "mc") +
      '<div class="body2"><div></div><div><p>' + OUTCOME + '</p></div></div>'
      '<div class="list types long" data-list="#mc" style="padding-bottom:0">' + ''.join(
          '<div class="row"><span class="nm">%s</span><span class="no">%02d</span><span class="tx"><p class="ln">%s</p></span></div>'
          % (t, i + 1, d) for i, (t, d) in enumerate(MEASURE)) + '</div></section>')

    a('<section class="contact" id="contact"><div class="wrap axis" style="padding-top:28px">'
      '<div class="shead"><div class="mk"><b>10</b><span>/</span>Next</div><span></span>'
      '<h2>Next case:<br/>REISift.</h2>'
      '<p>From a list-stacking tool to a full CRM, as its first designer.</p></div>'
      '<a class="box" href="/work/sift"><b class="br">Read the next case</b>'
      '<span>or write directly <u>bruno@bleite.work</u></span></a>'
      '<footer class="ft mono"><div><span>Bruno Leite © 2026</span>'
      '<a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a>'
      '<a href="/work/subjective">Current version</a><a href="/_alt/editorial/subjective/">Alt: editorial</a>'
      '<a href="/_alt/line/">Alt home: line</a></div>'
      '<div class="where"><span>Based in Brazil</span><span><span data-clock>--:--</span> Florianópolis</span></div>'
      '</footer></div></section>')
    a('<script>' + JS_C + sc.JS + '</script></body></html>')
    return ''.join(o)


from build_home_alts import write  # noqa: E402,F811  (one writer, which also links editorial pages)


if __name__ == "__main__":
    write("_alt/editorial/subjective/index.html", build_e())
    write("_alt/line/subjective/index.html", build_l())

"""Every screen of Subjective on a curved, draggable carousel.

Shared by the three versions of the case study (tools/build_subjective.py and
tools/build_subjective_alts.py). After the "Tools you need" carousel on
welcome.alike.page: cards sit on the inside of a cylinder, each one turned by
its distance from the centre, the edges blur out, and only the centre card
shows its caption. It advances on its own every few seconds (paused on hover,
focus, the pause button, or reduced motion), and can be dragged, clicked, or
moved with the arrows and arrow keys. A card that is a screen recording plays
only while it is in the middle and the carousel is on screen.

Each page themes it through custom properties on the section:
--sc-bg (the colour the edges fade into), --sc-ink, --sc-mute, --sc-line and
--sc-mono.
"""

SCREEN = "/assets/media/subjective-screen-%s.jpg"
CLIP = "/assets/media/subjective-clip-%s.mp4"

# In the order you meet them. (screen or "clip:<screen>", title, one line)
# Onboarding step two is left out: its screen carries the "Minuature Paiting"
# typo. Routines is left out: the tab is a placeholder with no feature behind it.
ITEMS = [
    ("sign-in", "Sign in", "Apple, Google or email."),
    ("clip:onboarding", "Track your habits", "Onboarding, the first step."),
    ("clip:connect", "Connect the dots", "Onboarding, the last step."),
    ("clip:empty-state", "Empty journal", "Before anything is tracked."),
    ("new-variable", "New variable", "Five types and a live preview of the row."),
    ("journal", "Journal", "A week strip and every variable&#x27;s latest value."),
    ("clip:swipe", "Swipe to check in", "Swipe a row, tap the answer."),
    ("clip:dial", "The dial", "Numbers set on a ruler you scrub."),
    ("variables", "Each type, its own summary", "Dots, ticks, totals and changes."),
    ("detail", "Variable detail", "Averages, peak, streak and AI insights."),
    ("insights", "Insights", "What is outside your norm right now."),
    ("settings", "Settings", "Notifications and integrations, designed but not wired up."),
]

TONES = ["indigo", "plum", "lilac", "coral", "sand", "night"]

_WORDS = {10: "Ten", 11: "Eleven", 12: "Twelve", 13: "Thirteen", 14: "Fourteen"}
INTRO = ("%s screens, from sign-in to settings, each captured from the running app. "
         "The recordings play when they reach the middle. Drag, click a screen at the "
         "side, or use the arrows." % _WORDS.get(len(ITEMS), str(len(ITEMS))))


def carousel(alt, clip_alt, label="Every screen of the app"):
    """The carousel's markup. `alt` and `clip_alt` describe each screen and clip."""
    n = len(ITEMS)
    cards = []
    for i, (name, title, line) in enumerate(ITEMS):
        if name.startswith("clip:"):
            s = name[5:]
            media = ('<video muted loop playsinline preload="none" data-managed poster="%s" aria-label="%s">'
                     '<source src="%s" type="video/mp4"/></video>'
                     % (SCREEN % s, clip_alt[s], CLIP % s))
        else:
            media = ('<img src="%s" alt="%s" loading="lazy" draggable="false"/>'
                     % (SCREEN % name, alt[name]))
        cards.append(
            '<li class="sc-card sc-%s" aria-roledescription="slide" aria-label="%d of %d: %s">'
            '<div class="sc-stage"><div class="sc-dev"><div class="sc-scr">%s</div></div></div>'
            '<div class="sc-cap"><b>%s</b><span>%s</span></div></li>'
            % (TONES[i % len(TONES)], i + 1, n, title.replace("&#x27;", "’"), media, title, line))
    return (
        '<div class="sc" data-screens role="region" aria-roledescription="carousel" '
        'aria-label="%s" tabindex="0">' % label +
        '<div class="sc-view"><ul class="sc-track">' + "".join(cards) + '</ul></div>'
        '<div class="sc-ctl">'
        '<button type="button" class="sc-btn" data-dir="-1" aria-label="Previous screen">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
        '<span class="sc-count" aria-hidden="true"><b>01</b> / %02d</span>' % n +
        '<button type="button" class="sc-btn" data-dir="1" aria-label="Next screen">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>'
        '<button type="button" class="sc-btn sc-play" aria-label="Pause the carousel" aria-pressed="false">'
        '<svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6v12M15 6v12"/></svg>'
        '<svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
        '</button></div>'
        '<p class="sc-live" aria-live="polite"></p></div>')


CSS = """
.sc { --sc-bg: #fff; --sc-ink: #121212; --sc-mute: #6b6b66; --sc-line: rgba(0, 0, 0, .14);
  --sc-mono: ui-monospace, 'SF Mono', Menlo, Consolas, monospace;
  --cw: clamp(228px, 23vw, 316px);
  position: relative; color: var(--sc-ink); outline: none; }
.sc:focus-visible .sc-view { outline: 2px solid currentColor; outline-offset: -2px; }
.sc-view { position: relative; overflow: hidden; padding: 56px 0 8px;
  cursor: grab; touch-action: pan-y; user-select: none; -webkit-user-select: none; }
.sc-view.is-drag { cursor: grabbing; }
/* The edges fade into the page and blur, like the reference. */
.sc-view::before, .sc-view::after { content: ""; position: absolute; top: 0; bottom: 0; z-index: 200;
  width: clamp(40px, 16vw, 260px); pointer-events: none;
  -webkit-backdrop-filter: blur(7px); backdrop-filter: blur(7px); }
.sc-view::before { left: 0; background: linear-gradient(90deg, var(--sc-bg) 8%, transparent);
  -webkit-mask-image: linear-gradient(90deg, #000 30%, transparent); mask-image: linear-gradient(90deg, #000 30%, transparent); }
.sc-view::after { right: 0; background: linear-gradient(270deg, var(--sc-bg) 8%, transparent);
  -webkit-mask-image: linear-gradient(270deg, #000 30%, transparent); mask-image: linear-gradient(270deg, #000 30%, transparent); }
.sc-track { position: relative; height: calc(var(--cw) * 1.32 + 92px); margin: 0; padding: 0; list-style: none;
  perspective: 1500px; perspective-origin: 50% 40%; }
.sc-card { position: absolute; top: 0; left: 50%; width: var(--cw); margin-left: calc(var(--cw) / -2);
  transform-origin: 50% 50%; will-change: transform; backface-visibility: hidden; }
.sc-stage { position: relative; height: calc(var(--cw) * 1.32); border-radius: calc(var(--cw) * .09);
  overflow: hidden; display: grid; place-items: center;
  box-shadow: inset 0 0 0 1px rgba(0, 0, 0, .1), 0 30px 60px -36px rgba(20, 12, 60, .55); }
.sc-indigo .sc-stage { background: radial-gradient(120% 90% at 50% 0%, #8379FF 0%, #6155F5 40%, #2A1F8F 100%); }
.sc-plum .sc-stage { background: radial-gradient(90% 110% at 80% 15%, #6B2380 0%, #33093D 65%); }
.sc-lilac .sc-stage { background: radial-gradient(110% 90% at 30% 10%, #EDE9FF 0%, #C9C1FA 55%, #A79BF2 100%); }
.sc-coral .sc-stage { background: linear-gradient(160deg, #F2A79B 0%, #E07D73 55%, #C5585A 100%); }
.sc-sand .sc-stage { background: linear-gradient(170deg, #F1ECE2 0%, #E2DACA 100%); }
.sc-night .sc-stage { background: radial-gradient(100% 90% at 50% 0%, #3A3F49 0%, #1B1D22 70%); }
/* The phone: a CSS frame around a raw 660x1433 screen, sized by --w. */
.sc-dev { --w: calc(var(--cw) * .56); position: relative; width: var(--w); padding: calc(var(--w) * .034);
  border-radius: calc(var(--w) * .158); background: #0d0d10;
  box-shadow: inset 0 0 0 1.5px #2c2c31, inset 0 0 0 3px #0d0d10, 0 24px 50px -20px rgba(0, 0, 0, .5); }
.sc-scr { position: relative; aspect-ratio: 660 / 1433; overflow: hidden; border-radius: calc(var(--w) * .125); background: #fff; }
.sc-scr img, .sc-scr video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; pointer-events: none; }
.sc-cap { display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 26px 8px 0;
  text-align: center; opacity: var(--cap, 0); transform: translateY(calc((1 - var(--cap, 0)) * 8px)); }
.sc-cap b { font-size: clamp(19px, 1.7vw, 24px); font-weight: 500; letter-spacing: -.01em; line-height: 1.2; }
.sc-cap span { font-size: 15px; line-height: 1.4; color: var(--sc-mute); }
.sc-ctl { display: flex; align-items: center; justify-content: center; gap: 12px; margin-top: 22px; }
.sc-btn { display: grid; place-items: center; width: 44px; height: 44px; padding: 0; border-radius: 50%;
  border: 1px solid var(--sc-line); background: transparent; color: var(--sc-ink); cursor: pointer;
  transition: background .2s, border-color .2s; }
.sc-btn:hover { border-color: var(--sc-ink); }
.sc-btn:focus-visible { outline: 2px solid var(--sc-ink); outline-offset: 2px; }
.sc-btn svg { width: 18px; height: 18px; fill: none; stroke: currentColor; stroke-width: 1.8;
  stroke-linecap: round; stroke-linejoin: round; }
.sc-play { margin-left: 8px; }
.sc-play .i-play { display: none; }
.sc-play[aria-pressed="true"] .i-play { display: block; fill: currentColor; stroke: none; }
.sc-play[aria-pressed="true"] .i-pause { display: none; }
.sc-count { min-width: 64px; text-align: center; font: 500 13px/1 var(--sc-mono); letter-spacing: .06em; color: var(--sc-mute); }
.sc-count b { color: var(--sc-ink); font-weight: 500; }
.sc-live { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
@media (max-width: 767px) { .sc { --cw: 62vw; } .sc-view { padding-top: 32px; } }
"""

JS = r"""
(function () {
  [].forEach.call(document.querySelectorAll("[data-screens]"), function (root) {
    var view = root.querySelector(".sc-view"), cards = [].slice.call(root.querySelectorAll(".sc-card"));
    var N = cards.length, STEP = 30 * Math.PI / 180, R = 600, W = 300;
    var count = root.querySelector(".sc-count b"), live = root.querySelector(".sc-live");
    var playBtn = root.querySelector(".sc-play");
    var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    var cur = 0, target = 0, shown = null, active = -1, idle = 0, last = 0;
    var inView = false, hover = false, focus = false, paused = reduce, drag = null, raf = 0;
    if (reduce) playBtn.setAttribute("aria-pressed", "true");

    function measure() { W = cards[0].offsetWidth; R = W * 1.12 / STEP; shown = null; }
    function wrap(d) { d = ((d % N) + N) % N; return d > N / 2 ? d - N : d; }
    function idx(p) { return ((Math.round(p) % N) + N) % N; }

    function render() {
      if (shown !== null && Math.abs(shown - cur) < 1e-4) return;
      shown = cur;
      cards.forEach(function (c, i) {
        var d = wrap(i - cur), th = d * STEP, a = Math.abs(th);
        if (a > 1.5) { c.style.visibility = "hidden"; c.setAttribute("aria-hidden", "true"); return; }
        c.style.visibility = ""; c.removeAttribute("aria-hidden");
        // The inside of a cylinder: cards further out come closer and turn to face the middle.
        c.style.transform = "translate3d(" + (R * Math.sin(th)).toFixed(1) + "px,0," +
          (R * (1 - Math.cos(th)) * .55).toFixed(1) + "px) rotateY(" + (-th).toFixed(4) + "rad)";
        c.style.zIndex = 100 - Math.round(Math.abs(d) * 10);
        c.style.opacity = a > 1.15 ? Math.max(0, (1.5 - a) / .35).toFixed(3) : "";
        c.style.setProperty("--cap", Math.max(0, 1 - Math.abs(d) * 1.8).toFixed(3));
      });
      var k = idx(cur);
      if (k !== active) { active = k; count.textContent = (k < 9 ? "0" : "") + (k + 1); syncVideo(); }
    }

    function syncVideo() {
      cards.forEach(function (c, i) {
        var v = c.querySelector("video"); if (!v) return;
        if (i === active && inView && !reduce && document.visibilityState === "visible") {
          var p = v.play(); if (p && p.catch) p.catch(function () {});
        } else if (!v.paused) { v.pause(); }
      });
    }

    function tick(now) {
      raf = 0;
      var dt = last ? Math.min(.064, (now - last) / 1000) : .016; last = now;
      if (!drag && !paused && !hover && !focus) {
        idle += dt; if (idle > 3.4) { idle = 0; target = Math.round(target) + 1; }
      }
      if (!drag) {
        cur += (target - cur) * (reduce ? 1 : 1 - Math.exp(-dt * 6.5));
        if (Math.abs(target - cur) < 1e-3) cur = target;
      }
      render();
      if (inView) raf = requestAnimationFrame(tick);
    }
    function start() { if (!raf && inView) { last = 0; raf = requestAnimationFrame(tick); } }

    function go(t, say) {
      target = t; idle = 0; start();
      if (say) { var c = cards[idx(t)]; live.textContent = c.getAttribute("aria-label"); }
    }

    root.querySelectorAll(".sc-btn[data-dir]").forEach(function (b) {
      b.addEventListener("click", function () { go(Math.round(target) + +b.dataset.dir, true); });
    });
    playBtn.addEventListener("click", function () {
      paused = !paused; idle = 0;
      playBtn.setAttribute("aria-pressed", paused ? "true" : "false");
      playBtn.setAttribute("aria-label", paused ? "Play the carousel" : "Pause the carousel");
    });
    root.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        e.preventDefault(); go(Math.round(target) + (e.key === "ArrowRight" ? 1 : -1), true);
      }
    });
    root.addEventListener("focusin", function () { focus = true; });
    root.addEventListener("focusout", function (e) { if (!root.contains(e.relatedTarget)) focus = false; });
    view.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") hover = true; });
    view.addEventListener("pointerleave", function () { hover = false; idle = 0; });

    // Drag moves the cylinder one card per card-width; release snaps with a little throw.
    view.addEventListener("pointerdown", function (e) {
      if (e.button) return;
      drag = { x: e.clientX, y: e.clientY, c: cur, t: performance.now(), v: 0, lx: e.clientX, moved: false, id: e.pointerId };
    });
    view.addEventListener("pointermove", function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      var dx = e.clientX - drag.x;
      if (!drag.moved) {
        if (Math.abs(dx) < 6) return;
        if (Math.abs(e.clientY - drag.y) > Math.abs(dx)) { drag = null; return; }
        drag.moved = true; try { view.setPointerCapture(e.pointerId); } catch (_) {} view.classList.add("is-drag");
      }
      var now = performance.now(), dt = Math.max(1, now - drag.t);
      drag.v = .8 * ((e.clientX - drag.lx) / dt) + .2 * drag.v; drag.t = now; drag.lx = e.clientX;
      cur = drag.c - dx / (W * 1.12); target = cur; start();
    });
    function end(e) {
      if (!drag) return;
      var d = drag; drag = null; view.classList.remove("is-drag");
      if (d.moved) { go(Math.round(cur - d.v * 1000 / (W * 1.12) * .18)); return; }
      // A click on a side card brings it to the middle.
      var card = e.target.closest && e.target.closest(".sc-card");
      if (card) { var i = cards.indexOf(card); go(cur + wrap(i - cur), true); }
    }
    view.addEventListener("pointerup", end);
    view.addEventListener("pointercancel", function () { if (drag) { drag = null; view.classList.remove("is-drag"); go(Math.round(cur)); } });

    new IntersectionObserver(function (es) {
      inView = es[0].isIntersecting; syncVideo(); if (inView) start();
    }, { threshold: .2 }).observe(root);
    document.addEventListener("visibilitychange", syncVideo);
    addEventListener("resize", function () { measure(); render(); });
    measure(); render();
  });
})();
"""

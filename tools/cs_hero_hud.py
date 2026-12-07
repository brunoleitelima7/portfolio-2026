"""The animated CargoSense hero: the fleet HUD, rebuilt in SVG so it can move.

It replaces the static cargosense-hud-map.png and keeps its layout, in that
image's pixels (viewBox 0 0 1400 1000): the map card with its rounded bottom
corners, "Shipments in review" set on the map, and the dark stats bar below.

The map is the real basemap from the APPWEB Sketch file, cropped and scaled to
where the design placed it (assets/media/cargosense-hud-basemap.jpg). On top:

- the tracked shipment 016-41341963 flies Kansas City to Québec along its arc,
  drawing the route behind it, its card showing a live temperature reading;
- the other shipments pop in and drift along their headings;
- one truck goes out of range a few seconds in, its dot turning red, and the
  "in review" count goes up by one;
- the counters count up when the hero first shows.

Under prefers-reduced-motion everything holds still, the shipment part way along.
"""
import math

ORIGIN = (671, 459)                         # Kansas City
DEST = (1201, 126)                          # Québec
ROUTE = "M671 459Q790 170 1201 126"
MAP_H = 880                                 # the map card; the stats bar fills the rest
R = 32                                      # one corner radius for the card and the outer frame
CARD = "M0 0H1400V%dA%d %d 0 0 1 %d %dH%dA%d %d 0 0 1 0 %dZ" % (
    MAP_H - R, R, R, 1400 - R, MAP_H, R, R, R, MAP_H - R)

# Material Icons "flight" and "local_shipping" (Apache 2.0), on a 24px grid.
PLANE = ("M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 "
         "3.5 1v-1.5L13 19v-5.5l8 2.5z")
TRUCK = ("M20 8h-3V4H3c-1.1 0-2 .9-2 2v11h2c0 1.66 1.34 3 3 3s3-1.34 3-3h6c0 1.66 1.34 3 3 3s3-1.34 "
         "3-3h2v-5l-3-4zM6 18.5c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 "
         "1.5zm13.5-9l1.96 2.5H17V9.5h2.5zm-1.5 9c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 "
         "1.5-.67 1.5-1.5 1.5z")

# (kind, x, y, drift dx, drift dy, status). Positions follow the original design.
CHIPS = [
    ("plane", 735, 108, 46, -10, "ok"),
    ("plane", 1227, 191, 30, 22, "ok"),
    ("plane", 467, 319, 40, -26, "ok"),
    ("plane", 235, 514, 44, -20, "ok"),
    ("plane", 1120, 412, -36, 24, "ok"),
    ("truck", 624, 191, 14, 4, "bad"),
    ("truck", 616, 561, 12, -6, "turn"),     # goes out of range a few seconds in
    ("truck", 1018, 725, -10, 6, "bad"),
]

# (count, label, column left, column right, key)
STATS = [
    (830, "All Active Shipments", 0, 524, ""),
    (15, "Shipments in Review", 524, 899, "review"),
    (6, "Shipments Being Triaged", 899, 1400, ""),
]


def chip(kind, x, y, dx, dy, status, i):
    icon = PLANE if kind == "plane" else TRUCK
    if kind == "plane":
        # The glyph points up; turn it toward the way it drifts.
        rot = math.degrees(math.atan2(dy, dx)) + 90
        glyph = ('<path d="%s" transform="translate(-26 -10) scale(.84) rotate(%.0f 12 12)"/>'
                 % (icon, rot))
    else:
        glyph = '<path d="%s" transform="translate(-26 -10) scale(.84)"/>' % icon
    return ('<g transform="translate(%d %d)"><g class="drift" style="--dx:%dpx;--dy:%dpx;--d:%ds">'
            '<g class="pop" style="--i:%d"><rect x="-34" y="-21" width="68" height="42" rx="21" '
            'class="pill" filter="url(#hs)"/><g class="ico">%s</g>'
            '<circle class="ring %s" cx="16" cy="0" r="5"/><circle class="st %s" cx="16" cy="0" r="5"/>'
            '</g></g></g>' % (x, y, dx, dy, 11 + i % 4 * 2, i, glyph, status, status))


def hud_html(alt, src):
    o = ['<div class="hud" role="img" aria-label="%s">' % alt,
         '<svg viewBox="0 0 1400 1000" aria-hidden="true" focusable="false">'
         '<defs><filter id="hs" x="-30%%" y="-40%%" width="160%%" height="200%%">'
         '<feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#0D2827" flood-opacity=".16"/></filter>'
         '<filter id="hc" x="-5%%" y="-5%%" width="110%%" height="120%%">'
         '<feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#000" flood-opacity=".45"/></filter>'
         '<clipPath id="hud-card"><path d="%s"/></clipPath></defs>' % CARD,
         '<rect class="bar" width="1400" height="1000"/>']
    # The stats bar: three columns, a count and its label centred in each.
    for x in (524, 899):
        o.append('<path class="div" d="M%d.5 %dV1000"/>' % (x, MAP_H))
    for n, label, a, b, key in STATS:
        o.append('<text class="stat" x="%d" y="959" text-anchor="middle"><tspan class="n"%s data-n="%d">%d'
                 '</tspan><tspan class="lbl" dx="10">%s</tspan></text>'
                 % ((a + b) // 2, ' data-k="%s"' % key if key else '', n, n, label))
    # The map card, its shadow falling on the bar.
    o.append('<path d="%s" class="card-bg" filter="url(#hc)"/>' % CARD)
    o.append('<image href="%s" width="1400" height="%d" preserveAspectRatio="none" '
             'clip-path="url(#hud-card)"/>' % (src, MAP_H))
    o.append('<text class="ttl"><tspan x="91" y="736">Shipments</tspan>'
             '<tspan x="91" y="783">in review</tspan></text>')
    o.append('<circle class="ping" cx="%d" cy="%d" r="40"/>' % ORIGIN)
    o.append('<path class="route-base" d="%s"/><path class="route" d="%s"/>' % (ROUTE, ROUTE))
    o.append('<g class="end" transform="translate(%d %d)"><circle class="halo" r="18"/>'
             '<circle class="pt" r="6"/></g>' % DEST)
    o.append('<g class="start" transform="translate(%d %d)"><circle class="halo" r="14"/>'
             '<circle class="pt" r="6"/></g>' % ORIGIN)
    o.extend(chip(*c, i) for i, c in enumerate(CHIPS))
    # The tracked shipment: a dot on the route, a leader, and its card.
    o.append('<g class="trk" transform="translate(%d %d)">'
             '<circle class="halo" r="15"/><circle class="pt" r="6"/>'
             '<path class="lead" d="M0 -9V-30"/>'
             '<g class="card" filter="url(#hs)"><rect x="-128" y="-72" width="256" height="42" rx="9"/></g>'
             '<path class="card-ico" d="%s" transform="translate(-117 -63)"/>'
             '<text class="id" x="-86" y="-45">016-41341963</text>'
             '<path class="sep" d="M58 -62V-40"/>'
             '<text class="temp" x="70" y="-45">4.6°C</text>'
             '</g>' % (ORIGIN + (PLANE,)))
    o.append('<g class="fs" transform="translate(1351 49)"><circle r="19"/>'
             '<path d="M-7 -2v-5h5M2 -7h5v5M7 2v5h-5M-2 7h-5v-5"/></g>')
    o.append('</svg></div>')
    return ''.join(o)


HUD_CSS = """
/* The animated fleet HUD in the hero (tools/cs_hero_hud.py). Unlike the other
   heroes it shows whole, stats bar included, so the stage grows to fit it. */
.hero-shot.t-cs { height: auto; padding-bottom: clamp(40px, 6vw, 96px); }
.hero-shot .hud { width: min(1100px, 100%); margin: 0 auto; aspect-ratio: 1400 / 1000;
  border-radius: """ + "%.4g%% / %.4g%%" % (R / 14, R / 10) + """;  /* R in viewBox units, so it scales with the card */
  overflow: hidden; box-shadow: 0 40px 90px -30px rgba(0, 0, 0, .7); }
.hud svg { display: block; width: 100%; height: 100%; }
.hud text { font-family: inherit; }
.hud .bar { fill: #3C4043; }
.hud .div { stroke: #616567; stroke-width: 1.5; }
.hud .stat { font-size: 36px; font-weight: 600; letter-spacing: -.01em; }
.hud .n { fill: #F1F1EF; font-variant-numeric: tabular-nums; transition: fill .3s; }
.hud .n.bump { fill: #FF8A8E; }
.hud .lbl { fill: #6E7276; font-size: 18px; font-weight: 600; letter-spacing: 0; }
.hud .card-bg { fill: #EEE; }
.hud .ttl { font-size: 52px; font-weight: 600; letter-spacing: -.02em; fill: #42464B; }
.hud .ping { fill: none; stroke: #0FA58C; stroke-width: 2; transform-box: fill-box; transform-origin: center;
  animation: hud-ping 4.2s ease-out infinite; }
.hud .route-base { fill: none; stroke: #0FA58C; stroke-opacity: .35; stroke-width: 2; stroke-dasharray: 2 7; stroke-linecap: round; }
.hud .route { fill: none; stroke: #0FA58C; stroke-width: 3; stroke-linecap: round; }
.hud .pt { fill: #0FA58C; }
.hud .halo { fill: #0FA58C; fill-opacity: .18; transform-box: fill-box; transform-origin: center; }
.hud .end.on .halo { animation: hud-land 1.6s ease-out infinite; }
.hud .start .halo { animation: hud-breathe 2.8s ease-in-out infinite; }
.hud .trk .halo { animation: hud-breathe 1.8s ease-in-out infinite; }
.hud .lead { stroke: #0FA58C; stroke-width: 2; stroke-dasharray: 2 3; }
.hud .card rect { fill: #fff; }
.hud .card-ico { fill: #55605E; }
.hud .id { font-size: 17px; font-weight: 600; fill: #0FA58C; letter-spacing: .01em; }
.hud .sep { stroke: #DDE2E1; stroke-width: 1.5; }
.hud .temp { font: 600 15px/1 var(--mono); fill: #3F4A48; font-variant-numeric: tabular-nums; }
.hud .pill { fill: #fff; }
.hud .ico { fill: #4A5553; }
.hud .st { fill: #12B76A; transition: fill .4s; }
.hud .st.bad, .hud .st.turn.out { fill: #E5484D; }
.hud .ring { fill: none; stroke: #12B76A; stroke-width: 2; opacity: 0; transform-box: fill-box; transform-origin: center; }
.hud .ring.bad, .hud .ring.turn.out { stroke: #E5484D; animation: hud-ripple 2.2s ease-out infinite; }
.hud .fs circle { fill: #14A894; }
.hud .fs path { fill: none; stroke: #fff; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.hud .pop { transform-box: fill-box; transform-origin: center; animation: hud-pop .6s cubic-bezier(.2, .9, .3, 1.3) both;
  animation-delay: calc(.25s + var(--i) * .12s); }
.hud .drift { animation: hud-drift var(--d) ease-in-out infinite alternate; }
@keyframes hud-pop { from { opacity: 0; transform: scale(.4); } }
@keyframes hud-drift { from { transform: translate(0, 0); } to { transform: translate(var(--dx), var(--dy)); } }
@keyframes hud-breathe { 50% { transform: scale(1.45); fill-opacity: .08; } }
@keyframes hud-land { from { transform: scale(.6); fill-opacity: .4; } to { transform: scale(2.2); fill-opacity: 0; } }
@keyframes hud-ripple { from { opacity: .9; transform: scale(1); } to { opacity: 0; transform: scale(3.4); } }
@keyframes hud-ping { from { opacity: .7; transform: scale(.15); } 70%, to { opacity: 0; transform: scale(3); } }
@media (prefers-reduced-motion: reduce) {
  .hud .pop, .hud .drift, .hud .halo, .hud .ring, .hud .ping { animation: none !important; }
  .hud .ping { display: none; }
}
"""

HUD_JS = """
(function () {
  var hud = document.querySelector('.hud');
  if (!hud) return;
  var route = hud.querySelector('.route'), trk = hud.querySelector('.trk'),
      end = hud.querySelector('.end'), temp = hud.querySelector('.temp'), ico = hud.querySelector('.card-ico');
  var L = route.getTotalLength();
  route.style.strokeDasharray = L;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function place(t) {
    var a0 = route.getPointAtLength(Math.max(0, t * L - 1)), a1 = route.getPointAtLength(Math.min(L, t * L + 1)),
        p = route.getPointAtLength(t * L);
    var a = Math.atan2(a1.y - a0.y, a1.x - a0.x) * 180 / Math.PI + 90;
    trk.setAttribute('transform', 'translate(' + p.x.toFixed(1) + ' ' + p.y.toFixed(1) + ')');
    ico.setAttribute('transform', 'translate(-117 -63) rotate(' + a.toFixed(0) + ' 12 12)');
    route.style.strokeDashoffset = (L * (1 - t)).toFixed(1);
  }
  function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }

  if (reduce) { place(.55); return; }

  // Counters count up once; the truck that goes out of range bumps "in review".
  function count(el, to, ms) {
    var t0 = performance.now();
    (function f(now) {
      var k = Math.min(1, (now - t0) / ms);
      el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3)));
      if (k < 1) requestAnimationFrame(f);
    })(t0);
  }
  hud.querySelectorAll('.n').forEach(function (n) { count(n, +n.dataset.n, 1400); });
  setTimeout(function () {
    hud.querySelectorAll('.turn').forEach(function (c) { c.classList.add('out'); });
    var n = hud.querySelector('.n[data-k="review"]');
    if (n) { n.textContent = +n.dataset.n + 1; n.classList.add('bump'); setTimeout(function () { n.classList.remove('bump'); }, 1600); }
  }, 3800);

  // The tracked flight: about 7.5s in the air, a short stop at Québec, then round again.
  var FLY = 7500, HOLD = 1900, FADE = 700, CYCLE = FLY + HOLD + FADE, t0 = null, seen = true, last = 0, tick = -1;
  function frame(now) {
    if (!seen) { t0 = null; return; }
    if (t0 === null) t0 = now - last;
    var e = (now - t0) % CYCLE; last = e;
    place(ease(Math.min(1, e / FLY)));
    end.classList.toggle('on', e > FLY && e < FLY + HOLD);
    var o = e > FLY + HOLD ? 1 - (e - FLY - HOLD) / FADE : Math.min(1, e / 400);
    trk.style.opacity = route.style.opacity = o.toFixed(2);
    if (Math.floor(now / 450) !== tick) {
      tick = Math.floor(now / 450);
      temp.textContent = (4.6 + Math.sin(now / 1300) * .5 + (Math.random() - .5) * .12).toFixed(1) + '\\u00b0C';
    }
    requestAnimationFrame(frame);
  }
  new IntersectionObserver(function (es) {
    var v = es[0].isIntersecting;
    if (v && !seen) { seen = true; requestAnimationFrame(frame); }
    seen = v;
  }).observe(hud);
  requestAnimationFrame(frame);
})();
"""

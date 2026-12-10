"""The Loadsmart carrier-journey flow, built in the page instead of shown as a picture.

The steps are plain HTML laid out on a three-column grid, so the text stays sharp at
any width and the Portuguese build translates it like any other copy. The script
measures where each step landed and draws the arrows between them as SVG, and
redraws them when the layout changes.

On first view the diagram builds itself in journey order: each arrow draws from its
source, and the step it points to pops in as the arrow arrives. Branch labels fade in
with their arrow. With reduced motion everything is shown at once.

Compared with the original image, the "No" branch of "Agrees with pricing?" now leads
into "Places a bid" (the image had an arrow that pointed at nothing), and the
"Prefferred" typo is fixed.
"""

# (id, kind, text, grid row, grid column). Cards sit in the tray, a row of their own.
# Steps alone on their row span all three columns, so long labels never squeeze the grid.
NODES = [
    ("start", "start", "", 1, "1/4"),
    ("onboard", "pill", "Gets onboarded", 2, "1/4"),
    ("board", "card", "Visits the load board", 3, ""),
    ("email", "card", "Receives an email", 3, ""),
    ("notif", "card", "Receives a preferred lane notification", 3, ""),
    ("lane", "note", "Sets the load lane as preferred", 4, "3"),
    ("review", "box", "Reviews the load", 4, "2"),
    ("price", "q", "Agrees with pricing?", 5, "1/4"),
    ("bid", "box", "Places a bid", 6, "1"),
    ("award", "q", "Awarded?", 7, "1"),
    ("book", "box", "Books the load", 7, "2"),
    ("move", "pill", "Moves the load", 8, "1/4"),
]
# (from, side, to, side, dashed, label). Listed in journey order: the entrance follows it.
EDGES = [
    ("start", "b", "onboard", "t", False, ""),
    ("onboard", "b", "tray", "t", False, ""),
    ("tray", "b", "review", "t", False, ""),
    ("review", "r", "lane", "b", True, ""),
    ("lane", "t", "notif", "b", True, ""),
    ("review", "b", "price", "t", False, ""),
    ("price", "b", "book", "t", False, "Yes"),
    ("price", "l", "bid", "t", False, "No"),
    ("bid", "b", "award", "t", True, ""),
    ("award", "b", "book", "l", True, ""),
    ("book", "b", "move", "t", False, ""),
]


def flow_html(alt):
    cards = ''.join('<div class="fl-n fl-card" data-n="%s">%s</div>' % (nid, text)
                    for nid, kind, text, _, _ in NODES if kind == "card")
    body = []
    for nid, kind, text, row, col in NODES:
        if kind == "card":
            if nid == "board":
                body.append('<div class="fl-n fl-tray" data-n="tray" data-stagger style="grid-row:%d;grid-column:1/4">%s</div>'
                            % (row, cards))
            continue
        body.append('<div class="fl-n fl-%s" data-n="%s" style="grid-row:%d;grid-column:%s">%s</div>'
                    % (kind, nid, row, col, text))
    edges = ''.join('<i data-e="%s %s %s %s%s">%s</i>' % (a, sa, b, sb, " d" if d else "", lab)
                    for a, sa, b, sb, d, lab in EDGES)
    return ('<figure class="flow" data-flow role="img" aria-label="%s">' % alt +
            '<svg class="fl-wires" aria-hidden="true"></svg>'
            '<div class="fl-grid" aria-hidden="true">' + ''.join(body) + '</div>'
            '<div class="fl-edges" aria-hidden="true">' + edges + '</div></figure>')


FLOW_CSS = """
/* Carrier journey flow (tools/flow_diagram.py) */
.frame.flowf { display: block; padding: clamp(28px, 4.5vw, 56px) clamp(14px, 3.5vw, 44px); }
.flow { position: relative; margin: 0 auto; max-width: 560px; color: var(--on-dark); }
.fl-wires { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
.fl-wires > path, .fl-wires marker path { fill: none; stroke: var(--green); stroke-width: 1.75; stroke-linecap: round; stroke-linejoin: round; }
.fl-wires > path.d { stroke-dasharray: 4 5; }
.fl-edges { position: absolute; inset: 0; pointer-events: none; }
.fl-edges i { position: absolute; left: 0; top: 0; display: none; padding: 2px 6px; border-radius: 4px; background: #101010; font: 600 10px var(--mono); font-style: normal; letter-spacing: .12em; text-transform: uppercase; color: var(--green); white-space: nowrap; }
.fl-edges i.has { display: block; }
.fl-grid { position: relative; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.25fr) minmax(0, 1fr); row-gap: clamp(30px, 4.6vw, 44px); column-gap: clamp(8px, 2vw, 18px); justify-items: center; align-items: center; }
.fl-n { line-height: 1.25; text-align: center; }
.fl-start { width: 9px; height: 9px; border-radius: 50%; background: var(--green); box-shadow: 0 0 0 4px rgba(41, 212, 84, .18); }
.fl-pill { padding: 11px clamp(16px, 3vw, 26px); border: 1.5px solid var(--green); border-radius: 999px; background: linear-gradient(90deg, rgba(41, 212, 84, .26), rgba(41, 212, 84, .04)); box-shadow: 0 0 28px -6px rgba(41, 212, 84, .45); font-weight: 600; font-size: clamp(12px, 1.6vw, 15px); letter-spacing: .04em; text-transform: uppercase; white-space: nowrap; }
.fl-tray { justify-self: stretch; display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; padding: 6px; border-radius: 14px; background: rgba(231, 231, 219, .1); }
.fl-card, .fl-box { border-radius: 10px; background: #F4F4EE; color: #161815; font-weight: 600; }
.fl-card { display: grid; place-items: center; padding: 10px 6px; font-size: clamp(11.5px, 1.5vw, 13.5px); font-weight: 500; }
.fl-box { padding: 10px clamp(12px, 2vw, 18px); font-size: clamp(13px, 1.7vw, 16px); }
.fl-q { padding: 8px 12px; border: 1px dashed rgba(41, 212, 84, .55); border-radius: 8px; font-weight: 600; font-size: clamp(12.5px, 1.6vw, 15px); }
.fl-note { align-self: start; margin-bottom: 44px; padding: 7px 10px; border: 1px solid var(--line-dark); border-radius: 6px; background: #1C1E1A; font-size: clamp(11px, 1.4vw, 13px); font-weight: 500; color: var(--on-dark); }
/* Side steps sit higher than the step their wire runs into, so it curves in from above. */
.fl-n[data-n="review"], .fl-n[data-n="book"] { align-self: end; }
.fl-n[data-n="award"] { align-self: start; margin-bottom: 40px; }
"""

FLOW_JS = """
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  [].forEach.call(document.querySelectorAll('[data-flow]'), function (fig, fi) {
    var svg = fig.querySelector('.fl-wires');
    var nodes = {};
    [].forEach.call(fig.querySelectorAll('[data-n]'), function (n) { nodes[n.dataset.n] = n; });
    var edges = [].map.call(fig.querySelectorAll('[data-e]'), function (lab) {
      var p = lab.dataset.e.split(' '), q = lab.dataset.eNarrow;
      if (lab.textContent) lab.classList.add('has');
      return { a: p[0], sa: p[1], b: p[2], sb: p[3], dashed: p[4] === 'd', lab: lab,
               narrow: q === 'none' ? 'none' : q ? q.split(' ') : null };
    });
    var shown = still, playing = false, lastW = 0;
    var N = { t: [0, -1], b: [0, 1], l: [-1, 0], r: [1, 0] };

    // Position of a node inside the figure, ignoring any transform it is animating through.
    function box(n) {
      var x = 0, y = 0, e = n;
      while (e && e !== fig) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; }
      return { x: x, y: y, w: n.offsetWidth, h: n.offsetHeight };
    }
    function anchor(n, side, gap) {
      var r = box(n), v = N[side];
      return [r.x + r.w / 2 + v[0] * (r.w / 2 + gap), r.y + r.h / 2 + v[1] * (r.h / 2 + gap), v];
    }
    // Wires run straight along the grid and turn on rounded corners, so every arrowhead
    // lands square on its step. Two vertical ends that nearly line up are snapped into one
    // straight run instead of a small jog.
    function route(na, sa, nb, sb) {
      var A = anchor(na, sa, 5), B = anchor(nb, sb, 6), va = A[2][0] === 0, vb = B[2][0] === 0, pts;
      if (va && vb) {
        var ra = box(na);
        if (Math.abs(A[0] - B[0]) < 1 || (B[0] > ra.x + 12 && B[0] < ra.x + ra.w - 12)) A[0] = B[0];
      }
      if (Math.abs(A[0] - B[0]) < 1 || Math.abs(A[1] - B[1]) < 1) pts = [A, B];
      else if (va && !vb) pts = [A, [A[0], B[1]], B];
      else if (!va && vb) pts = [A, [B[0], A[1]], B];
      else if (va) { var my = (A[1] + B[1]) / 2; pts = [A, [A[0], my], [B[0], my], B]; }
      else { var mx = (A[0] + B[0]) / 2; pts = [A, [mx, A[1]], [mx, B[1]], B]; }
      return rounded(pts, 14);
    }
    function rounded(pts, R) {
      var d = 'M' + pts[0][0] + ',' + pts[0][1], last = pts.length - 1;
      for (var i = 1; i < last; i++) {
        var p = pts[i], a = pts[i - 1], b = pts[i + 1];
        var l1 = Math.hypot(p[0] - a[0], p[1] - a[1]), l2 = Math.hypot(b[0] - p[0], b[1] - p[1]);
        var r = Math.max(0, Math.min(R, i === 1 ? l1 : l1 / 2, i === last - 1 ? l2 - 10 : l2 / 2));
        var u1 = [(p[0] - a[0]) / l1, (p[1] - a[1]) / l1], u2 = [(b[0] - p[0]) / l2, (b[1] - p[1]) / l2];
        d += 'L' + (p[0] - u1[0] * r) + ',' + (p[1] - u1[1] * r) +
             'Q' + p[0] + ',' + p[1] + ' ' + (p[0] + u2[0] * r) + ',' + (p[1] + u2[1] * r);
      }
      return d + 'L' + pts[last][0] + ',' + pts[last][1];
    }
    function el(tag, attrs, parent) {
      var e = document.createElementNS(NS, tag);
      for (var k in attrs) e.setAttribute(k, attrs[k]);
      parent.appendChild(e);
      return e;
    }

    function draw() {
      lastW = fig.offsetWidth;
      // Under 560px the figure is one column, where a sideways edge would cut across it.
      var thin = lastW < 560;
      svg.textContent = '';
      var defs = el('defs', {}, svg), mid = 'fl' + fi + '-arrow';
      var mk = el('marker', { id: mid, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 9, markerHeight: 9,
                              orient: 'auto', markerUnits: 'userSpaceOnUse' }, defs);
      el('path', { d: 'M2,1.5 L9,5 L2,8.5' }, mk);
      edges.forEach(function (e, i) {
        var w = thin && e.narrow ? e.narrow : [e.a, e.sa, e.b, e.sb];
        e.off = w === 'none';
        if (e.off) { e.len = 0; e.mask = null; return; }
        var d = route(nodes[w[0]], w[1], nodes[w[2]], w[3]);
        var path = el('path', { d: d, 'class': e.dashed ? 'd' : '', 'marker-end': 'url(#' + mid + ')' }, svg);
        e.len = path.getTotalLength();
        // Each wire draws through a mask, so dashed wires and arrowheads reveal the same way.
        var m = el('mask', { id: 'fl' + fi + 'm' + i, maskUnits: 'userSpaceOnUse' }, defs);
        e.mask = el('path', { d: d, stroke: '#fff', 'stroke-width': 18, fill: 'none', 'stroke-linecap': 'square',
                              'stroke-dasharray': (e.len + 30) + ' ' + (e.len + 60),
                              'stroke-dashoffset': shown || playing ? 0 : e.len + 42 }, m);
        path.setAttribute('mask', 'url(#' + m.id + ')');
        if (e.lab.textContent) {
          var pt = path.getPointAtLength(e.len * (e.sa === 'l' || e.sa === 'r' ? .45 : .5));
          e.lab.style.transform = 'translate(' + pt.x + 'px,' + pt.y + 'px) translate(-50%,-50%)';
        }
      });
    }

    // Journey order: a step appears when the first wire into it arrives.
    function play() {
      playing = true;
      // A node enters when the first edge into it arrives; the first edge's own source
      // has nothing pointing at it yet, so it is the one that starts at zero. In a cycle
      // that matters: every node is some edge's target, the first one only at the end.
      var EDGE = 440, POP = 90, at = {}, ease = 'cubic-bezier(.45, 0, .25, 1)';
      at[edges[0].a] = 0;
      edges.forEach(function (e) {
        var t0 = (at[e.a] || 0) + POP;
        if (e.mask) e.mask.animate([{ strokeDashoffset: e.len + 42 }, { strokeDashoffset: 0 }],
                                   { duration: EDGE, delay: t0, easing: ease, fill: 'both' });
        if (e.lab.textContent) e.lab.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 320, delay: t0 + EDGE * .5, easing: 'ease-out', fill: 'backwards' });
        if (!(e.b in at)) at[e.b] = t0 + EDGE * .8;
        // A node marked data-stagger lets the pieces inside it come in one after another.
        var into = nodes[e.b];
        if (into && into.hasAttribute('data-stagger'))
          [].forEach.call(into.querySelectorAll('[data-n]'), function (c, j) { at[c.dataset.n] = at[e.b] + 80 + j * 90; });
      });
      Object.keys(nodes).forEach(function (id) {
        var n = nodes[id], t = at[id] || 0;
        n.animate([{ opacity: 0, transform: 'translateY(6px) scale(.96)' }, { opacity: 1, transform: 'none' }],
                  { duration: 560, delay: t, easing: 'cubic-bezier(.22, 1.2, .36, 1)', fill: 'backwards' });
        // .fl-in lands with the node, so a node can run an entrance of its own in CSS.
        setTimeout(function () { n.classList.add('fl-in'); }, t);
      });
      fig.classList.add('is-on');
      var end = Math.max.apply(null, Object.keys(at).map(function (k) { return at[k]; })) + 500;
      setTimeout(function () { shown = true; playing = false; }, end);
    }

    draw();
    if (!shown && window.IntersectionObserver) {
      fig.style.visibility = 'hidden';
      var io = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { io.disconnect(); fig.style.visibility = ''; play(); }
      }, { threshold: 0.3 });
      io.observe(fig);
    } else shown = true;
    if (window.ResizeObserver) new ResizeObserver(function () { if (fig.offsetWidth !== lastW) draw(); }).observe(fig);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (!playing) draw(); });
  });
})();
"""

"""The Loadsmart results chart, drawn live instead of shown as a picture.

The original was one panel with two y-axes (product views in K, conversion in %).
Here it is one panel on one scale: both lines are indexed to December, so the axis
reads "times December" and the two growth curves compare directly. The real values
label the line ends and fill the tooltip. The four releases run through the chart as
numbered markers, and a key under the chart names them.

The data lives in the page as a table, which is also what screen readers get, and
the script draws the chart from it. That keeps every label in the HTML, so the
Portuguese build translates the months, titles and release names like any other text.
The numbers are approximate: they are read off the original chart image.

On first view the lines draw left to right and each release marker pops in as the line
passes it. A crosshair snaps to the nearest month on hover, touch or arrow keys and
lists both values. Hovering a release in the key, or its marker, picks it out.
"""

MONTHS = ["Dec", "Jan", "Feb", "Mar", "Apr"]
# (key, title, unit, values by month)
SERIES = [
    ("conv", "Load conversion rate", "%", [3, 6, 12, 20, 19]),
    ("views", "Product views", "K", [2500, 2300, 4000, 9000, 10900]),
]
# The y-axis top, in multiples of December: the biggest multiple, rounded up.
AXIS_MAX = max(-(-max(v) // v[0]) for _, _, _, v in SERIES)
# (position in months from December, name)
RELEASES = [
    (0.13, "Shopkeeper 2.0"),
    (1.08, "Redesign"),
    (1.84, "Pref. Lanes + Emails"),
    (2.35, "App 2.0"),
]


def fmt(unit, v):
    if unit == "%":
        return "%g%%" % v
    return ("%gK" % round(v / 1000, 1)) if v >= 1000 else "%g" % v


def chart_html():
    head = ''.join('<th scope="col" data-key="%s" data-unit="%s">%s</th>' % (k, u, t)
                   for k, t, u, _ in SERIES)
    rows = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (
        m, ''.join('<td data-v="%s">%s</td>' % (s[3][i], fmt(s[2], s[3][i])) for s in SERIES))
        for i, m in enumerate(MONTHS))
    legend = ''.join('<li class="k-%s"><i></i>%s</li>' % (k, t) for k, t, _, _ in SERIES)
    rels = ''.join('<li><button type="button" data-x="%s"><i>%d</i>%s</button></li>' % (x, i + 1, name)
                   for i, (x, name) in enumerate(RELEASES))
    return ('<figure class="lchart" data-lchart data-max="%d">' % AXIS_MAX +
            '<div class="lchart-head"><small>Growth since December</small>'
            '<ul class="lchart-legend">' + legend + '</ul></div>'
            '<div class="lchart-plot" tabindex="0" role="group" '
            'aria-label="Results chart. Use the left and right arrow keys to read each month."></div>'
            '<div class="lchart-tip" role="status" aria-live="polite" hidden></div>'
            '<div class="lchart-key"><small>Releases</small><ol class="lchart-rel">' + rels + '</ol></div>'
            # The 1px clip sits on a wrapper: a table won't shrink below its content, so on the
            # table itself it stayed ~500px wide and let phones pan sideways.
            '<div class="sr-only"><table><caption>Load conversion rate and product views by month, '
            'December to April</caption><thead><tr><th scope="col">Month</th>' + head + '</tr></thead>'
            '<tbody>' + rows + '</tbody></table></div>'
            '</figure>')


CHART_CSS = """
/* Results chart (tools/results_chart.py) */
.sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0; }
.lchart { position: relative; margin: 0; color: var(--on-dark); }
.lchart-plot { position: relative; outline: none; border-radius: 6px; }
.lchart-plot:focus-visible { box-shadow: 0 0 0 2px var(--dark), 0 0 0 4px var(--on-dark); }
.lchart svg { display: block; overflow: visible; touch-action: pan-y; -webkit-user-select: none; user-select: none; }
.lchart-head { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 8px 20px; margin-bottom: 6px; }
.lchart-head small { font: 500 11px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--on-dark-mute); }
.lchart-legend { display: flex; flex-wrap: wrap; gap: 6px 18px; margin: 0; padding: 0; list-style: none; font-size: 13px; color: var(--on-dark); }
.lchart-legend li { display: inline-flex; align-items: center; gap: 8px; }
.lchart-legend i { width: 16px; height: 2px; border-radius: 2px; }
.lchart-legend .k-conv i { background: var(--on-dark); }
.lchart-legend .k-views i { background: var(--green); }
.lchart .lc-one { stroke: rgba(231, 231, 219, .2); stroke-dasharray: 3 3; }
.lchart .lc-grid { stroke: rgba(231, 231, 219, .08); }
.lchart .lc-base { stroke: rgba(231, 231, 219, .24); }
.lchart .lc-tick, .lchart .lc-month { font: 500 11px var(--mono); fill: var(--on-dark-mute); }
.lchart .lc-month { letter-spacing: .1em; text-transform: uppercase; }
.lchart .lc-line { fill: none; stroke-width: 2; stroke-linejoin: round; stroke-linecap: round; }
.lchart .s-conv { stroke: var(--on-dark); }
.lchart .s-views { stroke: var(--green); }
.lchart .lc-dot { stroke: var(--dark); stroke-width: 2; }
.lchart .d-conv { fill: var(--on-dark); }
.lchart .d-views { fill: var(--green); }
.lchart .lc-head { transition: opacity .3s; }
.lchart .lc-end { opacity: 0; transition: opacity .5s .1s; }
.lchart.is-drawn .lc-end { opacity: 1; }
.lchart .lc-end text { font-weight: 600; font-size: 13px; fill: var(--on-dark); }
/* Release markers: a dashed rule through the plot and a numbered badge above them. */
.lchart .lc-rel { opacity: 0; transition: opacity .35s; }
.lchart .lc-rel.on { opacity: 1; }
.lchart .lc-rel line { stroke: rgba(231, 231, 219, .3); stroke-dasharray: 2 4; transition: stroke .2s; }
.lchart .lc-rel .bdg { transform: scale(0); transform-box: fill-box; transform-origin: center; transition: transform .5s cubic-bezier(.34, 1.56, .64, 1); }
.lchart .lc-rel.on .bdg { transform: none; }
.lchart .lc-rel .bdg circle { fill: var(--dark); stroke: var(--green); stroke-width: 1.5; transition: fill .2s; }
.lchart .lc-rel text { font: 600 10px var(--mono); fill: var(--on-dark); text-anchor: middle; dominant-baseline: central; transition: fill .2s; }
.lchart.is-rel .lc-rel.on:not(.hot) { opacity: .3; }
.lchart .lc-rel.hot line { stroke: var(--green); stroke-dasharray: none; }
.lchart .lc-rel.hot .bdg circle { fill: var(--green); }
.lchart .lc-rel.hot text { fill: var(--dark); }
.lchart .lc-cross { opacity: 0; transition: opacity .15s; pointer-events: none; }
.lchart .lc-cross line { stroke: rgba(231, 231, 219, .45); }
/* Tooltip: the values lead, each keyed by a short stroke of its line's colour. */
.lchart-tip { position: absolute; z-index: 2; top: 0; left: 0; min-width: 200px; padding: 10px 12px 11px; border: 1px solid var(--line-dark); border-radius: 8px; background: #22251F; box-shadow: 0 14px 30px -12px rgba(0, 0, 0, .6); pointer-events: none; transition: transform .18s cubic-bezier(.22, 1, .36, 1); }
.lchart-tip[hidden] { display: none; }
.lchart-tip .tm { display: block; margin-bottom: 8px; font: 500 11px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--on-dark-mute); }
.lchart-tip .tr { display: grid; grid-template-columns: 14px auto 1fr auto; align-items: baseline; gap: 8px; }
.lchart-tip .tr + .tr { margin-top: 4px; }
.lchart-tip .tk { align-self: center; height: 2px; border-radius: 2px; }
.lchart-tip .tv { font-weight: 600; font-size: 16px; color: var(--on-dark); font-variant-numeric: tabular-nums; }
.lchart-tip .tn { font-size: 12px; color: var(--on-dark-mute); }
.lchart-tip .tx { margin-left: 6px; font: 500 11px var(--mono); color: var(--on-dark-mute); font-variant-numeric: tabular-nums; }
/* The key: one button per release, numbered like its marker. */
/* The key: one pill per release, numbered like its marker, in a single row under its label.
   The pills size off the key's width (down to 11px text), so the row holds in a narrow
   column; on phones they wrap. */
.lchart-key { margin-top: 18px; container-type: inline-size; }
.lchart-key small { display: block; margin-bottom: 10px; font: 500 11px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--on-dark-mute); }
.lchart-rel { display: flex; flex-wrap: wrap; gap: 6px; margin: 0; padding: 0; list-style: none; }
.lchart-rel button { display: inline-flex; align-items: center; gap: .6em; padding: .38em .9em .38em .38em; border: 1px solid var(--line-dark); border-radius: 999px; background: none; color: var(--on-dark); font: inherit; font-size: 13px; font-size: clamp(11px, 2.45cqi, 13px); line-height: 1.2; white-space: nowrap; cursor: pointer; transition: border-color .2s, background-color .2s; }
.lchart-rel button i { display: grid; place-items: center; width: 2em; height: 2em; border: 1.5px solid var(--green); border-radius: 50%; font: 600 .77em var(--mono); font-style: normal; transition: background-color .2s, color .2s; }
.lchart-rel button:hover, .lchart-rel button.hot { border-color: var(--green); }
.lchart-rel button.hot i { background: var(--green); color: var(--dark); }
.lchart-rel button:focus-visible { outline: 2px solid var(--on-dark); outline-offset: 2px; }
@container (max-width: 420px) { .lchart-rel button { font-size: 12.5px; } }
"""

CHART_JS = """
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  [].forEach.call(document.querySelectorAll('[data-lchart]'), function (fig, fi) {
    var nf = new Intl.NumberFormat(document.documentElement.lang || 'en', { maximumFractionDigits: 1 });
    var table = fig.querySelector('table');
    var series = [].slice.call(table.querySelectorAll('thead th')).slice(1).map(function (th) {
      return { key: th.dataset.key, name: th.textContent, unit: th.dataset.unit, values: [] };
    });
    var months = [];
    [].forEach.call(table.querySelectorAll('tbody tr'), function (tr) {
      months.push(tr.querySelector('th').textContent);
      [].forEach.call(tr.querySelectorAll('td'), function (td, j) { series[j].values.push(+td.dataset.v); });
    });
    // Each line is drawn as a multiple of its December value, so both share one axis.
    series.forEach(function (s) { s.idx = s.values.map(function (v) { return v / s.values[0]; }); });
    var MAX = +fig.dataset.max;
    var buttons = [].slice.call(fig.querySelectorAll('.lchart-rel button'));
    var rels = buttons.map(function (b) { return +b.dataset.x; });
    var plot = fig.querySelector('.lchart-plot'), tip = fig.querySelector('.lchart-tip');
    var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var drawn = still, playing = false, active = -1, hotRel = -1, g = null, lastW = 0, n = months.length;

    function fmt(s, v) {
      if (s.unit === '%') return nf.format(v) + '%';
      return v >= 1000 ? nf.format(v / 1000) + 'K' : nf.format(v);
    }
    function times(v) { return nf.format(Math.round(v * 10) / 10) + '\u00d7'; }
    function el(tag, attrs, parent) {
      var e = document.createElementNS(NS, tag);
      for (var k in attrs) e.setAttribute(k, attrs[k]);
      if (parent) parent.appendChild(e);
      return e;
    }
    function text(parent, attrs, s) { var t = el('text', attrs, parent); t.textContent = s; return t; }

    function render() {
      var W = plot.clientWidth;
      if (!W) return;
      lastW = W;
      var L = 40, R = 58, TOP = 40, XL = 30;
      var PH = Math.round(Math.max(220, Math.min(320, W * 0.4)));
      var H = TOP + PH + XL, pw = W - L - R, first = TOP, last = TOP + PH;
      function X(i) { return L + pw * i / (n - 1); }
      function Y(v) { return last - PH * v / MAX; }
      plot.textContent = '';
      var svg = el('svg', { width: W, height: H, viewBox: '0 0 ' + W + ' ' + H, 'aria-hidden': 'true' }, plot);
      var defs = el('defs', {}, svg), cid = 'lc' + fi + '-clip';
      var clipRect = el('rect', { x: 0, y: 0, width: drawn ? W : 0, height: H }, el('clipPath', { id: cid }, defs));
      for (var i = 0; i < n; i++) el('line', { x1: X(i), x2: X(i), y1: first, y2: last, 'class': 'lc-grid' }, svg);
      for (var v = 0; v <= MAX; v++) {
        el('line', { x1: L, x2: W - R, y1: Y(v), y2: Y(v), 'class': v === 0 ? 'lc-base' : v === 1 ? 'lc-one' : 'lc-grid' }, svg);
        if (v) text(svg, { x: L - 10, y: Y(v) + 4, 'text-anchor': 'end', 'class': 'lc-tick' }, times(v));
      }
      // Views first, so the conversion line sits on top where they cross.
      var ends = [];
      series.slice().reverse().forEach(function (s, j) {
        var grad = el('linearGradient', { id: cid + s.key, x1: 0, x2: 0, y1: 0, y2: 1 }, defs);
        var col = s.key === 'views' ? 'var(--green)' : 'var(--on-dark)';
        el('stop', { offset: 0, 'stop-color': col, 'stop-opacity': s.key === 'views' ? .18 : .07 }, grad);
        el('stop', { offset: 1, 'stop-color': col, 'stop-opacity': 0 }, grad);
        var pts = s.idx.map(function (v, i) { return X(i) + ',' + Y(v); });
        el('path', { d: 'M' + X(0) + ',' + last + 'L' + pts.join('L') + 'L' + X(n - 1) + ',' + last + 'Z',
                     fill: 'url(#' + cid + s.key + ')', 'clip-path': 'url(#' + cid + ')' }, svg);
        el('path', { d: 'M' + pts.join('L'), 'class': 'lc-line s-' + s.key, 'clip-path': 'url(#' + cid + ')' }, svg);
        ends.push(s);
      });
      // The last real value, labelled at the end of its line, nudged apart if they get close.
      var ly = ends.map(function (s) { return Y(s.idx[n - 1]); });
      if (Math.abs(ly[0] - ly[1]) < 18) {
        var mid = (ly[0] + ly[1]) / 2, up = ly[0] < ly[1] ? 0 : 1;
        ly[up] = mid - 9; ly[1 - up] = mid + 9;
      }
      ends.forEach(function (s, j) {
        var end = el('g', { 'class': 'lc-end' }, svg);
        el('circle', { cx: X(n - 1), cy: Y(s.idx[n - 1]), r: 4.5, 'class': 'lc-dot d-' + s.key }, end);
        text(end, { x: X(n - 1) + 10, y: ly[j] + 4.5 }, fmt(s, s.values[n - 1]));
      });
      series.forEach(function (s) { s.Y = function (k) { return Y(s.idx[k]); }; });
      months.forEach(function (m, i) {
        text(svg, { x: X(i), y: H - 8, 'text-anchor': 'middle', 'class': 'lc-month' }, m);
      });
      var marks = rels.map(function (x, k) {
        var gx = L + pw * x / (n - 1), m = el('g', { 'class': 'lc-rel' + (drawn ? ' on' : '') }, svg);
        el('line', { x1: gx, x2: gx, y1: TOP - 6, y2: last }, m);
        var b = el('g', { 'class': 'bdg' }, m);
        el('circle', { cx: gx, cy: TOP - 16, r: 9 }, b);
        text(b, { x: gx, y: TOP - 16 }, String(k + 1));
        var hit = el('circle', { cx: gx, cy: TOP - 16, r: 15, fill: 'transparent' }, m);
        hit.addEventListener('pointerenter', function () { setRel(k); });
        hit.addEventListener('pointerleave', function () { setRel(-1); });
        return { g: m, x: gx };
      });
      var cross = el('g', { 'class': 'lc-cross' }, svg);
      var cline = el('line', { y1: first, y2: last }, cross);
      var dots = series.map(function (s) { return el('circle', { r: 5, 'class': 'lc-dot d-' + s.key }, cross); });
      var heads = series.map(function (s) {
        return el('circle', { r: 4.5, 'class': 'lc-dot lc-head d-' + s.key, opacity: playing ? 1 : 0, cx: -20, cy: -20 }, svg);
      });
      var hitArea = el('rect', { x: L - 12, y: first - 10, width: pw + 24, height: last - first + 20, fill: 'transparent' }, svg);
      function pick(e) {
        var r = svg.getBoundingClientRect();
        show(Math.max(0, Math.min(n - 1, Math.round((e.clientX - r.left - L) / pw * (n - 1)))));
      }
      hitArea.addEventListener('pointermove', pick);
      hitArea.addEventListener('pointerdown', pick);
      hitArea.addEventListener('pointerleave', function () { if (document.activeElement !== plot) show(-1); });
      g = { W: W, L: L, pw: pw, X: X, top: first, clipRect: clipRect, marks: marks, cross: cross,
            cline: cline, dots: dots, heads: heads };
      setRel(hotRel);
      show(active);
    }

    function show(i) {
      active = i;
      if (!g) return;
      if (i < 0 || !drawn) { g.cross.style.opacity = 0; tip.hidden = true; return; }
      var x = g.X(i);
      g.cline.setAttribute('x1', x); g.cline.setAttribute('x2', x);
      series.forEach(function (s, j) { g.dots[j].setAttribute('cx', x); g.dots[j].setAttribute('cy', s.Y(i)); });
      g.cross.style.opacity = 1;
      tip.textContent = '';
      var m = document.createElement('span'); m.className = 'tm'; m.textContent = months[i]; tip.appendChild(m);
      series.forEach(function (s) {
        var row = document.createElement('span'); row.className = 'tr';
        var k = document.createElement('i'); k.className = 'tk';
        k.style.background = s.key === 'views' ? 'var(--green)' : 'var(--on-dark)';
        var v = document.createElement('b'); v.className = 'tv'; v.textContent = fmt(s, s.values[i]);
        var nm = document.createElement('span'); nm.className = 'tn'; nm.textContent = s.name;
        var x2 = document.createElement('span'); x2.className = 'tx'; x2.textContent = times(s.idx[i]);
        row.appendChild(k); row.appendChild(v); row.appendChild(nm); row.appendChild(x2); tip.appendChild(row);
      });
      tip.hidden = false;
      var tw = tip.offsetWidth, left = x + 16;
      if (left + tw > g.W) left = x - 16 - tw;
      tip.style.transform = 'translate(' + Math.max(0, left) + 'px,' + (g.top + 6) + 'px)';
    }

    function setRel(k) {
      hotRel = k;
      fig.classList.toggle('is-rel', k >= 0);
      buttons.forEach(function (b, j) { b.classList.toggle('hot', j === k); });
      if (g) g.marks.forEach(function (m, j) { m.g.classList.toggle('hot', j === k); });
    }
    buttons.forEach(function (b, k) {
      ['pointerenter', 'focus'].forEach(function (t) { b.addEventListener(t, function () { setRel(k); }); });
      ['pointerleave', 'blur'].forEach(function (t) { b.addEventListener(t, function () { setRel(-1); }); });
      b.addEventListener('click', function () { setRel(hotRel === k ? -1 : k); });
    });

    plot.addEventListener('focus', function () { if (active < 0) show(0); });
    plot.addEventListener('blur', function () { show(-1); });
    plot.addEventListener('keydown', function (e) {
      var d = { ArrowLeft: -1, ArrowRight: 1, Home: -n, End: n }[e.key];
      if (d) { e.preventDefault(); show(Math.max(0, Math.min(n - 1, (active < 0 ? 0 : active) + d))); }
      else if (e.key === 'Escape') show(-1);
    });

    // The draw: both lines and their fills reveal left to right, a dot riding each line's
    // tip, and each release marker pops in as the reveal passes it.
    function play() {
      var t0 = performance.now(), D = 1800;
      playing = true;
      g.heads.forEach(function (h) { h.setAttribute('opacity', 1); });
      function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
      function frame(now) {
        var t = Math.min(1, (now - t0) / D), xNow = g.L + g.pw * ease(t);
        g.clipRect.setAttribute('width', xNow);
        var f = Math.max(0, Math.min(n - 1, (xNow - g.L) / g.pw * (n - 1))), i = Math.min(n - 2, Math.floor(f));
        series.forEach(function (s, j) {
          g.heads[j].setAttribute('cx', xNow); g.heads[j].setAttribute('cy', s.Y(i) + (s.Y(i + 1) - s.Y(i)) * (f - i));
        });
        g.marks.forEach(function (m) { if (xNow >= m.x) m.g.classList.add('on'); });
        if (t < 1) requestAnimationFrame(frame);
        else {
          drawn = true; playing = false;
          fig.classList.add('is-drawn');
          g.heads.forEach(function (h) { h.setAttribute('opacity', 0); });
          show(active);
        }
      }
      requestAnimationFrame(frame);
    }

    render();
    if (drawn) fig.classList.add('is-drawn');
    else if (window.IntersectionObserver) {
      var io = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { io.disconnect(); play(); }
      }, { threshold: 0.35 });
      io.observe(plot);
    } else { drawn = true; render(); fig.classList.add('is-drawn'); }
    if (window.ResizeObserver) new ResizeObserver(function () { if (plot.clientWidth !== lastW) render(); }).observe(plot);
  });
})();
"""

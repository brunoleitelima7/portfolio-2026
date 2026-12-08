"""The editorial footer: the milk carton that signs it off, and how the footer comes in.

`add_footer_motion(html)` runs on every editorial page from `write()`. It wraps the label,
heading and email button in `.ft-hero`, puts the carton at the right end of the last row
(across from the copyright line), adds a rule that can draw across the top of the columns,
and appends the CSS and script below.

The entrance follows the scroll position instead of playing once. As the footer comes up,
the heading's words light up one by one, the email button rises, the rule draws across,
the columns fade in near the end, and the carton rises and straightens over the last
stretch, landing as the page bottoms out. Scrolling back runs it in reverse. Every part
eases on a sine curve. With reduced motion the footer is simply shown.
"""
import re

FOOTER_CSS = """<style id="footer-motion">
.ft .fine { display: flex; align-items: flex-end; justify-content: space-between; gap: 24px; }
.ft-carton { flex: none; width: clamp(48px, 7vw, 92px); aspect-ratio: 24 / 28;
  background: var(--on-dark); -webkit-mask: url(LOGO) center / contain no-repeat; mask: url(LOGO) center / contain no-repeat;
  transform-origin: 50% 80%; transition: scale .45s cubic-bezier(.45, 0, .55, 1); }
.ft-carton:hover { scale: 1.12; animation: carton-shake 1.5s cubic-bezier(.36, .07, .19, .97) infinite; }
.ft .cols { position: relative; border-top-color: transparent; }
.ft-rule { position: absolute; left: 0; right: 0; top: -1px; height: 1px; background: var(--line-dark); transform-origin: 0 50%; }
.ft h2 .w { display: inline-block; }
@media (prefers-reduced-motion: reduce) { .ft-carton:hover { animation: none; } }
</style>"""

FOOTER_JS = """<script id="footer-motion-js">
(function () {
  var ft = document.querySelector('footer.ft');
  if (!ft || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var label = ft.querySelector('.ft-hero .label'), h2 = ft.querySelector('.ft-hero h2'),
      btn = ft.querySelector('.ft-hero .btn'), carton = ft.querySelector('.ft-carton'),
      rule = ft.querySelector('.ft-rule'), copy = ft.querySelector('.ft-copy'),
      rows = [].slice.call(ft.querySelectorAll('.cols > div')).concat(copy);

  // Every word of the heading in its own span, so each can light up on its own. The <em>
  // stays, so the grey half keeps its colour.
  var words = [];
  (function split(node) {
    [].slice.call(node.childNodes).forEach(function (n) {
      if (n.nodeType === 1) return split(n);
      if (n.nodeType !== 3 || !n.textContent.trim()) return;
      var frag = document.createDocumentFragment();
      n.textContent.split(/(\\s+)/).forEach(function (part) {
        if (!part) return;
        if (/^\\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
        var w = document.createElement('span');
        w.className = 'w'; w.textContent = part; frag.appendChild(w); words.push(w);
      });
      n.parentNode.replaceChild(frag, n);
    });
  })(h2);

  function sine(k) { return (1 - Math.cos(Math.PI * k)) / 2; }
  function clamp(v) { return Math.max(0, Math.min(1, v)); }

  function frame() {
    var r = ft.getBoundingClientRect(), vh = innerHeight;
    // 0 when the footer's top meets the bottom of the window; 1 when it reaches 25% from the
    // top, or when the page bottoms out, if that comes first.
    var end = Math.max(vh * .25, vh - ft.offsetHeight);
    var p = clamp((vh - r.top) / (vh - end - 1));
    words.forEach(function (w, i) {
      var k = sine(clamp(p * (words.length + 2) - i - 1));
      w.style.opacity = .12 + .88 * k;
      w.style.transform = 'translateY(' + ((1 - k) * .12) + 'em)';
    });
    label.style.opacity = sine(clamp(p * 4));
    var b = sine(clamp(p * 3 - 1.6));
    btn.style.opacity = b;
    btn.style.transform = 'translateY(' + (1 - b) * 16 + 'px)';
    rule.style.transform = 'scaleX(' + sine(p) + ')';
    rows.forEach(function (el, i) {
      var k = sine(clamp((p - .62 - i * .04) / .2));
      el.style.opacity = k;
      el.style.transform = 'translateY(' + (1 - k) * 14 + 'px)';
    });
    // The carton comes last: it rises and straightens over the final stretch of the scroll.
    var c = sine(clamp((p - .78) / .22));
    carton.style.opacity = c;
    carton.style.transform = 'translateY(' + (1 - c) * 50 + '%) rotate(' + (1 - c) * -24 + 'deg)';
  }
  var queued = false;
  addEventListener('scroll', function () {
    if (!queued) { queued = true; requestAnimationFrame(function () { queued = false; frame(); }); }
  }, { passive: true });
  addEventListener('resize', frame);
  frame();
})();
</script>"""

HERO_RE = re.compile(r'(<footer class="dark ft"><div class="wrap">)(.*?)(<div class="cols">)', re.S)
FINE_RE = re.compile(r'<div class="fine">(.*?)</div>(?=</div></footer>)', re.S)


def add_footer_motion(html, logo):
    html, n = HERO_RE.subn(lambda m: m.group(1) + '<div class="ft-hero">' + m.group(2) + '</div>' +
                           m.group(3) + '<i class="ft-rule" aria-hidden="true"></i>', html, count=1)
    html, k = FINE_RE.subn(lambda m: '<div class="fine"><span class="ft-copy">' + m.group(1) + '</span>'
                           '<i class="ft-carton" aria-hidden="true"></i></div>', html, count=1)
    if n != 1 or k != 1:
        raise SystemExit("footer: markup not as expected")
    return (html.replace("</head>", FOOTER_CSS.replace("LOGO", logo) + "</head>", 1)
                .replace("</body>", FOOTER_JS + "</body>", 1))

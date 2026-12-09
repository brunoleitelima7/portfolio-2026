"""The two Sift testing diagrams, built in the page instead of shown as pictures.

The cards, pills and chips are plain HTML on a two-column grid, so the text stays
sharp at any width and the Portuguese build translates it like any other copy.
Wires, entrance and redraw-on-resize all come from tools/flow_diagram.py, whose
engine is generic: it reads [data-flow] figures, [data-n] nodes and [data-e] edges.

On first view the cycle builds itself in order, research through iteration, each
wire drawing from its source and the card it points to popping in as the wire
arrives. A card's chips then land one after another. With reduced motion the whole
thing is shown at once.

The DOM order is the phone order, top to bottom, and the grid placement is desktop
only: under 760px the grid becomes a flex column, which ignores it. The edges that
run sideways on a wide screen carry a second anchor pair for that column.

Changed from the original image, where the labels were squeezed to fit their chips:
"Beta T. Sessions" is now "Beta test sessions", "Heatmap A." is "Heatmap analysis",
and "Quant. Metrics Analysis" is "Quantitative metrics analysis". Capitalization
follows the page rather than the artwork. The image drew a braid of five lines
through "Multiple versions"; here the pill is stacked instead.
"""

# (id, kind, text, desktop grid row, desktop grid column)
NODES = [
    ("start", "dot", "", 1, "1"),
    ("research", "pill", "Research", 2, "1"),
    ("design", "card", "Design phase", 3, "1"),
    ("versions", "pill stack", "Multiple versions", 4, "1"),
    ("rollout", "card", "Rollout", 5, "1"),
    ("validation", "card", "Continuous validation", 4, "2"),
    ("iteration", "pill", "Iteration phase", 3, "2"),
]
CHIPS = {
    "design": ["Set feature goals", "Prototype", "Iteration", "Feature packaging",
               "Define key metrics"],
    "rollout": ["Partial release", "Feature flags", "Subsets", "Feature dashboards",
                "Combined A/B/C tests"],
    "validation": ["User interviews", "Beta test sessions", "Data-driven insights",
                   "Heatmap analysis", "Quantitative metrics analysis"],
}
# (from, side, to, side, dashed, anchors to use in one column instead, or "none").
# Listed in cycle order: the entrance follows it. Stacked, every step sits under the
# one before it, so the three sideways edges run straight down instead, and the long
# return into the design phase sits the narrow layout out rather than cut across it.
EDGES = [
    ("start", "b", "research", "t", True, ""),
    ("research", "b", "design", "t", False, ""),
    ("design", "b", "versions", "t", False, ""),
    ("versions", "b", "rollout", "t", False, ""),
    ("rollout", "r", "validation", "b", False, "rollout b validation t"),
    ("validation", "t", "iteration", "b", False, "validation b iteration t"),
    ("iteration", "l", "design", "r", False, "none"),
]

# Three line icons in the artwork's style: a spark for design, a cube for rollout,
# a loop for validation. Drawn here rather than taken from the site's Material set,
# which has no cube or loop.
_ICONS = {
    "design": '<path d="M12 2.6 13.9 9 20.4 11 13.9 13 12 19.4 10.1 13 3.6 11 10.1 9Z"/>'
              '<path d="M18.6 16.4 19.4 19 22 19.8 19.4 20.6 18.6 23.2 17.8 20.6 15.2 19.8'
              ' 17.8 19Z" opacity=".55"/>',
    "rollout": '<path d="M12 2.9 20.6 7.6V16.4L12 21.1 3.4 16.4V7.6Z" fill="none" '
               'stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>'
               '<path d="M12 12 20.6 7.6M12 12 3.4 7.6M12 12V21.1" fill="none" '
               'stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
    "validation": '<path d="M4.6 10.4A7.6 7.6 0 0 1 18 7.6" fill="none" stroke="currentColor" '
                  'stroke-width="1.8" stroke-linecap="round"/>'
                  '<path d="M19.4 13.6A7.6 7.6 0 0 1 6 16.4" fill="none" stroke="currentColor" '
                  'stroke-width="1.8" stroke-linecap="round"/>'
                  '<path d="M18.6 3.6 18.6 8.2 14 8.2Z"/><path d="M5.4 20.4 5.4 15.8 10 15.8Z"/>',
}


def _icon(nid):
    return ('<span class="cy-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" '
            'height="22" fill="currentColor">%s</svg></span>' % _ICONS[nid])


def cycle_html(alt):
    body = []
    for nid, kind, text, row, col in NODES:
        at = ' data-n="%s" style="grid-row:%d;grid-column:%s"' % (nid, row, col)
        if kind == "card":
            chips = ''.join('<span class="cy-chip" data-n="%s-%d">%s</span>' % (nid, i, c)
                            for i, c in enumerate(CHIPS[nid]))
            body.append('<div class="cy-n cy-card" data-stagger%s>'
                        '<div class="cy-head"><h4>%s</h4>%s</div>'
                        '<div class="cy-chips">%s</div></div>' % (at, text, _icon(nid), chips))
        elif kind == "dot":
            body.append('<div class="cy-n cy-dot"%s></div>' % at)
        else:
            cls = "cy-pill stack" if "stack" in kind else "cy-pill"
            body.append('<div class="cy-n %s"%s><span>%s</span></div>' % (cls, at, text))
    edges = ''.join('<i data-e="%s %s %s %s%s"%s></i>'
                    % (a, sa, b, sb, " d" if d else "",
                       ' data-e-narrow="%s"' % nar if nar else "")
                    for a, sa, b, sb, d, nar in EDGES)
    return ('<figure class="cyc" data-flow role="img" aria-label="%s">' % alt +
            '<svg class="fl-wires" aria-hidden="true"></svg>'
            '<div class="cy-grid" aria-hidden="true">' + ''.join(body) + '</div>'
            '<div class="fl-edges" aria-hidden="true">' + edges + '</div></figure>')


CYCLE_CSS = """
/* Sift validation cycle (tools/cycle_diagram.py), drawn by the flow_diagram engine */
.frame.cycf { display: block; padding: clamp(26px, 4vw, 54px) clamp(14px, 3vw, 40px); }
.cyc { position: relative; margin: 0 auto; max-width: 720px; }
.cyc .fl-wires { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
.cyc .fl-wires > path { fill: none; stroke: #3FA2F0; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.cyc .fl-wires > path.d { stroke-dasharray: 4 6; }
.cyc .fl-edges { position: absolute; inset: 0; pointer-events: none; }
.cyc .fl-edges i { display: none; }
.cy-grid { position: relative; display: grid; grid-template-columns: minmax(0, 1.08fr) minmax(0, 1fr); row-gap: clamp(26px, 3.6vw, 44px); column-gap: clamp(16px, 3vw, 40px); justify-items: center; align-items: center; }
.cy-n { line-height: 1.3; }
.cy-dot { width: 9px; height: 9px; border-radius: 50%; background: #3FA2F0; box-shadow: 0 0 0 4px rgba(63, 162, 240, .18); }

.cy-pill { position: relative; padding: 11px clamp(16px, 2.4vw, 26px); border: 1.5px solid #3C5BD6; border-radius: 999px; background: linear-gradient(180deg, #16204A, #0B1020); box-shadow: 0 0 0 4px #0E1326, 0 14px 26px -14px rgba(11, 16, 32, .8); color: #FFF; }
.cy-pill > span { position: relative; z-index: 1; display: block; font-weight: 600; font-size: clamp(11px, 1.35vw, 13px); letter-spacing: .1em; text-transform: uppercase; white-space: nowrap; }
/* The image ran a braid of five lines past this step; a stack says the same thing. */
.cy-pill.stack::before, .cy-pill.stack::after { content: ''; position: absolute; inset: 0; border: 1.5px solid rgba(60, 91, 214, .55); border-radius: 999px; }
.cy-pill.stack::before { transform: translateY(-7px) scaleX(.9); }
.cy-pill.stack::after { transform: translateY(7px) scaleX(.9); }

.cy-card { justify-self: stretch; border-radius: 16px; background: #FFF; box-shadow: 0 1px 0 rgba(22, 24, 21, .07), 0 18px 40px -26px rgba(16, 24, 64, .5); }
.cy-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: clamp(14px, 1.8vw, 20px) clamp(14px, 1.8vw, 20px) clamp(12px, 1.5vw, 16px); border-bottom: 1px solid rgba(22, 24, 21, .08); }
.cy-head h4 { margin: 0; font-weight: 700; font-size: clamp(16px, 2.1vw, 24px); letter-spacing: -.01em; color: #15205A; }
.cy-ico { display: grid; place-items: center; width: clamp(32px, 3.4vw, 42px); height: clamp(32px, 3.4vw, 42px); flex: none; border-radius: 10px; background: #E8ECFD; color: #3B82E8; }
.cy-chips { display: flex; flex-wrap: wrap; gap: 7px; padding: clamp(12px, 1.6vw, 18px) clamp(14px, 1.8vw, 20px); }
.cy-chip { padding: 6px 11px; border: 1px solid #B9C8F7; border-radius: 8px; background: #E8ECFD; font-size: clamp(11.5px, 1.3vw, 14px); color: #1B2559; }

@media (max-width: 760px) {
  /* Flex ignores the desktop grid placement, so the phone order is the DOM order. */
  .cy-grid { display: flex; flex-direction: column; align-items: center; }
  .cy-card { align-self: stretch; }
}
"""


# --------------------------------------------------------------------------
# The design and rollout loop, the second diagram in the same section. Same
# engine, the artwork's own look: a cyan name above a solid blue card.
# --------------------------------------------------------------------------

# (id, name, bullets, desktop grid row, desktop grid column). DOM order is the
# phone order and the loop order: design, rollout, then validation.
LOOP_NODES = [
    ("design", "Design", ["Ideation", "Iteration", "Prototyping", "Refinement"], 1, "1"),
    ("rollout", "Rollout", ["Partial release", "Feature flags", "User subsets",
                            "Incremental deployment"], 3, "1"),
    ("validation", "Continuous validation",
     ["User interviews and feedback sessions", "Heatmap analysis", "Usage metrics and KPIs",
      "Behavioral insights", "Data-driven iteration"], 2, "2"),
]
# The image also drew a long dashed sweep down the right, arrowed into the top of
# Design and the bottom of Rollout. The solid return below already closes the loop,
# so it is left out rather than drawn twice.
LOOP_EDGES = [
    ("design", "b", "rollout", "t", False, ""),
    ("rollout", "r", "validation", "b", False, "rollout b validation t"),
    ("validation", "t", "design", "r", False, "none"),
]


def loop_html(alt):
    """Same card as the cycle above, so the two diagrams read as one set."""
    body = []
    for nid, name, items, row, col in LOOP_NODES:
        chips = ''.join('<span class="cy-chip" data-n="%s-%d">%s</span>' % (nid, i, t)
                        for i, t in enumerate(items))
        body.append('<div class="cy-card lp-n" data-n="%s" data-stagger '
                    'style="grid-row:%d;grid-column:%s">'
                    '<div class="cy-head"><h4>%s</h4>%s</div>'
                    '<div class="cy-chips">%s</div></div>'
                    % (nid, row, col, name, _icon(nid), chips))
    edges = ''.join('<i data-e="%s %s %s %s%s"%s></i>'
                    % (a, sa, b, sb, " d" if d else "",
                       ' data-e-narrow="%s"' % nar if nar else "")
                    for a, sa, b, sb, d, nar in LOOP_EDGES)
    return ('<figure class="lp" data-flow role="img" aria-label="%s">' % alt +
            '<svg class="fl-wires" aria-hidden="true"></svg>'
            '<div class="lp-grid" aria-hidden="true">' + ''.join(body) + '</div>'
            '<div class="fl-edges" aria-hidden="true">' + edges + '</div></figure>')


CYCLE_CSS += """
/* Sift design and rollout loop (tools/cycle_diagram.py): the cycle's cards, laid out
   as a two-column loop on the same pale stage. */
.frame.loopf { display: block; margin-top: clamp(36px, 4.5vw, 60px); padding: clamp(26px, 4vw, 54px) clamp(14px, 3vw, 40px); }
.lp { position: relative; margin: 0 auto; max-width: 820px; }
.lp .fl-wires { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
.lp .fl-wires > path { fill: none; stroke: #3FA2F0; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.lp .fl-wires > path.d { stroke-dasharray: 4 6; }
.lp .fl-edges { position: absolute; inset: 0; pointer-events: none; }
.lp .fl-edges i { display: none; }
.lp-grid { position: relative; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); row-gap: clamp(34px, 4.4vw, 58px); column-gap: clamp(18px, 3.4vw, 48px); align-items: center; }
.lp-n { justify-self: stretch; }

@media (max-width: 760px) {
  /* Flex ignores the desktop grid placement, so the phone order is the DOM order. */
  .lp-grid { display: flex; flex-direction: column; }
}
"""

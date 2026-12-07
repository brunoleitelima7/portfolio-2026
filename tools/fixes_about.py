#!/usr/bin/env python3
"""Copy and alt-text edits for the About page (/sobre).

Applied by mirror.py after it rewrites the page from Webflow. Every pair below
is an exact old/new string, so this file is also the list of changes to port
back into Webflow by hand.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixes_common

COPY = [
    # The footer is shared across every page and carries both typos.
    ('class="lynx-link-footer-large-white">SIft</a>',
     'class="lynx-link-footer-large-white">Sift</a>'),
    ('class="lynx-link-footer-large-white">Dribble</a>',
     'class="lynx-link-footer-large-white">Dribbble</a>'),
]

ALT = [
    ("bruno-logo.svg", "Bruno Leite"),
    ("webclip.png", "Bruno Leite"),
]


def main(page=None):
    page = page or os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sobre/index.html")
    fixes_common.apply(page, COPY, ALT, "about")


if __name__ == "__main__":
    main()

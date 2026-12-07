#!/usr/bin/env python3
"""Copy and alt-text edits for the Loadsmart case study.

Applied by mirror.py after it rewrites the page from Webflow. Every pair below
is an exact old/new string, so this file is also the list of changes to port
back into Webflow by hand.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixes_common

COPY = [
    (
        "Guided by research insights from user interviews and shadowing sessions, "
        "I iterated on design directions to address the fragmentation investors faced "
        "across multiple platforms. Principles like workflow consolidation, data "
        "integrity, and operational efficiency informed every aspect of the CRM solution.",

        "Guided by user interviews and shadowing sessions with carriers and sales reps, "
        "I mapped how a booking actually happened from first contact to signed rate "
        "confirmation. The map made the pattern hard to miss. Every step that carried "
        "real weight ran through a phone call, and the app handled only the parts "
        "nobody needed help with.",
    ),
    (
        "presenting only the information investors needed while on the go",
        "presenting only the information carriers needed while on the go",
    ),

    # ----------------------------------------------------------------------
    # 2. Typos
    # ----------------------------------------------------------------------
    ("load details information grouping and easy of use",
     "load details information grouping and ease of use"),
    ("EASY\xa0OF\xa0USE", "EASE\xa0OF\xa0USE"),           # 2x, non-breaking spaces
    ("DAT Comparisson tool", "DAT Comparison tool"),
    ("It feel like a dedicated sales rep",
     "It feels like a dedicated sales rep"),
    ("measure its peformance", "measure its performance"),
    (">Dribble</a>", ">Dribbble</a>"),
    ('class="lynx-link-footer-large-white">SIft</a>',
     'class="lynx-link-footer-large-white">Sift</a>'),

    # ----------------------------------------------------------------------
    # 3. Headline said "Loadboard" twice
    # ----------------------------------------------------------------------
    ("<strong>Carrier Loadboard: </strong>Loadsmart Loadboard&#x27;s Redesign",
     "<strong>Carrier Loadboard: </strong>Loadsmart&#x27;s Redesign"),

    # ----------------------------------------------------------------------
    # 4. Final-design labels that named the wrong screen
    # ----------------------------------------------------------------------
    ("Property\xa0page<br/>", "Load\xa0board<br/>"),
    ("DEAL\xa0VIEW<br/>", "LOAD\xa0DETAILS<br/>"),
    (">Inbox<br/>", ">Preferred\xa0lanes<br/>"),

    # ----------------------------------------------------------------------
    # 5. Results. The chart below this copy names four releases and plots both
    #    lines from December to April, so the prose points at it instead of
    #    reaching for "significant", "steadily" and "highly effective".
    #    Exact baselines still need to come from the source data, see REVIEW.md.
    # ----------------------------------------------------------------------
    (
        "Within a short period, the small dedicated team delivered measurable impact "
        "across key metrics. The carrier loadboard saw significant growth in both visits "
        "and user retention, with conversion rates steadily climbing as each new feature "
        "rolled out. The iterative, feature-by-feature evolution proved highly effective, "
        "demonstrating clear value with every release. The success of this work was so "
        "substantial that it transformed the product organization itself.",

        "We shipped in four releases between December and April: Shopkeeper 2.0, the "
        "loadboard redesign, preferred lanes with the new emails, and bidding with "
        "Mobile App 2.0. The chart below plots product views against load conversion "
        "rate across that window, with each release marked. Both lines climb through "
        "every release, and the steepest run comes after preferred lanes and bidding "
        "ship, which is the point where the app starts doing the work the sales reps "
        "had been doing by phone.",
    ),
    (
        "What began as a small, focused team expanded into a much larger squad, "
        "eventually leading to the formation of specialized teams dedicated exclusively "
        "to carrier-facing experiences. This organizational growth reflected not just "
        "the product&#x27;s success, but also Loadsmart&#x27;s strategic commitment to "
        "scaling the carrier platform as a core pillar of the business.",

        "The team grew with the numbers. One squad became several, and Loadsmart went "
        "on to staff teams that worked on carrier-facing products full time.",
    ),

    # ----------------------------------------------------------------------
    # 7. From the interview, 2026-09-09. Numbers and counts supplied by Bruno.
    #    Baselines marked "under 3K" and "under 5%" are read off the December
    #    end of the results chart and still want confirming against the source.
    # ----------------------------------------------------------------------

    # Conversion tile disagreed with the chart. 18% is the real figure.
    ('<h5 class="big-num">16%<br/></h5>', '<h5 class="big-num">18%<br/></h5>'),

    # Every tile gets its baseline or its window.
    (">Monthly views<br/>", ">Monthly views, from under 3K<br/>"),
    (">CONVERSION\xa0RATE<br/>", ">CONVERSION\xa0RATE, from under 5%<br/>"),
    (">APP\xa0USERS\xa0INCR.<br/>", ">APP\xa0USERS\xa0INCR. over 6 months<br/>"),
    (">CARRIER\xa0REVENUE<br/>", ">CARRIER\xa0REVENUE, all channels<br/>"),

    # The attribution answer, which was nowhere on the page.
    (
        "had been doing by phone.",

        "had been doing by phone.<br/><br/>Total load volume barely moved across that "
        "window. Where carriers sourced those loads did. Bookings that used to close on "
        "a phone call started closing in the app, which is the shift the project was "
        "aiming at. The 2.5x figure covers carrier revenue across every channel, so not "
        "all of that growth belongs to this work.",
    ),

    # Research counts. The journey findings were stated with no method behind them.
    (
        "Guided by user interviews and shadowing sessions with carriers and sales reps, "
        "I mapped how a booking actually happened",

        "I interviewed eight to ten carriers in each of three segments, owner-operators, "
        "mid-size fleets and enterprise carriers, and spent part of every Tuesday on "
        "live sales calls, using reps as the way in to carriers I could not reach "
        "directly. From that I mapped how a booking actually happened",
    ),

    # The testing section described the method but never said how much of it there was.
    (
        "I also ran remote sessions through Lookback with carriers who had downtime "
        "between hauls. It wasn&#x27;t scalable",

        "I ran more than 50 of those, plus a dozen remote sessions through Lookback with "
        "carriers who had downtime between hauls. It wasn&#x27;t scalable",
    ),

    # The bidding test ended on an unquantified claim.
    (
        "The result: conversion increased and carriers engaged with the feature. That "
        "was enough validation to move forward with the full solution.",

        "We ran it for a few weeks, first to 5% of carriers and then to 25%. Reps "
        "rejected about a third of the bids by hand. Conversion moved enough to justify "
        "building the real pricing engine.",
    ),

    # ----------------------------------------------------------------------
    # 8. Round two of the interview, 2026-09-09.
    # ----------------------------------------------------------------------

    # Confirmed as copy from another project, so the sentence comes out.
    ("<br/><br/>Some features, like drive-for-dollars, resulted in exclusive native "
     "mobile apps designed specifically for field use.", ""),

    # Bruno was the only product designer at the company at the time. The old
    # line undersold that by leaving out the context that makes it impressive.
    (
        "Squad designer from 2019. I owned the entire UX process: user research, "
        "journey mapping, competitive analysis, interaction design, prototyping, "
        "and validation.",

        "Squad designer from 2019, and the only product designer at Loadsmart when "
        "this started. Besides a brand designer and my design director, who I leaned "
        "on at a few decision points, this squad&#x27;s UX work was mine end to end: "
        "research, journey mapping, competitive analysis, interaction design, "
        "prototyping and validation. The design team was hired and grown later.",
    ),

    # What carriers actually said, marked as paraphrase rather than dressed up
    # as a verbatim quote.
    (
        "and the app handled only the parts nobody needed help with.",

        "and the app handled only the parts nobody needed help with.<br/><br/>Two "
        "reasons came up in almost every interview. Paraphrasing: my rep knows my "
        "usual lanes and finds me a backhaul, and I would rather deal with a person.",
    ),

    # The org's own assumption was wrong, and the research is what proved it.
    # That belongs next to the feature it justified.
    (
        "The bidding feature was central to the new experience, but building a full "
        "pricing algorithm was a major engineering effort.",

        "Internal documents said carriers would not bid on loads. The shadowing "
        "sessions and interviews said the opposite, and bidding ended up at the center "
        "of the new experience. Building a full pricing algorithm to support it was a "
        "major engineering effort.",
    ),

    # The payoff of faking it: what the reps' rejections revealed.
    (
        "rejected about a third of the bids by hand. Conversion moved enough to justify "
        "building the real pricing engine.",

        "rejected about a third of the bids by hand.<br/><br/>Which ones they killed "
        "turned out to be the real finding. They rejected bids on loads that had just "
        "been posted, and plenty of those booked later at full price anyway. They "
        "accepted bids that cost us more when the pickup date was close. They were "
        "balancing urgency against rate by hand, and that balance was the thing any "
        "pricing algorithm would have to get right. We would not have known to look "
        "for it without watching them work.",
    ),

    # Define the conversion metric, and be straight about the app user base.
    (
        "Total load volume barely moved across that window.",

        "Conversion here means page visits that end in a booked load. Total load volume "
        "barely moved across that window.",
    ),
    (
        "The team grew with the numbers. One squad became several, and Loadsmart went "
        "on to staff teams that worked on carrier-facing products full time.",

        "The app users figure needs context. It grew 64% over six months to land around "
        "a thousand monthly users, which is real movement off a very small base, not a "
        "large audience.<br/><br/>One thing did not happen. I wanted to predict which loads "
        "would book, buy them ahead of demand and re-source them to carriers. I could "
        "not get stakeholders behind it in time and the initiative never started.<br/>"
        "<br/>The team grew with the numbers. One squad became several, and Loadsmart "
        "went on to staff teams that worked on carrier-facing products full time.",
    ),
]

# --------------------------------------------------------------------------
# 6. Alt text. Content images get a real description. The competitive-analysis
#    marquee repeats its seven screenshots to loop, and the adjacent copy
#    already says what they show, so those stay alt="" as decoration rather
#    than making a screen reader read the same list twice.
# --------------------------------------------------------------------------
ALT = [
    ("bruno-logo.svg", "Bruno Leite"),
    ("_loads.png", "The redesigned Loadsmart load board"),
    ("_loads-p-", "The redesigned Loadsmart load board"),
    ("Instant-Loads-OLD-VERSION-1",
     "The original load board: a filterable list of loads with no detail view, "
     "no pricing context and no way to negotiate"),
    ("Screenshot-2025-05-27",
     "Journey map of a carrier booking a load, showing every step that ran through "
     "a phone call with a sales rep"),
    ("Flow-LOAD",
     "Flow diagram of the proposed carrier journey from onboarding through "
     "preferred lanes, booking and tracking"),
    ("bid-slack",
     "The Slack bot used for the fake bidding test, showing a sales rep approving "
     "or rejecting a carrier's bid by hand"),
    ("Instant---Loads-locked",
     "Redesigned load board with load types, upfront requirements and a bid option"),
    ("Loadboard---Load-Detail",
     "Load details page with route, price breakdown, DAT rate comparison and "
     "related connecting hauls"),
    ("Preferred%20Lanes", "Preferred lanes management page"),
    ("_7f17b030907c521dc7ce05b3349c6c38_Preferred",
     "Preferred lanes management page, where carriers add lanes and set how often "
     "they are notified"),
    ("Acceptance-Flow---Related-Loads-1",
     "Onboarding modal for uploading carrier documents"),
    ("_121de4021d7ffe47e32737381a85a3f8_Acceptance",
     "Booking confirmation modal with options to save the lane as preferred and "
     "view related loads"),
    ("Preferred-Lane-Email",
     "Load offer email sent when a load matches a carrier's preferred lane"),
    ("iPhone-17-Pro-Max",
     "Mobile app screen showing loads near the driver's current location"),
    ("iPhone-17-Pro---2026",
     "Mobile app screen adapted from the desktop tables for one-handed use on the road"),
    ("Map-Results",
     "Line chart from December to April plotting product views against load "
     "conversion rate, with the four releases marked"),
]

def main(page=None):
    page = page or os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "work/loadsmart/index.html")
    fixes_common.apply(page, COPY, ALT, "loadsmart")


if __name__ == "__main__":
    main()

"""The Loadsmart case study in the editorial alt style.

Writes _alt/editorial/loadsmart/index.html. The copy is the mirrored
/work/loadsmart page's, word for word; only the layout changes. It reuses the
editorial stylesheet and the check-in scroll story from
tools/build_subjective_alts.py, so build after that one:

    python3 tools/build_home_alts.py
    python3 tools/build_subjective_alts.py
    python3 tools/build_loadsmart_alts.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home_alts import EMAIL, LINKEDIN, BEHANCE, ARROW, head, JS_A  # noqa: E402
from build_subjective_alts import CSS_E, STORY_JS, write  # noqa: E402

M = "/assets/media/"
DESC = ("Carrier Loadboard: Loadsmart's redesign. Replacing a phone call with a better "
        "experience for carriers booking freight.")

# --------------------------------------------------------------------------
# Copy, from work/loadsmart/index.html
# --------------------------------------------------------------------------

OVERVIEW = ("Loadsmart’s load board connected carriers with freight, but most bookings still "
            "happened over the phone. Carriers preferred calling their sales reps because the "
            "app lacked key information and the personal touch they were used to. The challenge "
            "was to create a digital experience that felt as helpful and reliable as a good sales "
            "rep without losing what made those relationships work.")

GOALS = [
    ("Reduce dependency", "on phone calls for routine bookings"),
    ("Design a mobile experience", "that works for drivers away from their computers"),
    ("Enable negotiation", "inside the app to replace back and forth calls"),
    ("Surface the right loads", "based on carrier preferences"),
    ("Increase conversion", "and visits to the load board"),
]

META = [
    ("Role", "Squad Designer / Lead Designer (Later)"),
    ("Responsibilities", "Squad designer from 2019, and the only product designer at Loadsmart "
     "when this started. Besides a brand designer and my design director, who I leaned on at a "
     "few decision points, this squad’s UX work was mine end to end: research, journey mapping, "
     "competitive analysis, interaction design, prototyping and validation. The design team was "
     "hired and grown later."),
    ("Collaborators", "Stakeholders, Customer Support, Customer Success, and Engineering."),
    ("Timeline", "Nov 19 - Jun 20"),
]

BEFORE = ("Our loadboard was a very feature-dry application. Carriers could log in, view and "
          "filter a list of loads, and accept one. Nothing more. While it served its basic "
          "purpose, it lacked the depth needed to drive engagement and traction. Carriers would "
          "<strong>often</strong> visit the loadboard, <strong>eye</strong> some loads, and then "
          "call a sales rep to negotiate the load or maybe be offered another one.")
USER_NEED = ("Carriers need a self-service experience that gives them the confidence and "
             "capability to evaluate and book loads without relying on sales reps.")
BUSINESS_NEED = ("In order to scale digitally, the company needed carriers to browse and book "
                 "loads entirely through the loadboard.")
PROBLEM = [
    "Carriers were not booking loads through the loadboard because the experience was too "
    "shallow. Without detailed information or negotiation tools, carriers would browse and then "
    "call a sales rep to finalize.",
    "This dependency on human intervention undermined the company’s ability to scale digitally.",
]

RESEARCH = ("I reviewed several platforms to identify best practices for Load browsing, booking, "
            "onboarding and mobile experience, focusing on 100% online experiences, load details "
            "information grouping and ease of use.")
QUESTIONS = [
    ("Load details", "What essential details should shippers provide to make booking a "
     "question-free experience?"),
    ("Digital", "How can we reduce offline interactions without undermining our existing sales "
     "representatives team?"),
    ("Ease of use", "What design approach maximizes user pattern recognition and conversion?"),
    ("Mobile experience", "What features should be on the mobile version, and which can stay on desktop?"),
]
THEMES = [
    ("Load details", "Leading platforms like DAT and C.H. Robinson display upfront pricing, "
                     "pickup/delivery windows, equipment type, mileage, and broker credit scores. Instant "
                     "booking requires complete load information: carriers won’t commit without knowing "
                     "detention policies and facility ratings."),
    ("Mobile experience", "Top-rated apps (Uber Freight, DAT One, Navisphere) prioritize one-tap "
     "booking, GPS-enabled tracking, and document upload via camera. Non-essential features like "
     "detailed analytics can remain desktop-only. Push notifications for matching loads drive "
     "higher engagement and faster bookings."),
    ("Digital experience", "Uber Freight and Convoy prove 24/7 automated booking eliminates phone tag without "
                           "replacing sales teams. Transparent pricing removes negotiation friction, since "
                           "carriers see rates upfront and book instantly. Smart filtering and saved lane "
                           "preferences help surface relevant freight automatically."),
]
BENCHMARKS = [
    "697142816ddbc8167bab1592_benchmark-01.png", "697142819e3b50690bc01115_benchmark-02.png",
    "6971428171ad3856c313f2de_benchmark-03.png", "697142817ae3f8f26d718708_benchmark-04.png",
    "697142813cc2a3544667e7fb_benchmark-05.png", "69714281151581309465d8dd_benchmark-06.png",
    "69714281cb84f27d971bf04f_benchmark-07.png",
]
PAIN = ("The research uncovered four focus areas: transparency in load details, digital "
        "workflows that complement sales reps, simpler paths to booking, and a mobile experience "
        "designed for the road.")
FOCUS = [
    ("Load details", "Location, timing, equipment, weight, and rate. Include payment reliability "
     "indicators and facility information."),
    ("Digital", "Automate routine transactions and status updates. Keep reps focused on complex "
     "deals, relationships, and problem-solving."),
    ("Ease of use", "Simple search, saved preferences, clear pricing, and minimal steps to "
     "conversion."),
    ("Mobile experience", "Search, booking, notifications, document capture, tracking."),
]
HMW = ("How might we make booking loads faster online without losing the personal touch of our "
       "sales team?")

JOURNEY = ("I interviewed eight to ten carriers in each of three segments, owner-operators, "
           "mid-size fleets and enterprise carriers, and spent part of every Tuesday on live sales "
           "calls, using reps as the way in to carriers I could not reach directly. From that I "
           "mapped how a booking actually happened from first contact to signed rate "
           "confirmation.")
JOURNEY_2 = ("The map made the pattern hard to miss. Every step that carried real weight ran "
             "through a phone call, and the app handled only the parts nobody needed help with.")
JOURNEY_3 = ("Two reasons came up in almost every interview. Paraphrasing: my rep knows my usual "
             "lanes and finds me a backhaul, and I would rather deal with a person.")
INSIGHTS = [
    ("Personal bonds first", "Carriers build relationships with sales reps from day one. Their first experience of "
                             "the platform is onboarding, which makes the rep their main point of contact."),
    ("Small asks, big value", "Carriers often negotiate small rate changes, but what they value most is what reps "
                              "offer in return: connecting loads or return hauls that make the trip worthwhile."),
    ("Thick as thieves", "Sales reps learn carrier preferences over time. They proactively offer "
     "loads on preferred lanes, sometimes before the carrier even searches."),
    ("The app gets skipped", "Carriers skip the app entirely. Limited features and less load "
     "information than a phone call make it easier to just call their rep."),
]

IDEATION = ("Using insights from the competitive analysis and journey mapping sessions, I defined "
            "three core themes to guide the design. These principles shaped a new carrier "
            "experience that brings the best of our sales team into a fully digital platform.")
PRINCIPLES = [
    ("The app as your rep", "It feels like a dedicated sales rep in your pocket. It learns your preferences, "
                            "suggests relevant loads, and guides you through every step without a phone call."),
    ("Mobile first, always", "Carriers are on the road, not at a desk. Every feature has to work on mobile, from "
                             "search to document upload to payment tracking."),
]
JOURNEY_STEPS = [
    ("Onboarding", "User-friendly, 100% digital sign-up. No paperwork, no waiting."),
    ("Preferred Lanes", "Carriers set preferred lanes and get notified when matching loads "
     "appear."),
    ("Booking", "See a load and book it instantly, or place a bid and get a quick response."),
    ("Tracking", "Real-time notifications keep carriers updated on every booking status."),
]
IDEATION_END = ("These ideas shaped the designs we tested next. The goal: make the app as helpful "
                "as a good sales rep.")

TESTING = ("Before moving to development, we needed to validate the concepts with real users. "
           "This meant finding creative ways to reach carriers and test complex features without "
           "heavy engineering investment.")
REACH = [
    "Carriers were the hardest users to reach, because they’re almost always driving. "
    "Testing prototypes only with dispatchers would give us false positives since they’re "
    "not the ones on the road making quick booking decisions.",
    "I tried everything: cold calls that went to voicemail, Hotjar surveys with low response "
    "rates, even Amazon gift card incentives. Nothing worked well enough.",
    "What finally got results: joining live sales calls and borrowing 10-15 minutes at the end "
    "for quick unmoderated tests. I ran more than 50 of those, plus a dozen remote sessions "
    "through Lookback with carriers who had downtime between hauls. It wasn’t scalable, but it "
    "gave us real feedback from real drivers.",
]
FAKE = [
    "Internal documents said carriers would not bid on loads. The shadowing sessions and "
    "interviews said the opposite, and bidding ended up at the center of the new experience. "
    "Building a full pricing algorithm to support it was a major engineering effort. We didn’t "
    "want to invest months of development on an unproven concept.",
    "So we faked it. Carriers could place bids through the app like normal, but instead of "
    "running through an algorithm, a Slack bot pinged a sales rep who manually approved or "
    "rejected each bid behind the scenes. Carriers got a real experience; we got real data.",
    "We ran it for a few weeks, first to 5% of carriers and then to 25%. Reps rejected about a "
    "third of the bids by hand.",
]
FINDING = ("The bids they rejected told us the most. They rejected bids on loads that had just "
           "been posted, and plenty of those booked later at full price anyway. They accepted "
           "bids that cost us more when the pickup date was close. They were balancing urgency "
           "against rate by hand, and that balance was the thing any pricing algorithm would "
           "have to get right. We would not have known to look for it without watching them "
           "work.")

FINAL = ("After multiple rounds of testing and refinement, these are the interfaces that were "
         "created. Each screen represents either a complete workflow or part of a larger feature, "
         "designed to handle complexity without creating friction.")
SCREENS = [
    ("696fb92c3d58231e68fe8383_20cf27c418086593e3f86f9e0303b04a_Instant---Loads-locked.png",
     "Load board", "The redesigned load board: a new information structure, load types, requirements "
                   "shown upfront, and bidding.",
     "Redesigned load board with load types, upfront requirements and a bid option"),
    ("696fb92cf41f7fbf75ff988b_a8b451a75d6deaa3a335904fc69bcce8_Loadboard---Load-Detail.png",
     "Load details", "Load details page with related loads (connecting or return hauls), the load’s "
                     "details and route, a price breakdown and a DAT rate comparison.",
     "Load details page with route, price breakdown, DAT rate comparison and related connecting "
     "hauls"),
    ("696fb92c1418ce728618646c_7f17b030907c521dc7ce05b3349c6c38_Preferred-Lanes.png",
     "Preferred lanes", "Carriers add, remove and edit their preferred lanes, and set how often they’re "
                        "notified.",
     "Preferred lanes management page, where carriers add lanes and set how often they are "
     "notified"),
    ("696fb92c7aef68aee04f29c9_a05a45124a745c64dc083e3b6c4b4eed_Acceptance-Flow---Related-Loads-1.png",
     "Onboarding modal", "The onboarding step for uploading documents.",
     "Onboarding modal for uploading carrier documents"),
    ("696fb92c8c42bc4906ce01f7_121de4021d7ffe47e32737381a85a3f8_Acceptance-Flow---Related-Loads.png",
     "Booking modal", "The booking confirmation, with options to save the lane as preferred and see related "
                      "loads.",
     "Booking confirmation modal with options to save the lane as preferred and view related "
     "loads"),
    ("696fb92c2582cac1a74fa33a_dd5a7685983d8a8ef28caf5546ffeaab_Preferred-Lane-Email.png",
     "Load offer email", "A turning point for us: we redesigned the emails, measured how they performed and "
                         "iterated on those numbers.",
     "Load offer email sent when a load matches a carrier’s preferred lane"),
]

MOBILE = ("The mobile app lets carriers run their business away from a desk. It’s built for "
          "drivers who are always moving, and it uses the phone’s own features, GPS and push "
          "notifications, to show what matters where they are.")
INTENTIONAL = [
    "The mobile experience takes advantage of built-in smartphone features to provide carriers "
    "with more relevant and timely information. GPS localization surfaces available loads near "
    "the driver’s current position, reducing empty miles and helping them find freight quickly.",
    "Push notifications deliver real-time alerts for new loads on preferred lanes, bid status "
    "updates, and booking confirmations, keeping carriers informed without requiring them to "
    "constantly check the app.",
]
NATIVE = [
    "On mobile, heavy data tables and complex workflows were redesigned for the small "
    "screen, showing only the information carriers needed on the go.",
    "That kept desktop complexity, which didn’t work on small screens, away from mobile users.",
]

RESULTS = [
    "We shipped in four releases between December and April: Shopkeeper 2.0, the loadboard "
    "redesign, preferred lanes with the new emails, and bidding with Mobile App 2.0. The chart "
    "below plots product views against load conversion rate across that window, with each release "
    "marked. Both lines climb through every release, and the steepest run comes after preferred "
    "lanes and bidding ship, which is the point where the app starts doing the work the sales reps "
    "had been doing by phone.",
    "Conversion here means page visits that end in a booked load. Total load volume barely moved "
    "across that window. Where carriers sourced those loads did. Bookings that used to close on a "
    "phone call started closing in the app, which is the shift the project was aiming at. The 2.5x "
    "figure covers carrier revenue across every channel, so not all of that growth belongs to this "
    "work.",
    "The app users figure needs context. It grew 64% over six months to land around a "
    "thousand monthly users, real growth from a very small base, though still a small "
    "audience.",
    "One thing did not happen. I wanted to predict which loads would book, buy them ahead of "
    "demand and re-source them to carriers. I could not get stakeholders behind it in time and the "
    "initiative never started.",
    "The team grew with the numbers. One squad became several, and Loadsmart went on to staff "
    "teams that worked on carrier-facing products full time.",
]
NUMBERS = [("12K", "Monthly views, from under 3K"), ("18%", "Conversion rate, from under 5%"),
           ("64%", "App users incr. over 6 months"), ("2.5x", "Carrier revenue, all channels")]

LEARNED = ("This project changed how I approach research, stakeholders and validation. These are "
           "the lessons I took into later work.")
LESSONS = [
    ("Talk to the people around your users", "When your main users are hard to reach, look for the "
     "people closest to them. Sales reps knew carrier habits, frustrations, and preferences better "
     "than anyone. Dispatchers could speak to daily workflows even if they weren’t behind the "
     "wheel. These proxies filled the gaps when direct access wasn’t possible."),
    ("Measure with purpose", "Tracking everything sounds smart until you’re buried in meaningless data. I learned "
                             "to define what success looks like before testing. Clear metrics made it easier to "
                             "iterate quickly and connect user feedback to real outcomes."),
    ("Test the concept before the code", "The fake bidding tool proved we didn’t need a finished "
     "product to validate an idea. A simple workaround gave us real user behavior and real data. "
     "Building just enough to learn saved months of development on features that might not work."),
    ("Design for trust", "Carriers wanted an app they could rely on the way they relied on their sales rep. "
                                         "Features only mattered if they felt dependable, so trust had to be designed in from "
                                         "the start."),
]


# --------------------------------------------------------------------------
# Pieces
# --------------------------------------------------------------------------

def img(name, alt, cls="", lazy=True):
    return '<img%s src="%s%s" alt="%s"%s/>' % (
        ' class="%s"' % cls if cls else "", M, name, alt, ' loading="lazy"' if lazy else "")


def video(base, label, poster=True):
    """A muted looping Webflow background video; the alt pages' script plays it in view."""
    return ('<video muted loop playsinline preload="metadata"%s aria-label="%s">'
            '<source src="%s%s_mp4.mp4" type="video/mp4"/><source src="%s%s_webm.webm" type="video/webm"/></video>'
            % (' poster="%s%s_poster.0000000.jpg"' % (M, base) if poster else "", label, M, base, M, base))


def phone(inner):
    """The CSS iPhone frame from the Subjective pages, around a raw phone screen."""
    return '<div class="dev"><div class="scr">' + inner + '</div></div>'


def paras(ps, style=""):
    return "".join('<p%s>%s</p>' % (' style="%s"' % style if style else "", p) for p in ps)


CSS = CSS_E + """
/* Loadsmart stages: a dark slate for desktop screens, a pale green for phones. */
.t-ls { background: radial-gradient(120% 100% at 50% 0%, #3A4651 0%, #1E262C 58%, #13181B 100%); color: #E7E7DB; }
.t-lsg { background: radial-gradient(110% 100% at 50% 0%, #E4F7E9 0%, #C4EBCF 60%, #A9DDB8 100%); }

.hero-shot { position: relative; overflow: hidden; height: clamp(300px, 46vw, 680px); padding: clamp(40px, 6vw, 96px) var(--pad) 0; }
.hero-shot img { display: block; width: min(1180px, 100%); margin: 0 auto; border-radius: 10px 10px 0 0;
  box-shadow: 0 40px 90px -30px rgba(0, 0, 0, .7); }

.goals { margin: 36px 0 0; padding: 0; list-style: none; counter-reset: g; }
.goals li { display: grid; grid-template-columns: 40px 1fr; gap: 12px; padding: 14px 0; border-top: 1px solid var(--line); font-size: 17px; color: var(--ink-2); }
.goals li:last-child { border-bottom: 1px solid var(--line); }
.goals li::before { counter-increment: g; content: counter(g, decimal-leading-zero); font: 500 11px/1.9 var(--mono); letter-spacing: .1em; color: var(--mute); }
.goals b { font-weight: 500; color: var(--ink); }

.frame { padding: clamp(24px, 4vw, 64px); display: flex; justify-content: center; align-items: center; }
.frame img { display: block; max-width: 100%; height: auto; border-radius: 6px; box-shadow: 0 30px 70px -30px rgba(0, 0, 0, .55); }
.t-paper2 { background: var(--paper-2); }
.frame.tall img { width: auto; max-height: min(760px, 84vh); }
.frame.fixed { aspect-ratio: 16 / 11; overflow: hidden; }
.frame.fixed > img { max-height: 100%; width: auto; }
.frame.fixed > video { display: block; max-width: 100%; max-height: 100%; box-shadow: 0 30px 70px -30px rgba(0, 0, 0, .35); }
.crumb.ls::before { background: var(--green); }
.stmt.long p { max-width: 24em; font-size: clamp(28px, 3.4vw, 50px); line-height: 1.08; letter-spacing: -.03em; }
.case .media-col { min-width: 0; }
.case__meta p { margin: 0 0 1em; font-size: 16px; line-height: 1.55; color: var(--ink-2); text-wrap: pretty; }
.case__meta h3 + p { margin-top: 0; }
.needs { display: grid; gap: 0; margin-top: 8px; }
.needs div { padding: 20px 0; border-top: 1px solid var(--line); }
.needs div:last-child { border-bottom: 1px solid var(--line); }
.needs small { display: block; margin-bottom: 8px; font: 500 11px/1 var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--mute); }
.needs p { margin: 0; font-size: 17px; line-height: 1.45; color: var(--ink); }

.steps.four { grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 32px; }
.steps.four b { font-size: clamp(44px, 4.2vw, 64px); }
.steps.four h3 { text-transform: none; }

.sub { margin-top: clamp(72px, 9vw, 120px); }
.sub-h { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 64px; align-items: end; padding-bottom: 36px; }
.sub-h h3 { margin: 0; font-weight: 600; font-size: clamp(28px, 3.2vw, 46px); line-height: 1; letter-spacing: -.03em; }
.sub-h h3 em { font-style: normal; color: var(--mute); }
.sub-h p { margin: 0; font-size: 17px; color: var(--ink-2); text-wrap: pretty; }

.cols3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; }
.cols3 > div { border-top: 1px solid var(--ink); padding-top: 22px; }
.cols3 h4 { margin: 0 0 12px; font: 500 12px/1.4 var(--mono); letter-spacing: .12em; text-transform: uppercase; }
.cols3 p { margin: 0; color: var(--ink-2); font-size: 15px; text-wrap: pretty; }

/* The benchmark strip drifts sideways, as on the original page. */
.marquee { overflow: hidden; margin-top: clamp(48px, 6vw, 80px); padding: clamp(24px, 3vw, 40px) 0; background: var(--paper-2); }
.marquee__track { display: flex; gap: 24px; width: max-content; animation: mq 80s linear infinite; }
.marquee:hover .marquee__track { animation-play-state: paused; }
.marquee img { display: block; height: clamp(150px, 17vw, 250px); width: auto; box-shadow: 0 16px 40px -24px rgba(0, 0, 0, .45); }
@keyframes mq { to { transform: translateX(calc(-50% - 12px)); } }

.insights4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 32px; margin-top: clamp(48px, 6vw, 72px); }
.insights4 div { border-top: 1px solid var(--ink); padding-top: 22px; }
.insights4 h4 { margin: 0 0 10px; font-size: 22px; font-weight: 500; letter-spacing: -.02em; line-height: 1.15; }
.insights4 p { margin: 0; color: var(--ink-2); font-size: 15px; text-wrap: pretty; }
.pull { margin: clamp(48px, 6vw, 80px) 0 0; max-width: 26em; font-weight: 500; font-size: clamp(24px, 2.6vw, 36px); line-height: 1.2; letter-spacing: -.02em; text-wrap: pretty; }
.pull small { display: block; margin-bottom: 18px; font: 500 12px/1 var(--mono); letter-spacing: .14em; text-transform: uppercase; color: var(--mute); }

.journey .goals li { font-size: 16px; }
.closing { margin: 28px 0 0; font-size: 17px; color: var(--ink); }

.dev-stage { display: flex; justify-content: center; align-items: center; padding: clamp(40px, 5vw, 72px) 0; }
.dev-stage .dev { --w: clamp(180px, 19vw, 270px); }
.dev-stage video { background: #fff; }

.facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); margin-top: clamp(48px, 6vw, 72px); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.facts div { padding: 28px 28px 28px 0; }
.facts div + div { padding-left: 28px; border-left: 1px solid var(--line); }
.facts b { display: block; font-weight: 600; font-size: clamp(40px, 4.4vw, 64px); line-height: 1; letter-spacing: -.04em; }
.facts span { display: block; margin-top: 12px; font-size: 15px; color: var(--ink-2); }

/* Final designs: the scroll story with wide desktop screens instead of a phone. */
.story--wide { grid-template-columns: minmax(0, .8fr) minmax(0, 1.5fr); }
.story--wide .story__pin { padding: 40px 56px 40px 40px; }
.story--wide .shots { position: relative; width: 100%; height: 100%; }
.story--wide .shots > .layer { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; }
.story--wide .story__dots i { background: rgba(231, 231, 219, .25); }
.story--wide .story__dots i.is-on { background: var(--green); }
.story--wide .story__step p { font-size: 17px; }
.story--wide .story__dev { padding: 24px; }
.story--wide .story__dev img { display: block; width: 100%; height: auto; }

.results { padding-top: clamp(72px, 9vw, 130px); padding-bottom: clamp(72px, 9vw, 130px); }
.results .label { color: var(--on-dark-mute); padding-bottom: 20px; border-bottom: 1px solid var(--line-dark); }
.results h2 { margin: 40px 0 clamp(48px, 6vw, 80px); font-weight: 600; font-size: clamp(40px, 5vw, 72px); line-height: .98; letter-spacing: -.035em; }
.results h2 em { font-style: normal; color: var(--on-dark-mute); }
.results .nums { grid-template-columns: repeat(4, minmax(0, 1fr)); padding: 0 0 clamp(56px, 7vw, 96px); }
.results .nums div { border-color: var(--line-dark); }
.results .nums small { color: var(--on-dark-mute); }
.lessons { list-style: none; margin: 0; padding: 0; border-bottom: 1px solid var(--line); }
.lessons li { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 16px 64px; align-items: start; padding: clamp(32px, 3.6vw, 48px) 0; border-top: 1px solid var(--line); }
.lessons li > div { display: flex; align-items: baseline; gap: 0; }
.lessons small { flex: 0 0 56px; font: 500 12px/1 var(--mono); letter-spacing: .1em; color: var(--mute); }
.lessons h3 { margin: 0; max-width: 14em; font-weight: 500; font-size: clamp(26px, 2.6vw, 38px); letter-spacing: -.03em; line-height: 1.08; text-wrap: balance; }
.lessons p { margin: 0; max-width: 34em; padding-top: .3em; color: var(--ink-2); font-size: 17px; line-height: 1.6; text-wrap: pretty; }
.res-grid { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: clamp(40px, 6vw, 96px); align-items: start; }
.res-grid img { display: block; width: 100%; height: auto; }
.res-grid p { margin: 0 0 1.1em; color: var(--on-dark-mute); font-size: 16px; line-height: 1.6; text-wrap: pretty; }
.res-grid p:first-child { color: var(--on-dark); font-size: 19px; line-height: 1.5; }

@media (max-width: 991px) {
  .sub-h, .cols3 { grid-template-columns: 1fr; gap: 20px; }
  .cols3 { gap: 32px; }
  .steps.four, .insights4 { grid-template-columns: 1fr 1fr; }
  .results .nums { grid-template-columns: 1fr 1fr; gap: 36px 0; }
  .results .nums div:nth-child(3) { padding-left: 0; border-left: 0; }
  .res-grid { grid-template-columns: 1fr; }
  .story--wide { grid-template-columns: 1fr; }
}
@media (max-width: 767px) {
  .lessons li { grid-template-columns: minmax(0, 1fr); }
  .lessons small { flex-basis: 40px; }
  .lessons p { padding: 0 0 0 40px; }
  .steps.four, .insights4 { grid-template-columns: 1fr; }
  .facts { grid-template-columns: 1fr; }
  .facts div, .facts div + div { padding: 24px 0; border-left: 0; }
  .facts div + div { border-top: 1px solid var(--line); }
  .results .nums { grid-template-columns: 1fr; }
  .results .nums div { padding-left: 0; border-left: 0; }
}
@media (prefers-reduced-motion: reduce) {
  .marquee { overflow-x: auto; }
  .marquee__track { animation: none; }
}
"""


def build():
    o = []
    a = o.append
    a(head("Loadsmart – Bruno Leite (alt: editorial)", DESC, CSS, "#E7E7DB"))
    a('<body>')
    a('<header class="wrap hd"><a class="brand" href="/_alt/editorial/"><i></i>Bruno Leite</a>'
      '<nav class="nav"><a href="/_alt/editorial/#work">Work</a>'
      '<a href="/sobre">About</a>'
      '<a class="btn" href="' + EMAIL + '">Email me<span>' + ARROW + '</span></a></nav></header>')

    # ---- hero
    a('<section class="wrap hero"><div><div class="crumb ls"><a href="/_alt/editorial/#work">Selected work</a>'
      '<span>/</span><span>Case 02/05</span></div>'
      '<h1>Replacing a phone call with <em>a better experience.</em></h1></div>'
      '<div><p>Carrier Loadboard: Loadsmart’s Redesign. Loadsmart’s load board connected carriers '
      'with freight, but most bookings still happened over the phone.</p>'
      '<a class="btn" href="#overview">Read the case<span>' + ARROW + '</span></a>'
      '<div class="meta"><span>Freight / Marketplace</span><span>Nov 19 - Jun 20</span>'
      '<span>Squad designer</span></div></div></section>')
    a('<div class="hero-shot t-ls">' +
      img("696d58220f1c439950dc338c_9969c0d7bd8c15020fd751cd13e37762_loads.png",
          "The redesigned Loadsmart load board", lazy=False) + '</div>')

    # ---- overview
    a('<section class="wrap ov" id="overview"><div>'
      '<div class="label label--green" style="margin-bottom:32px">Overview</div>'
      '<p class="lead">' + OVERVIEW + '</p>'
      '<div class="label" style="margin-top:48px">Goals</div><ol class="goals">' + ''.join(
          '<li><span><b>%s</b> %s</span></li>' % (b, t) for b, t in GOALS) + '</ol></div>'
      '<div><div class="label" style="margin-bottom:32px">Project</div><div class="tbl">' +
      ''.join('<div><small>' + k + '</small><span>' + v + '</span></div>' for k, v in META) +
      '</div></div></section>')

    # ---- before
    a('<section class="wrap sec" id="before"><div class="label label--green">Where it started</div>'
      '<article class="case" style="padding-top:clamp(40px,5vw,64px)"><div class="media-col">'
      '<div class="frame t-paper2">' +
      img("69714668c2e296a4bdb22064_Instant-Loads-OLD-VERSION-1.png",
          "The original load board: a filterable list of loads with no detail view, no pricing "
          "context and no way to negotiate") + '</div>'
      '<p class="cap">The original load board.</p></div>'
      '<div class="case__meta"><span class="tag">Before</span><h3>The old load board</h3>'
      '<p>' + BEFORE + '</p><div class="needs"><div><small>User need</small><p>' + USER_NEED +
      '</p></div><div><small>Business need</small><p>' + BUSINESS_NEED + '</p></div></div>'
      '</div></article></section>')

    # ---- problem
    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap stmt long">'
      '<div class="label label--green">Problem to solve</div>'
      '<p>' + PROBLEM[0].split(" Without")[0] + ' <em>Without' + PROBLEM[0].split(" Without")[1] +
      ' ' + PROBLEM[1] + '</em></p></div></section>')

    # ---- research
    a('<section class="wrap sec" id="research"><div class="label label--green">Research</div>'
      '<div class="sec-head"><h2>Competitive <em>analysis.</em></h2><p>' + RESEARCH + '</p></div>'
      '<div class="steps four">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(QUESTIONS)) + '</div>'
      '<div class="sub"><div class="sub-h"><h3>Recurring <em>themes.</em></h3><span></span></div>'
      '<div class="cols3">' + ''.join(
          '<div><h4>%s</h4><p>%s</p></div>' % (t, d) for t, d in THEMES) + '</div></div></section>')
    track = ''.join(img(b, "") for b in BENCHMARKS)
    a('<div class="marquee" aria-label="Load boards reviewed in the competitive analysis">'
      '<div class="marquee__track">' + track + track.replace('alt=""', 'alt="" aria-hidden="true"') +
      '</div></div>')
    a('<section class="wrap" style="padding-top:clamp(72px,9vw,120px)">'
      '<div class="sub-h"><h3>Addressing the <em>user pain points.</em></h3><p>' + PAIN + '</p></div>'
      '<div class="steps four">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(FOCUS)) + '</div></section>')

    # ---- how might we
    a('<section class="quote" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap">'
      '<p>“' + HMW + '”</p><div class="label">How might we</div></div></section>')

    # ---- journey
    a('<section class="wrap sec" id="journey"><div class="label label--green">User journey</div>'
      '<div class="sec-head"><h2>Mapping <em>the journey.</em></h2><p>' + JOURNEY + '</p></div>'
      '<div class="full"><div class="frame t-ls">' +
      img("696d8966e69563767b07c50f_Screenshot-2025-05-27-at-09.47.55.png.webp",
          "Journey map of a carrier booking a load, showing every step that ran through a phone "
          "call with a sales rep") + '</div></div>'
      '<div class="sub-h" style="margin-top:clamp(48px,6vw,80px);padding-bottom:0">'
      '<p class="pull" style="margin:0"><small>Almost every interview</small>' + JOURNEY_3 + '</p>'
      '<p>' + JOURNEY_2 + '</p></div>'
      '<div class="insights4">' + ''.join(
          '<div><h4>%s</h4><p>%s</p></div>' % (t, d) for t, d in INSIGHTS) + '</div></section>')

    # ---- ideation
    a('<section class="wrap sec journey" id="ideation"><div class="label label--green">Ideation</div>'
      '<div class="sec-head"><h2>Developing <em>concepts.</em></h2><p>' + IDEATION + '</p></div>'
      '<article class="case" style="padding-top:0;border-top:0"><div class="media-col">'
      '<div class="frame tall" style="background:#101010">' +
      img("696eb84938551122aee8769b_ab6859a60941f6fd5611cd21dd72c7eb_Flow-LOAD.png",
          "Flow diagram of the proposed carrier journey from onboarding through preferred lanes, "
          "booking and tracking") + '</div></div>'
      '<div class="case__meta"><span class="tag">The new carrier journey</span>' + ''.join(
          '<h3>%s</h3><p>%s</p>' % (t, d) for t, d in PRINCIPLES) +
      '<ol class="goals" style="margin-top:12px">' + ''.join(
          '<li><span><b>%s:</b> %s</span></li>' % (t, d) for t, d in JOURNEY_STEPS) + '</ol>'
      '<p class="closing">' + IDEATION_END + '</p></div></article></section>')

    # ---- testing
    a('<section class="wrap sec" id="testing"><div class="label label--green">User testing</div>'
      '<div class="sec-head"><h2>Testing <em>the ideas.</em></h2><p>' + TESTING + '</p></div>'
      '<article class="case" style="padding-top:0;border-top:0"><div class="media-col">'
      '<div class="frame fixed t-paper2">' +
      video("696ec77f70bc35c55e71f3e8_rejects", "Screen recording: scrolling through survey "
            "replies to a follow-up question, a mix of yes with a blurred email address and no "
            "thanks") + '</div><p class="cap">Survey replies, scrolled.</p></div><div '
                        'class="case__meta"><span class="tag">Recruiting</span><h3>Reaching drivers on the '
                        'road</h3>' + paras(REACH) + '</div></article>'
      '<div class="facts"><div><b>50+</b><span>quick unmoderated tests at the end of live sales calls</span></div>'
      '<div><b>5% → 25%</b><span>of carriers saw the fake bidding, over a few weeks</span></div>'
      '<div><b>About ⅓</b><span>of the bids, rejected by hand by reps</span></div></div>'
      '<article class="case"><div class="media-col"><div class="frame fixed t-ls">' +
      img("696ec832f4f255ab72b5a62f_bid-slack.png",
          "The Slack bot used for the fake bidding test, showing a sales rep approving or "
          "rejecting a carrier’s bid by hand") + '</div><p class="cap">The Slack bot behind the fake bidding.</p></div><div '
                                                   'class="case__meta"><span class="tag">Faking it</span><h3>Faking it before building '
                                                   'it</h3>' +
      paras(FAKE) + '</div></article><p class="pull" style="max-width:34em"><small>What the reps taught '
                    'us</small>' + FINDING + '</p>'
      '</section>')

    # ---- final design: scroll story over the six screens
    a('<section class="wrap sec" id="final"><div class="label label--green">Final design</div>'
      '<div class="sec-head"><h2>Loadboard <em>2.0.</em></h2><p>' + FINAL + '</p></div>'
      '<div class="story story--wide"><div class="story__steps">')
    for i, (f, t, d, alt) in enumerate(SCREENS):
        a('<div class="story__step' + (' is-on' if i == 0 else '') + '">'
          '<span class="tag">Screen %02d/%02d</span>' % (i + 1, len(SCREENS)) +
          '<h3>' + t + '</h3><p>' + d + '</p>'
          '<div class="story__dev t-ls">' + img(f, alt) + '</div></div>')
    a('</div><div class="story__pin t-ls"><div class="story__dots" aria-hidden="true">' +
      ''.join('<i%s></i>' % (' class="is-on"' if i == 0 else '') for i in range(len(SCREENS))) +
      '</div><div class="scr shots">' + ''.join(
          img(f, alt, cls="layer is-on" if i == 0 else "layer").replace(
              '/>', '/>' if i == 0 else ' aria-hidden="true"/>')
          for i, (f, _, _, alt) in enumerate(SCREENS)) +
      '</div></div></div></section>')

    # ---- mobile
    a('<section class="wrap sec" id="mobile"><div class="label label--green">Mobile experience</div>'
      '<div class="sec-head"><h2>Mobile <em>experience.</em></h2><p>' + MOBILE + '</p></div>'
      '<div class="full"><div style="aspect-ratio:16/9;overflow:hidden;background:#111">' +
      video("6970f790a5574c4e188faefa_Usage-App-LS_1", "A driver using the Loadsmart app on a "
            "phone").replace('<video', '<video style="display:block;width:100%;height:100%;object-fit:cover"') +
      '</div></div>'
      '<article class="case"><div class="media-col"><div class="dev-stage t-lsg">' + phone(
          img("6970bebd8c83a4515f4846e0_Simulator-Screenshot---iPhone-17-Pro-Max---2026-01-21-at-08.54.06.png",
              "Mobile app screen showing loads near the driver’s current location")) + '</div></div><div class="case__meta"><span class="tag">GPS · '
                                                                                         'Push</span><h3>Intentional interactions</h3>' +
      paras(INTENTIONAL) + '</div></article>'
      '<article class="case"><div class="media-col"><div class="dev-stage t-lsg">' + phone(
          img("6970e4ee737abc3b385aeb30_Simulator-Screenshot---iPhone-17-Pro---2026-01-21-at-11.38.18.png",
              "Mobile app screen adapted from the desktop tables for one-handed use on the road")) +
      '</div></div><div class="case__meta"><span class="tag">Redesigned for the '
      'road</span><h3>Native app performance</h3>' +
      paras(NATIVE) + '</div></article>'
      '<article class="case"><div class="media-col"><div class="dev-stage t-ls">' + phone(
          video("6970e6adc288192145269e77_final-flow", "Screen recording: searching for loads, "
                "placing a bid and tracking a booking in the native app")) + '</div></div><div class="case__meta"><span class="tag">Walkthrough</span><h3>The '
                                                                             'mobile app in action</h3><p>A walkthrough of the native app showing how carriers can '
                                                                             'search for loads, place bids, and track their bookings on the '
                                                                             'go.</p></div></article></section>')

    # ---- results
    a('<section class="dark" id="results" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap results">'
      '<div class="label label--green">Impact</div>'
      '<h2>The <em>results.</em></h2>'
      '<div class="nums">' + ''.join(
          '<div><b>%s</b><small>%s</small></div>' % (n, t) for n, t in NUMBERS) + '</div>'
      '<div class="res-grid"><div>' +
      img("69711d3cf567584710267fe4_Map-Results.png",
          "Line chart from December to April plotting product views against load conversion "
          "rate, with the four releases marked") + '</div><div>' + paras(RESULTS) +
      '</div></div></div></section>')

    # ---- learned
    a('<section class="wrap sec" id="learned"><div class="label label--green">Takeaways</div>'
      '<div class="sec-head"><h2>What I learned <em>from this project.</em></h2><p>' + LEARNED + '</p></div>'
      '<ol class="lessons">')
    for i, (t, d) in enumerate(LESSONS):
        a('<li><div><small>%02d</small><h3>' % (i + 1) + t + '</h3></div><p>' + d + '</p></li>')
    a('</ol>'
      '<a class="next" href="/work/cargosense"><div><small class="label">Next case</small><b>CargoSense</b></div>'
      '<span class="btn">Read it<span>' + ARROW + '</span></span></a></section>')

    a('<footer class="dark ft"><div class="wrap">'
      '<div class="label label--green" style="color:var(--on-dark-mute);margin-bottom:32px">Get in touch</div>'
      '<h2>Got a problem <em>worth solving?</em></h2>'
      '<a class="btn btn--light" href="' + EMAIL + '">bruno@bleite.work<span>' + ARROW + '</span></a>'
      '<div class="cols"><div><small>Based in</small>Florianópolis, Brazil<br/>From Recife, Pernambuco</div>'
      '<div><small>This case</small><a href="/work/loadsmart">Current version</a></div>'
      '<div><small>Pages</small><a href="/_alt/editorial/">Alt home: editorial</a>'
      '<a href="/_alt/editorial/subjective/">Subjective, editorial</a><a href="/sobre">About</a></div>'
      '<div><small>Elsewhere</small><a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a></div></div>'
      '<div class="fine">© 2026 Bruno Leite</div></div></footer>')
    a('<script>' + JS_A + STORY_JS + '</script></body></html>')
    return ''.join(o)


if __name__ == "__main__":
    write("_alt/editorial/loadsmart/index.html", build())

"""The REISift case study in the editorial alt style.

Writes _alt/editorial/sift/index.html. The copy is the mirrored /work/sift page's,
word for word; only the layout changes. It borrows the editorial stylesheet and
blocks from the Loadsmart builder and the scroll story from the Subjective one,
so build it after those:

    python3 tools/build_home_alts.py
    python3 tools/build_subjective_alts.py
    python3 tools/build_loadsmart_alts.py
    python3 tools/build_sift_alts.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_home_alts import EMAIL, LINKEDIN, BEHANCE, ARROW, head, JS_A, write  # noqa: E402
from build_subjective_alts import STORY_JS  # noqa: E402
from build_loadsmart_alts import CSS as CSS_LS, img, paras  # noqa: E402
from flow_diagram import FLOW_JS  # noqa: E402
from cycle_diagram import CYCLE_CSS, cycle_html, loop_html  # noqa: E402

DESC = ("REISift case study: turning a list-stacking tool into a real estate CRM, from under 200 "
        "active accounts to 1,500 and an acquisition.")

# --------------------------------------------------------------------------
# Copy, from work/sift/index.html
# --------------------------------------------------------------------------

OVERVIEW = [
    "In 2020, I joined a real estate investor platform that had established itself as a "
    "list-stacking tool. The project aimed to turn that single-feature product into a "
    "full CRM, the main platform real estate investors would work in.",
    "There was no dedicated design team, no design research and no telemetry to base "
    "decisions on. The business goal was still clear: increase monthly recurring revenue "
    "(MRR) by becoming the one tool users needed.",
]
GOALS = [
    ("Transform the product architecture", "Evolve from a list-stacking tool to a full-featured "
     "CRM that could serve as a single solution for real estate investors"),
    ("Increase monthly recurring revenue (MRR)", "Drive business growth through expanded "
     "functionality, improved user retention, and platform consolidation"),
    ("Establish a UX research foundation", "Build a UX database that maps future features to ideal customers, speeds up "
                                           "collecting quantitative and qualitative data, and makes product design cycles "
                                           "smoother"),
]
META = [
    ("Role", "Lead Designer"),
    ("Responsibilities", "REISift's first designer, from 2020 through the acquisition. I owned the "
     "product UX end to end: research, journey mapping, competitive analysis, interaction design, "
     "prototyping and validation. A design team came later and took on marketing and graphic design "
     "plus some of the UI. The CRM work in this case study ran from January 2022 to March 2025."),
    ("Collaborators", "Stakeholders, Customer Support, Customer Success, and Engineering."),
    ("Timeline", "Jan 22 - Mar 25"),
]
BUSINESS = [
    "The platform had established itself as a list-stacking tool but was limited to a "
    "single feature in a market where users needed more complete tools.",
    "Without design research infrastructure or telemetry, the company lacked data-driven insights "
    "to guide product decisions. This narrow focus limited revenue potential and made the platform "
    "vulnerable to competitors offering more complete solutions.",
]
BUSINESS_NEED = ("The company needed to increase MRR by expanding product capabilities beyond "
                 "list-stacking and position itself as a single, unified solution to reduce user "
                 "churn and increase platform stickiness.")
USER = ("Real estate investors were forced to rely on multiple external services to compensate for "
        "missing CRM functionality. This fragmented workflow created data integrity issues, as "
        "information was lost or corrupted during integrations between different platforms. The "
        "constant context-switching between tools slowed down their work and introduced friction "
        "into critical business processes.")
USER_NEED = ("Users needed every CRM feature in one platform, working together without external "
             "integrations. That would stop the data loss, cut the friction in their workflow, and "
             "let them run their whole real estate investment process in one place.")
PROBLEM = ("Turn a single-feature list-stacking tool into a full CRM <em>that grows revenue and "
           "fits the way users work.</em>")

RESEARCH = ("I analyzed over 10 direct and indirect competing products to gather insights on how "
            "they approached four core workflows critical to real estate investors: Building Lists, "
            "Marketing Automation, Lead Management and Offer Tracking.")
WORKFLOWS = [
    ("List building", "Users need to build lists to create targeted prospects for maximum efficiency"),
    ("Marketing", "Users need to automate their marketing to reach sellers with less manual work"),
    ("Offer tracking", "Users need to track simultaneous offers to know where every deal stands"),
    ("Lead management", "Users need to manage leads in one place to stop data falling through the "
     "cracks between tools"),
]
THEMES = [
    ("Easy to integrate", "Competitors leaned on integrations with external tools and built few features of "
                          "their own, so users paid for several subscriptions and split their work across them."),
    ("Deals and offers", "Most platforms treated deal management as basic pipeline tracking, missing "
     "the complexity of real estate transactions where investors juggle multiple simultaneous offers "
     "with different terms."),
    ("Marketing automation", "Competitors prioritized template libraries and batch sending "
     "capabilities but overlooked the relationship-building aspect of real estate investing, where "
     "timing and personalization drive response rates."),
]
BENCHMARKS = ["69716ae85db7e84d4433238c_sift-bench-01.png", "69716ae877b4765e3b73608b_sift-bench-02.png",
              "69716ae866706c7e359ed095_sift-bench-03.png", "69716ae8102312cfc17493c3_sift-bench-04.png",
              "69716ae8c71fc83930d18127_sift-bench-05.png", "6952956e61a7008877a1bd60_Leads.jpg"]
PAIN = ("Our analysis revealed three critical needs: ease of integration with other services, lead "
        "management directly on the platform, and greater clarity in deals. These findings directly "
        "influenced which features we would build first.")
PAINS = [
    ("Lead management", "Users had to rely on third-party apps to manage their leads, and some data "
     "would fall through the cracks during exporting and importing."),
    ("Customizable workflow", "Users are constantly changing their workflows due to new methods or "
     "regulatory changes. They need to be able to swap pieces of their workflow without friction."),
    ("Deal clarity", "Whether a deal was closed or not, users wanted to be able to review what "
     "happened to replicate its success or update their workflow for future deals."),
]
HMW = ("How might we build a full CRM that serves both existing users and new prospects when "
       "every feature decision must be self-funded?")

IDEATION = ("Guided by research insights from user interviews and shadowing sessions, I iterated on "
            "design directions to address the fragmentation investors faced across multiple "
            "platforms. Principles like workflow consolidation, data integrity, and operational "
            "efficiency informed every aspect of the CRM solution.")
SELF_FUNDED = ("Self-funding decided the order. Growth had to come before invention, so we "
               "integrated with partners and even competitors to hold onto users, and left their "
               "features to them for the time being. SMS and direct mail were rented first and built "
               "later, once the base was steady enough to pay for the work.")
PRINCIPLES = [
    ("From zero to hero", "We started with a very dedicated and available user base, we had to "
     "address their biggest issues first and build the product from the inside-out."),
    ("Modular workflows", "Users already depended heavily on third-party services, we needed to "
     "accommodate those moving pieces onto the new UX flows that we were creating."),
    ("Limited scope", "Features needed to be usable from the get go, if something was too big, it "
     "would be broken into smaller \"complete\" features or ditched."),
    ("Reduced friction", "The new processes would need to be exportable as well, we couldn't "
     "gatekeep the users' data to prevent them from leaving, the data needed to be theirs."),
]
JOURNEY = [
    "To understand how real estate investors actually worked, we interviewed and shadowed "
    "10 to 15 investors across three segments: wholesalers, seasoned investors and "
    "flippers. The sessions covered how their companies operated as well as how they used "
    "the product.",
    "Their work turned out to span physical and digital space. They drove neighborhoods "
    "to spot distressed properties and visited county courthouses for ownership records. "
    "Back at a desk they compiled lists in spreadsheets, ran skip tracing through one "
    "third-party tool, marketing automation through another, and tracked offers in a "
    "third. By observing these real-world processes that bridged online and offline "
    "activities, we found early wins we could deliver while building toward the full CRM.",
    "From these research sessions, we developed user flows that mapped the investor's "
    "end-to-end experience across the main areas of their work:",
]
FLOWS = [
    ("Lead discovery and list building", "Move offline research (driving for dollars, courthouse visits) straight into digital "
                                           "lists, without spreadsheets or manual data entry."),
    ("Contact management", "Centralize property owner information gathered from multiple sources and "
     "interaction history to maintain data integrity across all touchpoints."),
    ("Marketing automation", "Integrate campaign creation and tracking to replace disconnected "
     "third-party marketing tools."),
    ("Offer management", "Provide end-to-end deal tracking from initial contact through negotiation "
     "and closure."),
    ("Workflow integration", "Connect processes that used to be separate, so data moves between them and handoffs "
                             "between platforms stop losing it."),
]
JOURNEY_END = ("These flows illustrated how data moved between different platforms and physical "
               "activities, where friction occurred during handoffs, and which tasks consumed "
               "disproportionate time, becoming our foundation for designing integrated workflows "
               "within a single unified platform.")

TESTING = ("The initial research phase established a foundation for understanding investor workflows "
           "and pain points. From there, the design process operated in continuous cycles, with each "
           "feature moving through a structured validation framework.")
METHODS = [
    ("Specification first", "Every feature began as a written specification document. This allowed quick "
                                     "iteration with stakeholders, since changing a paragraph was faster than rebuilding "
                                     "Figma files. Each spec included the feature description, success metrics, and "
                                     "expected impact on adoption and existing workflows."),
    ("Controlled rollouts and testing", "Features launched to a few users at a time. The team tested different variations "
                                        "with specific user segments: sometimes comparing versions of the same feature, "
                                        "sometimes testing entirely different approaches. A beta group validated features "
                                        "before wider release."),
    ("Metrics-driven refinement", "Post-launch, the team monitored analytics and Hotjar recordings "
     "while conducting unmoderated user interviews. This combination revealed both adoption rates and "
     "how features fit into real investor workflows, informing the next cycle."),
]
CYCLE = ("This cycle repeated throughout the platform's evolution, with each iteration building on "
         "insights from the previous round.")
DIRECT_MAIL = ("Direct mail is where it hurt. We had been renting the capability through a "
               "competitor's integration, a tool that only sent ball-point letters, so the "
               "assumption going in was that beating it would be enough. It wasn't. Users kept the "
               "workaround. It took a couple of redesigns and a proper template tool before direct "
               "mail became part of their workflow.")

FINAL = ("Three of these carried the most weight: the property page, the deal view and the "
         "automations. The property page took the longest. I tested layouts against the user "
         "interviews and the Hotjar and Mixpanel data until one version held, which put everything "
         "known about a property and its owner upfront alongside the actions to work on it. The deal "
         "view and the automations went through the same loop.")
SCREENS = [
    ("696bdc11d248ee5e5d8f0db8_a2924cb7ade5539ca99b95629bf601a2_UI-Record-Overview-p-1600.png",
     "Property page", "The information people needed most about a property and its owner, on one page.", "Property page showing everything known about a property and its owner, with "
     "tabs, photos, and SMS and calling actions"),
    ("696bdc1176d7f61b137a3384_090e5a4ff0df0bb79140d31714051d6b_UI-Siftline-Details.png",
     "Deal view", "A condensed view of the deal that records every interaction with the lead, from the "
                  "marketing phase to the signed contract.",
     "Deal view tracking a lead from the marketing phase through to contract signing"),
    ("696bdc11edc0bf4d2a81b286_UI-Inbox.png", "Inbox", "Unified SMS and Email inbox with automated "
     "marketing workflows.", "Unified SMS and email inbox with automated marketing workflows"),
    ("696bdc113bdd4fa032cd3daa_UI-Settings.png", "Integrations", "An integrations marketplace inside the app, with instructions for connecting and "
                                                                 "using each partner and a form asking which integrations users want next.", "Integrations marketplace with instructions for connecting each "
     "partner"),
    ("696bdc113d155a80fa9f6671_UI-DM.png", "Direct mail", "Mail template tool for designing and "
     "sending physical postcards and letters to leads directly from the platform.",
     "Direct mail template tool for designing and sending postcards and letters to leads"),
    ("696bdc113489ad8363e3dfa9_Ui-Siftline-Board-p-1600.png", "Lead management", "Kanban board for "
     "managing leads, with new contacts automatically added through marketing channels like SMS, "
     "direct mail, and cold calling.", "Kanban board for managing leads, fed automatically from SMS, "
     "direct mail and cold calling"),
    ("696bdc108665181d37e79970_UI-Sequence.png", "Automation", "Rule-based automation using triggers, "
     "conditions, and actions to respond to system changes, like sending an SMS message or submitting "
     "an offer when specific criteria are met.", "Rule-based automation using triggers, conditions "
     "and actions"),
    ("696bdc1051dd36aa7af26920_UI-Tasks.png", "Tasks", "Task and appointment management tied to properties, owners, or deals, so each action "
                                                       "item sits with the record it belongs to.",
     "Task and appointment management tied to properties, owners and deals"),
]
INTERACTIONS = ("Small interface details did a lot of work. Button hover states, tooltip timing and "
                "micro-animations guided users through new features and reinforced the processes they "
                "already knew, so investors could find their way through complex workflows without "
                "needing them explained.")
MOBILE = [
    "On mobile, heavy data tables and complex workflows were redesigned for the small "
    "screen, showing only the information investors needed on the go.",
    "That kept desktop complexity, which didn't work on small screens, away from mobile users.",
    "Some features, like drive-for-dollars, resulted in exclusive native mobile apps designed "
    "specifically for field use.",
]

RESULTS = [
    "Each feature added stability to the business. The mail template tool reduced dependency on "
    "external services, keeping users inside the platform longer. SiftLine's automated lead capture "
    "turned marketing efforts into organized pipelines without manual work. Automation flows "
    "eliminated repetitive tasks that previously drove users to competitors.",
    "Over roughly two and a half years the platform went from under 200 active accounts to 1,500, and "
    "from $30-40k MRR to $250-300k. Twelve features did that, shipped one at a time, each one paying "
    "for the next.",
    "We stopped feature work in March 2025 and moved to maintenance while the deal closed. Dataflik "
    "acquired REISift in July 2025, buying the tool, the user base and the educational approach to "
    "investing that had grown around it. The approach that got there was iterative, measured and "
    "self-funded.",
]
NUMBERS = [("12", "Features in ~2.5 years"), ("1.5K", "Active accounts, from under 200"),
           ("$250K+", "MRR, from $30-40K"), ("Exit", "Acquired by Dataflik")]
LEARNED = ("REISift's evolution from a single feature to a complete CRM showed me what it takes "
           "to build a product that serves its users. The platform started as a tool for finding "
           "distressed properties but grew into a full workflow system as we uncovered the "
           "fragmented reality of how real estate investors actually work. The project made the "
           "case for specification-first design, minimum viable features, and direct user "
           "relationships.")
LESSONS = [
    ("Spec before design", "Writing feature specifications before opening Figma made iteration faster "
     "and cheaper. Stakeholders could debate functionality in paragraphs instead of polished mockups. "
     "By the time design started, the hard decisions were already made."),
    ("Minimum viable doesn't mean incomplete", "New features needed to be good enough that users would immediately abandon their "
                                               "third-party tools. Half-built solutions just added to the fragmentation problem. "
                                               "Each feature had to earn its place by doing better than what investors were already "
                                               "using."),
    ("A tight community goes a long way", "The beta group, engaged power users and free learning bootcamps gave users a stake "
                                          "in the product's success. They reported bugs and recommended features to their "
                                          "peers, which validated our work, caught issues early and became the platform's most "
                                          "effective marketing."),
    ("Instrument everything from day one", "REISift had no telemetry when I arrived. Setting up "
     "Mixpanel and Hotjar was the first thing I did, before any design work, so every gradual rollout "
     "after that was measured while users were inside it. Usage patterns showed which features "
     "actually mattered. Without this data infrastructure, the platform would have been built on "
     "guesswork."),
]


CSS = CSS_LS + """
/* REISift stages: the product's navy for desktop screens, a pale blue for diagrams and phones. */
.t-sift { background: radial-gradient(120% 100% at 50% 0%, #3B47B5 0%, #1C2263 58%, #10143E 100%); color: #E7E7DB; }
.t-siftl { background: radial-gradient(110% 100% at 50% 0%, #EEF0FF 0%, #D9DDFB 62%, #C5CBF4 100%); }
.crumb.sift::before { background: #4C5BE0; }
.ov .needs { margin-top: 40px; }
.two.text { margin-top: clamp(48px, 6vw, 80px); }
.two.text p { font-size: 17px; line-height: 1.6; }
.two.text p + p { margin-top: 1em; }
.sub-h .pull { margin: 0; font-size: clamp(24px, 2.6vw, 36px); color: var(--ink); }
.sub-h.top { align-items: start; }
.pull.long, .sub-h .pull.long { font-size: clamp(20px, 2vw, 28px); line-height: 1.35; }
.two.frames { margin-top: clamp(40px, 5vw, 64px); }
.two.frames .frame { aspect-ratio: 7 / 5; padding: clamp(16px, 2.6vw, 40px); }
.two.frames .frame img { max-height: 100%; width: auto; }
.dev.wide .scr { aspect-ratio: 828 / 1572; }
.res-text { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: clamp(40px, 6vw, 96px); }
.res-text p { margin: 0 0 1.1em; color: var(--on-dark-mute); font-size: 16px; line-height: 1.6; text-wrap: pretty; }
.res-text > p { color: var(--on-dark); font-size: clamp(20px, 1.9vw, 26px); line-height: 1.4; }
@media (max-width: 991px) { .res-text { grid-template-columns: 1fr; } }
@media (max-width: 767px) { .two.frames, .two.text { grid-template-columns: 1fr; } }
"""


def build():
    o = []
    a = o.append
    a(head("REISift – Bruno Leite (alt: editorial)", DESC, CSS + CYCLE_CSS, "#E7E7DB"))
    a('<body>')
    a('<header class="wrap hd"><a class="brand" href="/_alt/editorial/"><i></i>Bruno Leite</a>'
      '<nav class="nav"><a href="/_alt/editorial/#work">Work</a>'
      '<a href="/sobre">About</a>'
      '<a class="btn" href="' + EMAIL + '">Email me<span>' + ARROW + '</span></a></nav></header>')

    # ---- hero
    a('<section class="wrap hero"><div><div class="crumb sift"><a '
      'href="/_alt/editorial/#work">Selected work</a><span>/</span><span>Case '
      '01/05</span></div><h1>Turning a list stacker into <em>a real estate '
      'CRM.</em></h1></div><div><p>REISift: growth through adaptation, community and '
      'strategic UX.</p><a class="btn" href="#overview">Read the case<span>' + ARROW + '</span></a>'
      '<div class="meta"><span>Real estate / SaaS B2B</span><span>Jan 22 - Mar 25</span>'
      '<span>Lead designer</span></div></div></section>')
    a('<div class="hero-shot t-sift">' +
      img("687d191476807969dad32373_a285dde5fb8cc4ee6b181d160349239d_records-tn-2-p-1600.png",
          "The REISift CRM", lazy=False) + '</div>')

    # ---- overview
    a('<section class="wrap ov" id="overview"><div>'
      '<div class="label label--green" style="margin-bottom:32px">Overview</div>' +
      ''.join('<p class="lead">' + p + '</p>' for p in OVERVIEW) +
      '<div class="label" style="margin-top:48px">Goals</div><ol class="goals">' + ''.join(
          '<li><span><b>%s</b> - %s</span></li>' % (b, t) for b, t in GOALS) + '</ol></div>'
      '<div><div class="label" style="margin-bottom:32px">Project</div><div class="tbl">' +
      ''.join('<div><small>' + k + '</small><span>' + v + '</span></div>' for k, v in META) +
      '</div></div></section>')

    # ---- business and user problem
    a('<section class="wrap sec" id="before"><div class="label label--green">Where it started</div>'
      '<article class="case" style="padding-top:clamp(40px,5vw,64px)"><div class="media-col">'
      '<div class="frame t-paper2">' +
      img("693b09aab41387519b183b50_sifoltd-p-1600.jpg",
          "REISift as a list-stacking tool, before the CRM work") + '</div>'
      '<p class="cap">REISift as a list-stacking tool, before the CRM work.</p></div>'
      '<div class="case__meta"><span class="tag">Before</span><h3>Business problem</h3>' + paras(BUSINESS) +
      '<div class="needs"><div><small>Business need</small><p>' + BUSINESS_NEED + '</p></div></div>'
      '</div></article>'
      '<div class="sub-h top" style="margin-top:clamp(48px,6vw,80px);padding-bottom:0">'
      '<div><h3>User <em>problem.</em></h3></div><div><p>' + USER + '</p>'
      '<div class="needs" style="margin-top:24px"><div><small>User need</small><p>' + USER_NEED +
      '</p></div></div></div></div></section>')

    a('<section class="dark" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap stmt long">'
      '<div class="label label--green">Problem to solve</div><p>' + PROBLEM + '</p></div></section>')

    # ---- research
    a('<section class="wrap sec" id="research"><div class="label label--green">Research</div>'
      '<div class="sec-head"><h2>Competitive <em>analysis.</em></h2><p>' + RESEARCH + '</p></div>'
      '<div class="steps four">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(WORKFLOWS)) + '</div>'
      '<div class="sub"><div class="sub-h"><h3>Recurring <em>themes.</em></h3><span></span></div>'
      '<div class="cols3">' + ''.join(
          '<div><h4>%s</h4><p>%s</p></div>' % (t, d) for t, d in THEMES) + '</div></div></section>')
    track = ''.join(img(b, "") for b in BENCHMARKS)
    a('<div class="marquee" aria-label="Products reviewed in the competitive analysis">'
      '<div class="marquee__track">' + track + track.replace('alt=""', 'alt="" aria-hidden="true"') +
      '</div></div>')
    a('<section class="wrap" style="padding-top:clamp(72px,9vw,120px)">'
      '<div class="sub-h"><h3>Addressing the <em>user pain points.</em></h3><p>' + PAIN + '</p></div>'
      '<div class="steps">' + ''.join(
          '<div><b>%02d.</b><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
          for i, (t, d) in enumerate(PAINS)) + '</div></section>')

    a('<section class="quote" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap">'
      '<p>“' + HMW + '”</p><div class="label">How might we</div></div></section>')

    # ---- ideation
    a('<section class="wrap sec" id="ideation"><div class="label label--green">Ideation</div>'
      '<div class="sec-head"><h2>Developing <em>concepts.</em></h2><p>' + IDEATION + '</p></div>'
      '<p class="pull long" style="margin-top:0;max-width:36em"><small>Self-funded</small>' + SELF_FUNDED + '</p>'
      '<div class="insights4">' + ''.join(
          '<div><h4>%s</h4><p>%s</p></div>' % (t, d) for t, d in PRINCIPLES) + '</div>'
      '<article class="case journey" style="margin-top:clamp(56px,7vw,96px)"><div class="media-col">'
      # The diagram's body copy is near-white, drawn for the dark Webflow page, so
      # it needs the dark stage: on the light one half the labels disappear.
      '<div class="frame tall" style="background:#0b0b0d">' +
      img("69693e172b9586a9d769ec23_Flow-Case-2x.png", "User flow mapping the investor journey from "
          "offline lead discovery through list building, contact management, marketing and offer "
          "tracking") + '</div></div>'
      '<div class="case__meta"><span class="tag">Journeys</span><h3>Mapping the many sifting journeys</h3>' +
      paras(JOURNEY) + '<ol class="goals" style="margin-top:12px">' + ''.join(
          '<li><span><b>%s:</b> %s</span></li>' % (t, d) for t, d in FLOWS) + '</ol>'
      '<p class="closing">' + JOURNEY_END + '</p></div></article>'
      '<div class="two frames"><div><div class="frame t-paper2">' +
      img("688126d4691c10614a130f12_Records-Details---Property-6.png", "First iteration of the "
          "property record") + '</div><p class="cap">Iteration 01: the first property record</p></div>'
      '<div><div class="frame t-sift">' +
      img("696bdc11d248ee5e5d8f0db8_a2924cb7ade5539ca99b95629bf601a2_UI-Record-Overview-p-1600.png",
          "Property page showing everything known about a property and its owner, with tabs, photos, "
          "and SMS and calling actions") + '</div><p class="cap">Iteration 02: added SMS and calling, '
      'tabs, and property photos</p></div></div></section>')

    # ---- testing
    a('<section class="wrap sec" id="testing"><div class="label label--green">User testing</div>'
      '<div class="sec-head"><h2>Death by a <em>thousand versions.</em></h2><p>' + TESTING + '</p></div>'
      '<article class="case" style="padding-top:0;border-top:0"><div class="media-col">'
      '<div class="frame cycf t-siftl">' +
      cycle_html("The validation cycle: written specification, controlled rollout, then metrics "
                 "and session recordings feeding the next round") + '</div></div>'
      '<div class="case__meta"><span class="tag">Every feature, three steps</span>'
      '<h3>Methodologies used</h3><p>Every feature ran through the same three steps before it reached '
      'everyone.</p><ol class="goals" style="margin-top:12px">' + ''.join(
          '<li><span><b>%s:</b> %s</span></li>' % (t, d) for t, d in METHODS) + '</ol>'
      '<p class="closing">' + CYCLE + '</p></div></article>'
      # The quote and the loop are stacked, not side by side: beside a paragraph this
      # short the diagram had a third of the row and ran three times its height.
      '<p class="pull long"><small>Where it hurt</small>' + DIRECT_MAIL + '</p>'
      '<div class="frame loopf t-siftl">' +
      loop_html("The design and rollout loop: design, partial rollout, then continuous "
                "validation feeding back into design") + '</div></section>')

    # ---- final design: scroll story over the eight screens
    a('<section class="wrap sec" id="final"><div class="label label--green">Product</div>'
      '<div class="sec-head"><h2>Final <em>design.</em></h2><p>' + FINAL + '</p></div>'
      '<div class="story story--wide"><div class="story__steps">')
    for i, (f, t, d, alt) in enumerate(SCREENS):
        a('<div class="story__step' + (' is-on' if i == 0 else '') + '">'
          '<span class="tag">Screen %02d/%02d</span>' % (i + 1, len(SCREENS)) +
          '<h3>' + t + '</h3><p>' + d + '</p>'
          '<div class="story__dev t-sift">' + img(f, alt) + '</div></div>')
    a('</div><div class="story__pin t-sift"><div class="story__dots" aria-hidden="true">' +
      ''.join('<i%s></i>' % (' class="is-on"' if i == 0 else '') for i in range(len(SCREENS))) +
      '</div><div class="scr shots">' + ''.join(
          img(f, alt, cls="layer is-on" if i == 0 else "layer").replace(
              '/>', '/>' if i == 0 else ' aria-hidden="true"/>')
          for i, (f, _, _, alt) in enumerate(SCREENS)) +
      '</div></div></div>')
    a('<article class="case"><div class="media-col"><div class="dev-stage t-siftl">'
      '<div class="dev wide"><div class="scr">' +
      img("6968350297a418ec0cca818c_13-Pro---10.png", "Native mobile app built for use in the field") +
      '</div></div></div></div><div class="case__meta"><span class="tag">Details · '
      'Mobile</span><h3>Intentional interactions</h3><p>' + INTERACTIONS + "</p><h3>Mobile solution</h3>" + paras(MOBILE) + '</div></article></section>')

    # ---- results
    a('<section class="dark" id="results" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap results">'
      '<div class="label label--green">Impact</div>'
      '<h2>The <em>results.</em></h2>'
      '<div class="nums">' + ''.join(
          '<div><b>%s</b><small>%s</small></div>' % (n, t) for n, t in NUMBERS) + '</div>'
      '<div class="res-text"><p>' + RESULTS[1] + '</p><div>' + paras([RESULTS[0], RESULTS[2]]) +
      '</div></div></div></section>')

    # ---- learned
    a('<section class="wrap sec" id="learned"><div class="label label--green">Takeaways</div>'
      '<div class="sec-head"><h2>What I learned <em>from this project.</em></h2><p>' + LEARNED + '</p></div>'
      '<ol class="lessons">')
    for i, (t, d) in enumerate(LESSONS):
        a('<li><div><small>%02d</small><h3>' % (i + 1) + t + '</h3></div><p>' + d + '</p></li>')
    a('</ol>'
      '<a class="next" href="/work/loadsmart"><div><small class="label">Next case</small><b>Loadsmart</b></div>'
      '<span class="btn">Read it<span>' + ARROW + '</span></span></a></section>')

    a('<footer class="dark ft"><div class="wrap">'
      '<div class="label label--green" style="color:var(--on-dark-mute);margin-bottom:32px">Get in touch</div>'
      '<h2>Got a problem <em>worth solving?</em></h2>'
      '<a class="btn btn--light" href="' + EMAIL + '">bruno@bleite.work<span>' + ARROW + '</span></a>'
      '<div class="cols"><div><small>Based in</small>Florianópolis, Brazil<br/>From Recife, Pernambuco</div>'
      '<div><small>This case</small><a href="/work/sift">Current version</a></div>'
      '<div><small>Pages</small><a href="/_alt/editorial/">Alt home: editorial</a>'
      '<a href="/work/loadsmart">Loadsmart, editorial</a><a href="/sobre">About</a></div>'
      '<div><small>Elsewhere</small><a href="' + LINKEDIN + '" target="_blank" rel="noopener">LinkedIn</a>'
      '<a href="' + BEHANCE + '" target="_blank" rel="noopener">Behance</a></div></div>'
      '<div class="fine">© 2026 Bruno Leite</div></div></footer>')
    a('<script>' + JS_A + STORY_JS + FLOW_JS + '</script></body></html>')
    return ''.join(o)


if __name__ == "__main__":
    write("_alt/editorial/sift/index.html", build())

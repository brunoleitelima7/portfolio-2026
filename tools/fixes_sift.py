#!/usr/bin/env python3
"""Copy and alt-text edits for the Sift case study.

Applied by mirror.py after it rewrites the page from Webflow. Every pair below
is an exact old/new string, so this file is also the list of changes to port
back into Webflow by hand.

Content answers come from the interview with Bruno on 2026-09-09.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixes_common

COPY = [
    # ----------------------------------------------------------------------
    # Typos
    # ----------------------------------------------------------------------
    ("very dedicated and avaialble user base", "very dedicated and available user base"),
    ("depended heavily of third party services",
     "depended heavily on third-party services"),
    ("we needed to accomodate those moving pieces",
     "we needed to accommodate those moving pieces"),
    ("we coulnt gatakeep the users data", "we couldn&#x27;t gatekeep the users&#x27; data"),
    ("Featured needed to be usable from the get go",
     "Features needed to be usable from the get go"),
    ("Task and apointment management", "Task and appointment management"),
    (">Dribble</a>", ">Dribbble</a>"),

    # The product's own name, spelled three ways on one page
    ('<div class="text-block-2">Reisift</div>', '<div class="text-block-2">REISift</div>'),
    ('w--current">SIft</a>', 'w--current">Sift</a>'),

    # ----------------------------------------------------------------------
    # Q11. Text from another project, about reviews and sampling. Bruno's
    #      call on each: kill the goal, replace the placeholder, drop the
    #      KPI board screen entirely.
    # ----------------------------------------------------------------------
    ("<li><strong>Increase engagement </strong>by improving the frequency and quality "
     "of reviews to support business goals.</li>", ""),

    ("We explored how to merge the Reviewer Profile and Sampling Program into one "
     "cohesive experience.",
     "Every feature ran through the same three steps before it reached everyone."),

    ('<div class="div-block-4"><img src="/assets/media/696bdc10a54b8c3b019c9312_UI-Kpis.png"'
     ' loading="lazy" alt=""/><div class="insight-box borderless"><div class="insight-header">'
     'KPI\xa0BOARD<br/></div><div class="smaller-copy">Increase the volume and quality of user '
     'reviews to boost conversion rates, leverage social proof, and influence purchasing '
     'decisions.</div></div></div>', ""),

    # ----------------------------------------------------------------------
    # Q12. The competitive analysis list duplicated the marketing line and
    #      slid the offers line into the lead management slot.
    # ----------------------------------------------------------------------
    ('<div class="insight-header">3 Offer tracking<br/></div><div>Users need to automate '
     'their marketing to streamline seller outreach</div>',
     '<div class="insight-header">3 Offer tracking<br/></div><div>Users need to track '
     'simultaneous offers to know where every deal stands</div>'),

    ('<div class="insight-header">4 Lead management<br/></div><div>Users need to manage '
     'offers to track and manage deals seamlessly.</div>',
     '<div class="insight-header">4 Lead management<br/></div><div>Users need to manage '
     'leads in one place to stop data falling through the cracks between tools</div>'),

    # ----------------------------------------------------------------------
    # Q9 + Q10. Role and dates. Four statements on the page disagreed about
    #           when this started and ended, and "sole designer" read as if
    #           nobody ever joined.
    # ----------------------------------------------------------------------
    (
        "Sole designer from 2020 through acquisition. I owned the entire UX process: "
        "user research, journey mapping, competitive analysis, interaction design, "
        "prototyping, and validation.",

        "REISift&#x27;s first designer, from 2020 through the acquisition. I owned the "
        "product UX end to end: research, journey mapping, competitive analysis, "
        "interaction design, prototyping and validation. A design team came later and "
        "took on marketing and graphic design plus some of the UI. The CRM work in this "
        "case study ran from January 2022 to March 2025.",
    ),

    # ----------------------------------------------------------------------
    # Q3. Self-funding decided the build order, and the page never said so.
    # ----------------------------------------------------------------------
    (
        "Principles like workflow consolidation, data integrity, and operational "
        "efficiency informed every aspect of the CRM solution.",

        "Principles like workflow consolidation, data integrity, and operational "
        "efficiency informed every aspect of the CRM solution.<br/><br/>Self-funding "
        "decided the order. Growth had to come before invention, which meant integrating "
        "with partners and competitors to hold onto users rather than building the "
        "features those partners provided. SMS and direct mail were rented first and "
        "built later, once the base was steady enough to pay for the work.",
    ),

    # ----------------------------------------------------------------------
    # Q6. "Several target users" was the weakest word on the page, and the
    #     sentence after it ran to 60 words.
    # ----------------------------------------------------------------------
    (
        "we interviewed and shadowed several target users throughout their daily "
        "workflows. These sessions revealed critical touchpoints that spanned both "
        "digital and physical spaces, from driving neighborhoods to identify distressed "
        "properties, to visiting county courthouses for ownership records, to managing "
        "spreadsheets for list compilation, to juggling third-party tools for skip "
        "tracing, separate platforms for marketing automation, and disconnected systems "
        "for offer tracking.",

        "we interviewed and shadowed 10 to 15 investors across three segments: "
        "wholesalers, seasoned investors and flippers. The sessions covered how their "
        "companies operated, not just how they used the product.<br/><br/>Their work "
        "turned out to span physical and digital space. They drove neighborhoods to spot "
        "distressed properties and visited county courthouses for ownership records. "
        "Back at a desk they compiled lists in spreadsheets, ran skip tracing through one "
        "third-party tool, marketing automation through another, and tracked offers in a "
        "third.",
    ),

    # ----------------------------------------------------------------------
    # Q7. Two images labelled only "Iteration 01" and "Iteration 02", with no
    #     word about what moved between them.
    # ----------------------------------------------------------------------
    (">Iteration 01</div>", ">Iteration 01: the first property record</div>"),
    (">Iteration 02</div>",
     ">Iteration 02: added SMS and calling, tabs, and property photos</div>"),

    # ----------------------------------------------------------------------
    # Q4. "Death by a thousand versions" promised a scar and showed a process
    #     diagram. The direct mail tool is the scar.
    # ----------------------------------------------------------------------
    (
        "This cycle repeated throughout the platform&#x27;s evolution, with each "
        "iteration building on insights from the previous round.",

        "This cycle repeated throughout the platform&#x27;s evolution, with each "
        "iteration building on insights from the previous round.<br/><br/>Direct mail is "
        "where it hurt. We had been renting the capability through a competitor&#x27;s "
        "integration, a tool that only sent ball-point letters, so the assumption going "
        "in was that beating it would be enough. It wasn&#x27;t. Users kept the "
        "workaround. It took a couple of redesigns and a proper template tool before "
        "direct mail became something they built into their workflow instead of "
        "something they tried.",
    ),

    # ----------------------------------------------------------------------
    # Q8. Nine screens with captions that named what was on them. Three of
    #     them carried the business, and the property page is the worked
    #     example. This also removes a sentence that appears word for word on
    #     the Loadsmart page.
    # ----------------------------------------------------------------------
    (
        "After multiple rounds of testing and refinement, these are the interfaces that "
        "were created. Each screen represents either a complete workflow or part of a "
        "larger feature, designed to handle complexity without creating friction.",

        "Three of these carried the most weight: the property page, the deal view and "
        "the automations. The property page took the longest. I tested layouts against "
        "the user interviews and the Hotjar and Mixpanel data until one version held, "
        "which put everything known about a property and its owner upfront alongside the "
        "actions to work on it. The deal view and the automations went through the same "
        "loop.",
    ),

    # ----------------------------------------------------------------------
    # Q2. The page said instrumentation was foundational and also that it was
    #     missing. Both were true and it never sequenced them.
    # ----------------------------------------------------------------------
    (
        "Mixpanel and Hotjar weren&#x27;t added later, they were foundational. Tracking "
        "every interaction from the start meant decisions were based on behavior, not "
        "assumptions.",

        "REISift had no telemetry when I arrived. Setting up Mixpanel and Hotjar was the "
        "first thing I did, before any design work, so every gradual rollout after that "
        "was measured while users were inside it.",
    ),
    (
        "The project exposed critical gaps in our early approach, especially around "
        "establishing tracking and measurement from day one, while proving the value of "
        "specification-first design, minimum viable features, and direct user relationships.",

        "The project proved the value of specification-first design, minimum viable "
        "features, and direct user relationships.",
    ),

    # ----------------------------------------------------------------------
    # Q1 + Q5 + Q13. The case named MRR as its north star three times in the
    #     setup and never reported it. The acquirer was unnamed. The stat
    #     tiles had no baselines and one of them was simply wrong.
    # ----------------------------------------------------------------------
    (
        "<strong>In July 2025, REISift was acquired.</strong> The acquisition validated "
        "not just the feature set, but the approach: building iteratively with users, "
        "measuring constantly, and growing without external pressure to scale prematurely.",

        "Over roughly two and a half years the platform went from under 200 active "
        "accounts to 1,500, and from $30-40k MRR to $250-300k. Twelve features did that, "
        "shipped one at a time, each one paying for the next.<br/><br/>We stopped feature "
        "work in March 2025 and moved to maintenance while the deal closed. <strong>"
        "Dataflik acquired REISift in July 2025</strong>, buying the tool, the user base "
        "and the educational approach to investing that had grown around it. The approach "
        "that got there was iterative, measured and self-funded.",
    ),

    ('<h5 class="big-num">12<br/></h5><div class="insight-header">FEATURES<br/></div>',
     '<h5 class="big-num">12<br/></h5><div class="insight-header">FEATURES IN ~2.5 YEARS'
     '<br/></div>'),
    ('<h5 class="big-num">1.5K<br/></h5><div class="insight-header">ACTIVE<br/>ACCOUNTS<br/></div>',
     '<h5 class="big-num">1.5K<br/></h5><div class="insight-header">ACTIVE ACCOUNTS,<br/>'
     'FROM UNDER 200<br/></div>'),
    ('<h5 class="big-num">500k<br/></h5><div class="insight-header">MONTHLY<br/>GROWTH<br/></div>',
     '<h5 class="big-num">$250K+<br/></h5><div class="insight-header">MRR,<br/>FROM $30-40K'
     '<br/></div>'),
    ('<h5 class="big-num">Exit!<br/></h5><div class="insight-header">Company<br/>aquired<br/></div>',
     '<h5 class="big-num">Exit<br/></h5><div class="insight-header">ACQUIRED BY<br/>DATAFLIK'
     '<br/></div>'),
]

# --------------------------------------------------------------------------
# Alt text. The markup runs image, then label, then caption, so each image
# belongs to the label that follows it. The five competitive-analysis
# screenshots and the Leads shot repeat in a marquee and the adjacent copy
# already says what they show, so those stay alt="" as decoration.
#
# UI-Record-Overview is used twice, as Iteration 02 and as the final property
# page, so its alt has to read correctly in both places.
# --------------------------------------------------------------------------
ALT = [
    ("bruno-logo.svg", "Bruno Leite"),
    ("_a285dde5fb8cc4ee6b181d16034", "The REISift CRM"),
    ("sifoltd.jpg", "REISift as a list-stacking tool, before the CRM work"),
    ("Flow-Case-2x",
     "User flow mapping the investor journey from offline lead discovery through list "
     "building, contact management, marketing and offer tracking"),
    ("Records-Details---Property-6", "First iteration of the property record"),
    ("UI-Record-Overview",
     "Property page showing everything known about a property and its owner, with tabs, "
     "photos, and SMS and calling actions"),
    ("flow-proccess-2x",
     "The validation cycle: written specification, controlled rollout, then metrics and "
     "session recordings feeding the next round"),
    ("_090e5a4ff0df0bb79140d317140",
     "Deal view tracking a lead from the marketing phase through to contract signing"),
    ("UI-Inbox", "Unified SMS and email inbox with automated marketing workflows"),
    ("UI-Settings",
     "Integrations marketplace with instructions for connecting each partner"),
    ("UI-DM",
     "Direct mail template tool for designing and sending postcards and letters to leads"),
    ("Ui-Siftline-Board",
     "Kanban board for managing leads, fed automatically from SMS, direct mail and cold "
     "calling"),
    ("UI-Sequence",
     "Rule-based automation using triggers, conditions and actions"),
    ("UI-Tasks",
     "Task and appointment management tied to properties, owners and deals"),
    ("13-Pro---10", "Native mobile app built for use in the field"),
]


def main(page=None):
    page = page or os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "work/sift/index.html")
    fixes_common.apply(page, COPY, ALT, "sift")


if __name__ == "__main__":
    main()

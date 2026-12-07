# Still open

Applied edits live in one module per page under `tools/`, as exact old/new
pairs, which is also the list to port back into Webflow. What follows is what
those modules deliberately do not touch.

---

# Subjective

Authored here rather than mirrored, built by `tools/build_subjective.py`.
Written from the `subjective-ios` code and from Bruno's own account: the old
client concept, the revival because AI made the analysis possible, solo design
and build with an AI-assisted workflow, illustrations drawn by hand.

**Placeholders the page avoids rather than guesses.** It says "an old client
concept" and "years ago" because no year or client was given. It says
"AI-assisted" without naming tools. Naming the tools would make the strongest
claim on the page concrete, so this is the first thing to add.

**The timeline is read from file dates.** "Built in November 2025" comes from
the repository's first commit (7 Nov 2025) and file dates running to 2 Dec. If
the revival started earlier, fix the Overview row.

**Sample data is visible in the screenshots.** The detail view and the
Insights tab show the app's built-in sample values: 230 check-ins, a 198-day
streak, and an AI insight reading "Energy Level increases by 65% when Sleep
Quality is higher". The page captions them as sample data. (That string used
to repeat "increases"; it is fixed in `VariableDetailsView.swift` and
`InsightsListView.swift`, and the hero was re-shot. The fix is uncommitted in
`subjective-ios`.)

**Two app typos stayed off the page on purpose.** The onboarding's second step
lists "Minuature Paiting", and the swipe coach mark reads "Swipe Left to
Swiftly to check in". Neither screen is used here.

**The card tag says IN PROGRESS.** Webflow's card said SOON and linked nowhere.
It now opens the case study, so SOON read wrong. Pick your own word if you
prefer; it is one pair in `fixes_home.py`.

**Sketches and early iterations are missing.** There are none in the
repository. They would belong in THE MODEL and THE CHECK-IN sections, where the
page currently shows only the finished screens.

**The showcase is custom code, so porting it is not copy-paste.** Unlike every
other page here, Subjective carries its own CSS and JS (`SHOWCASE_CSS`,
`SHOWCASE_JS` in the build script): the CSS iPhone frames, the colour stages,
the sticky scroll story in THE CHECK-IN and the word-by-word headlines. In
Webflow that becomes a page-level custom code embed, or a rebuild with Webflow
interactions. The stage colours are the app's own indigo (`#6155F5`) and the
plum, lilac and coral of the illustrations; swap them in `:root` if you want a
different mood. The section pills use the same indigo instead of the site's
green, set as `.body-3.subjective` the way Sift sets its
blue. In Webflow that is a `subjective` body combo class, plus recolouring the
seven pill icons, whose fill is hardcoded per embed.

**The hero's left phone is a recording too.** Onboarding step one plays its
walk cycle as a 4.8 s loop (`subjective-clip-onboarding.mp4`, 1.4 MB), exactly
one cycle of the Lottie, so it repeats without a jump. The hero title is 58px
rather than the bento mock's 76px: at 76px "Subjective: Connect the Dots" is
about 1010px wide and the page column leaves about 770px beside the tagline,
so the full size would wrap to two lines.

**The empty journal is a recording too.** On the coral stage, next to the sign-in, the
face glances around and blinks in front of the pulsing circle, as a 6 s loop
(`subjective-clip-empty-state.mp4`, 1.5 MB). That is one cycle of the head
Lottie, with the cut points matched frame by frame so it repeats without a
jump. It replaces the still on all three versions of the page.

**THE SCREENS carousel leaves two screens out on purpose.** Onboarding step
two, because it shows the "Minuature Paiting" typo, and Routines, because that
tab is a "No routines yet" placeholder with nothing behind it. Settings is in,
captioned as designed but not wired up, since its toggles and Connect buttons
do nothing yet. Step three of the onboarding (`subjective-clip-connect.mp4`,
0.4 MB) and Settings were captured for it. Fix the typo and step two can go
in: add it to `ITEMS` in `tools/screens_carousel.py`.

**Two steps of the scroll story are screen recordings.** The swipe and the dial
play as muted, looping clips (`subjective-clip-swipe.mp4`, 1.3 MB, and
`subjective-clip-dial.mp4`, 2.1 MB) recorded in the simulator, with the idle
gaps between gestures cut out. They play only while their step is active and on
screen, and stay on the still screen for anyone who prefers reduced motion. The
swipe clip shows the Energy row's date jump to today's (30/11/2026) after the
check-in, because the app stamps check-ins with the real date. To re-cut them,
`tools/clip.swift` has the commands at the top.

---

# CargoSense

Authored here rather than mirrored, built by `tools/build_cargosense.py` from
the site's own components. Two things to know when porting it to Webflow.

**Its homepage card does not animate on hover.** The other three work cards
carry a Webflow `data-w-id` that binds their hover interaction. I cloned the
Loadsmart card to build this one and stripped that id, because reusing it would
fire Loadsmart's animation on both cards at once. In Webflow you would duplicate
the card component and it gets its own interaction, so this only affects the
local copy.

**The case study page has no Webflow interactions at all.** No scroll reveals,
no lottie, no GSAP. The mirrored pages hide elements with `style="opacity:0"`
until an interaction runs, and those interactions key to a Webflow page id this
page does not have, so copying them would leave half the page invisible. Built
in Webflow proper it would pick these up for free.

**Not carried over from the source draft:** there is no Goals list, because the
draft states no goals and I was not going to invent any. The `PROBLEM TO SOLVE`
box compresses what the draft does say.

---

# TerraNode

Authored here rather than mirrored, built by `tools/build_terranode.py`. Written
from what is in `terranode-backend` and `terranode-android` — the product and
engineering docs, the OpenSpec specs, the commit history — plus the product
screenshots already published on the TerraNode marketing site. Nothing on the
page is invented, but five things are my reading rather than your statement.

**Your role and title.** The Overview says "Product designer. Design and
front-end implementation." I inferred that from the shape of your commits
(design system, screens, field UI) rather than from a title you gave me. If
TerraNode is your own company, or you are a co-founder, or the title is
something else, this is the first line to fix.

**The commit counts are in the copy.** The Context section says "242 of the web
repository's 567 commits are mine, and 44 of the Android app's 201." Those are
accurate as of 5 Nov 2026 and they are the strongest credibility signal on the
page, but they also date it and they name a ratio against two colleagues who did
not agree to appear in your portfolio. Keep, soften to "roughly half", or cut.

**The team is described as "two engineers".** That is what the repository shows
(George Silva and Roque Betiol Jr). Say if there are people the commit history
does not see — a PM, a founder, a GIS specialist — because "two engineers" is
load-bearing for the argument that a design which needs translating is a design
that waits.

**Nothing is anonymised.** The page names TerraNode, shows `app.qa.terranode.com.br`
in the browser chrome of two screenshots, and describes unreleased work: the two
form walks still out in the field, and the style recipe's missing per-feature
exception. The marketing site is public, so the screenshots are already out. The
gap and the undecided experiment are not. Confirm you are clear to publish those
before this goes live.

**The screenshots were refreshed on 2 Dec 2026, and two captions no longer
match them.** The form builder comes from the local stack, the Estilos tab
from QA's FUNAI catalog, and the project overview is a frame of your Project
Overview recording; the old files are kept in the session scratchpad only. The
Finding caption still says "Twenty-seven classes drawn from one field", but the
new map is FUNAI's indigenous lands categorised by state, 39 classes, shown as an
unsaved preview. Either reword the caption or style a catalog with 27 classes and
recapture. The review-queue still (`terranode-point-review.png`) was not
refreshed: neither QA nor the local seed had collections that read as real
(QA's are a "Cervejinha" test survey, local ones are named "Coletor sintético").
A recording of the Revisão queue would fix it the way the other three
recordings did.

**The homepage heading still says "SELECTED WORK 20-25".** TerraNode starts in
July 2026 and is ongoing, so the card sits under a date range that excludes it.
`20-26` or dropping the range are both one-line fixes; I did not pick for you.

**Placement.** The card goes between CargoSense and Subjective, which keeps your
existing order untouched. If you would rather lead with the current work, move
TerraNode to the front of `AUTHORED` in `tools/fixes_home.py` and the card
follows.

**What the page deliberately does not claim.** No adoption numbers, no task
times, no before-and-after. The Outcome section says so and lists what it would
measure instead. If you do have numbers — collection volumes, QA organizations,
anything from the two form walks going out — that section is where they go, and
it would be the strongest part of the page.

---

# Home and About

Mechanical fixes only. These two pages have no contamination, but they
contradict each other and the case studies.

**The homepage says REISift is CURRENT.** The bio block reads "CURRENT /
REISIFT / Lead Designer". The About page says "(2020-2025)" and the Sift case
study says Dataflik acquired it in July 2025. So the homepage presents a role
that ended as your current one. This is the one to fix first.

**Your REISift title is three different things.** The homepage says Lead
Designer, the About page says First Designer, and the Sift case study's Role
field says Lead Designer while its Responsibilities now say first designer. Pick
one.

**Your Loadsmart title is two things.** The About page says "Senior Designer,
then Lead Designer". The case study Role field says "Squad Designer / Lead
Designer (Later)".

**The homepage and the case study give Loadsmart different names.** The homepage
card says "Carrier Loadboard: Redesigning Loadsmart's Carrier Experience". The
case study H1 says "Carrier Loadboard: Loadsmart's Redesign". The homepage
version is better. Consider making the case study match it.

**The footer "About Me" link points to `/br/about`** on all four pages, which is
the Portuguese About page. On the English site that link sends readers to the
wrong language. It should go to `/sobre`.

**Three of four social links are dead.** LinkedIn, Dribbble and Behance all
point at `#` on `/sobre`, `/work/sift` and `/work/loadsmart`. Only the homepage
has real LinkedIn and Behance URLs, and even there Dribbble is `#`. If there is
no Dribbble profile, drop the link rather than shipping a dead one.

**The Behance URL is `http://behance.net/brunoleite`**, missing https and the
www subdomain.

**Only one of four roles on the About page has dates.** REISift has
"(2020-2025)". Loadsmart, Guava and Bemind have none, so a reader cannot tell
how long you were anywhere or in what order.

**The About page's title tag is "Sobre"** while every word on it is English.
That is what shows in the browser tab and in search results. Deliberate for the
URL, maybe, but the title is doing something different from the content.

**Fixed on these two pages:** the `SIft` and `Dribble` footer typos, which were
on all four pages, and the Subjective card's icon, which shipped with empty
`width=""` and `height=""` attributes and threw two console errors on every
homepage load. CSS already sized it, so the attributes only added noise.

---

# Sift

Thirteen interview questions are applied. Five things left.

**What is `ite2.png`?** It sits under "Methodologies used" with no label and no
caption. I don't know what it shows, so I left its alt text empty rather than
describe it wrong. Tell me and I'll write it.

**Iteration 02 and the final property page are the same image file.**
`UI-Record-Overview.png` is used in both places. So the Final Design section
shows nothing new for the screen you called the most important one. Either swap
in the actual final, or drop the duplicate and let Iteration 02 stand as the
result.

**Did paying users hold through the MRR growth?** You framed the goal as
growing revenue without losing paying users, and accounts going from under 200
to 1,500 suggests they did. The page doesn't say it. One clause would.

**The headline is three abstract nouns.** "Growth Through Adaptation,
Community, and Strategic UX." None of them say what happened, and your H2 does
the job already: "Turning a List Stacker into a powerful Real Estate CRM." I
left it alone because a headline is a voice decision and you didn't ask me to
touch it.

**The Goals list has inconsistent dashes**, some leading, one trailing. Cosmetic,
but it's in the second section anyone reads.

---

# Loadsmart

**Two baselines are pixel reads, not data.** The tiles say "from under 3K" and
"from under 5%", taken from where the December end of your chart sits against
its gridlines. Hedged downward so they should be safe. Real numbers are better.

**The bidding test has no conversion delta.** You couldn't recall it, so the
copy says conversion "moved enough to justify building the real pricing
engine."

**The test ran "a few weeks."** You said one to three. Pin it down if you can.

**Put the before next to the after.** `Instant-Loads OLD VERSION 1.png` is on
the page but sits in the project meta block, nowhere near the redesigned board.
Side by side in Final Design, the "feature dry" premise proves itself instantly.

---

# Both pages

**Three sentences still appear on both, word for word.** Down from five.

- "The mobile interface wasn't a direct translation of the desktop version."
- "This approach prevented overwhelming mobile users with desktop complexity
  that didn't translate well to smaller screens."
- "Stakeholders, Customer Support, Customer Success, and Engineering."

The last is a collaborators field and fine as a repeat. The other two are the
same two-sentence mobile paragraph in both cases. Loadsmart is the one to
rewrite, since its mobile section is thinner anyway.

**The walkthrough video has no controls** (Loadsmart). Webflow background-video
atoms are autoplay, loop, muted, uncontrollable. Right for decoration, wrong for
something a viewer wants to pause.

**Heading order skips levels** on both. h1, h2, h3, h4, then h3 again under an
h4. Fixing it in Webflow means moving styles off tags onto classes.

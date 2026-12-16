# portfolio-2026

Local copies of four pages from https://brunoleite.webflow.io, mirrored so the
copy can be edited and reviewed before anything goes back into Webflow. Every
file they need is on disk, so they render with no network connection.

## Run it

```bash
python3 tools/serve.py
```

Then open http://localhost:4321. It is `python3 -m http.server` with caching
turned off, so a reload always shows the latest rebuild; the stock server lets
the browser keep serving an old copy of a page until you hard-reload. Pages live at the same paths the real site
uses, so `/`, `/sobre`, `/work/loadsmart` and `/work/sift` work here exactly as
they do in production. Asset links are root-relative, which means these pages
need the server. Opening the files directly with `file://` will not work.

http://localhost:4321/_local/ is a status page listing what is mirrored and how
far each page has been edited.

## Published site

The editorial version is the one published, at
https://brunoleitelima7.github.io/portfolio-2026/ (Portuguese under `/pt/`).
Every push to `main` runs `.github/workflows/pages.yml`, which calls
`tools/build_pages.py`. That script takes `_alt/editorial/` as committed and
moves it to the site root. It also rewrites the paths for the `/portfolio-2026`
base, and copies only the assets the pages use. It also adds the link preview tags
(Open Graph, Twitter), pointing each page at its share image in
`assets/media/og/`. `python3 tools/render_og.py` renders those images from each
page's hero, so run it again when a hero changes. Rebuild and commit the
editorial pages before pushing. To check the published copy locally:

```bash
python3 tools/build_pages.py --base /_site --out _site
```

Then open http://localhost:4321/_site/. On a custom domain the base is empty,
and the workflow picks that up from GitHub on its own.

### Analytics

The published pages send Mixpanel events from `assets/js/analytics.js`, to the
same Mixpanel project the Webflow site used. The build adds that script only
when it has a project token. The workflow passes the token, and a
`MIXPANEL_TOKEN` repository variable overrides it. The pages under `_alt/` never
carry it. Only the named events below are sent: autocapture and session
recording are off.

To see the events locally, build with any token and watch the console. On
localhost the script sends nothing. It logs each event and keeps the list in
`window.__mpEvents`:

```bash
python3 tools/build_pages.py --base /_site --out _site --mixpanel-token test
```

The events, each with `page` (home, about, sift, ...), `lang` and `automated`.
`automated` is true when the browser reports it is driven by automation
(`navigator.webdriver`, set by Playwright, Selenium, Puppeteer and many AI
browsing agents) or calls itself headless. Filter on `automated` is false to
keep bots out of a report. It does not catch a bot built to look like a
person, and crawlers that don't run JavaScript send no events at all.

| Event | Extra properties |
| --- | --- |
| Page Viewed | |
| Section Viewed | `section`, `order`, once per section per visit |
| Case Study Clicked | `case`, `location` (header, screens strip, case list, next case, footer, ...) |
| Contact Clicked | `location`, for the email buttons |
| Outbound Link Clicked | `destination` (linkedin, behance), `url`, `location` |
| Language Switched | `from`, `to` |
| Page Left | `max_scroll_pct`, `sections_seen`, `$duration`, sent each time the page goes out of sight |

## Layout

```
index.html            mirrored homepage
sobre/                mirrored About page
work/loadsmart/       mirrored case study
work/sift/            mirrored case study
work/cargosense/      case study authored here, not mirrored
work/terranode/       case study authored here, not mirrored
work/subjective/      case study authored here, not mirrored
_local/               hand-written status page, not mirrored
_alt/                 three alternative homepages, built by tools/build_home_alts.py
_ref/                 other people's pages, mirrored to read offline
assets/css/site.css   Webflow's shared stylesheet, url() paths rewritten
assets/css/fonts.css  @font-face for Google Sans Flex and Varela
assets/fonts/         woff2 files
assets/js/            jQuery, Webflow runtime chunks, gsap/ plugins
assets/media/         images, video, Lottie, shared across pages (~60 MB)
tools/                the mirrors and the per-page edits
REVIEW.md             what still needs Bruno's input
```

## Rebuild from the live site

```bash
python3 tools/mirror.py
```

This re-fetches all four pages and everything they reference. It leaves files
already downloaded alone, so a rebuild after a republish only pulls what
changed. It does not touch `_local/`, which is hand-written, or `_ref/`,
which is not part of the site.

## The pages authored here

`work/cargosense/`, `work/terranode/` and `work/subjective/` are not mirrored.
Each is composed by its own script from the classes and section icons that
site.css already ships, so they match the other case studies. Subjective is the
one exception: it adds a page-only showcase (CSS iPhone frames, colour stages,
a sticky scroll story, word-by-word headlines, after avec.ai), embedded as the
`SHOWCASE_CSS` and `SHOWCASE_JS` blocks in its build script. Rebuild them with:

```bash
python3 tools/build_cargosense.py
```

```bash
python3 tools/build_terranode.py
```

```bash
python3 tools/build_subjective.py
```

All three pull their section icons out of the mirrored Loadsmart page rather than
hardcoding the SVG paths, so run the mirror first if `work/loadsmart/` is
missing. The Webflow interaction attributes (`data-w-id`, `style="opacity:0"`,
the lottie embed) are deliberately left out, since they key to a Webflow page id
these pages do not have and would leave elements invisible.

CargoSense and TerraNode have no card in Webflow's Selected Work grid, so
`tools/fixes_home.py` builds one for each by cloning the Loadsmart card, and
`tools/fixes_common.py` adds both to the shared footer. Subjective already has
a card and a footer entry in Webflow, both pointing at `#`; the same two
modules repoint them at `/work/subjective` and swap the card's SOON tag for
IN PROGRESS. That means a mirror rebuild re-applies all of it; the entries to
make by hand in Webflow are the `AUTHORED` list and `SUBJECTIVE_LINK` pairs in
`fixes_home.py`, and the `COMMON` pair in `fixes_common.py`.

### Where the Subjective page comes from

Every claim on it is drawn from the `subjective-ios` repository: its SwiftUI
views, its SwiftData model and its onboarding copy. The screens are the app
running in the iOS simulator, in light mode, on its built-in sample data,
captured for this page and saved unframed as
`assets/media/subjective-screen-*.jpg`; the device frame and Dynamic Island are
drawn in CSS. The hero's onboarding walk, the swipe and dial steps, the
empty journal's face and onboarding step three are simulator recordings, `assets/media/subjective-clip-*.mp4`, cut with `tools/clip.swift`. The app is
unreleased, so
the page has no outcome data and says so. What still needs Bruno's answer is in
REVIEW.md.

Before the Outcome, a THE SCREENS section shows every screen on a curved,
draggable carousel, after the one on welcome.alike.page. It is one module,
`tools/screens_carousel.py` (its list of screens, CSS and JS), shared by this
page and both alt versions, each of which sets its own colours.

### Where the TerraNode page comes from

Every claim on it is drawn from two repositories, `terranode-backend` and
`terranode-android`: their product and engineering docs, their OpenSpec specs,
and the commit history. The screenshots are the running product, not mockups:
the form builder captured from the local stack, the Estilos tab from QA, the
project overview a frame of Bruno's screen recording, and the field-app and
review-queue screens still the marketing assets from `terranode-landing`. The
editorial version also plays three of those recordings,
`assets/media/terranode-clip-{overview,forms,activity}.mp4`, each with a poster
of the same name. What the page does not have is outcome
data, and it says so rather than inventing any. What still needs Bruno's answer
is in REVIEW.md.

## Alternative homepages

Three directions for the homepage, for comparison with the Webflow one. They
are not linked from the site.

- http://localhost:4321/_alt/editorial/ after mannadesign.net: warm paper,
  a large grotesk headline, mono labels, results up front and a case list.
  Under the hero, the names roll one way and a strip of fifteen images from
  the five case studies rolls the other, as on Manna: four photographed
  mockups (`assets/media/*-photo-*.jpg`) between screens and phone frames. Hovering stops the strip
  and opens a card from square to 4:3, and you can drag it. Its screens are the `STRIP` list in `tools/build_home_alts.py`.
- http://localhost:4321/_alt/personal/ after hiartem.com: a black hero with
  tilted cards, a narrow column, a dial for how you work, and your career told
  as a short story.
- http://localhost:4321/_alt/line/ after specia1ne.com: a cream page split
  by a centre hairline, the work list on a full-bleed green band with a preview
  that follows the active row, and a career timeline that draws as you scroll.

None of them uses site.css; each carries its own styles. They share the site's
typeface (Google Sans Flex, already bundled, declared with its full weight
axis), its green and its media. Every fact on them comes from the current
homepage, the About page and the five case studies. Rebuild with:

```bash
python3 tools/build_home_alts.py
```

The Subjective case study also has a version in two of those styles, linked
from the Subjective entry on each of those homepages:
http://localhost:4321/_alt/editorial/subjective/ and
http://localhost:4321/_alt/line/subjective/. The copy is the same as
/work/subjective; only the layout changes. They reuse the homepages'
stylesheets, so build them after the homepages:

```bash
python3 tools/build_subjective_alts.py
```

The editorial homepage now has a complete site behind it: every case study and
the About page have an editorial version, and they link to one another, so a
reader who starts at http://localhost:4321/_alt/editorial/ never leaves the
style.

| Page | Editorial version | Builder |
|---|---|---|
| REISift | /_alt/editorial/sift/ | `tools/build_sift_alts.py` |
| Loadsmart | /_alt/editorial/loadsmart/ | `tools/build_loadsmart_alts.py` |
| CargoSense | /_alt/editorial/cargosense/ | `tools/build_cargosense_alts.py` |
| TerraNode | /_alt/editorial/terranode/ | `tools/build_terranode_alts.py` |
| Subjective | /_alt/editorial/subjective/ | `tools/build_subjective_alts.py` |
| About | /_alt/editorial/about/ | `tools/build_about_alts.py` |

Each case keeps its original's copy word for word; only the layout changes. The
REISift and Loadsmart final designs use the same scroll story as Subjective's
check-in, and TerraNode plays Bruno's screen recordings. The links between them
come from the `EDITORIAL` map in `tools/build_home_alts.py`: any editorial page
written through its `write()` has its `/work/...` and `/sobre` links pointed at
the editorial versions, and its footer replaced by the one shared footer
(`FOOTER_COLS`): where Bruno is based, the five cases, Home and About, and his
profiles. `tools/footer_motion.py` then adds the milk carton to the footer's last
row and an entrance that follows the scroll. Each builder
borrows from the ones before it, so build in this order:

```bash
python3 tools/build_home_alts.py
```

```bash
python3 tools/build_subjective_alts.py
```

```bash
python3 tools/build_loadsmart_alts.py
```

```bash
python3 tools/build_sift_alts.py
```

```bash
python3 tools/build_cargosense_alts.py
```

```bash
python3 tools/build_terranode_alts.py
```

```bash
python3 tools/build_about_alts.py
```

### Portuguese (pt-BR)

Every editorial page has a Portuguese twin under `/_alt/editorial/pt/`, at the
same path (http://localhost:4321/_alt/editorial/pt/sift/ and so on). An EN | PT
switch in the menu of every editorial page jumps between the two versions of
the same page.

The Portuguese pages are not built by separate builders. The script below reads
each finished English page, swaps every visible string, alt text, aria label
and meta description for its translation, and points internal links at the
Portuguese pages. The translations live in `i18n/pt-BR/`, one JSON file per
page plus `common.json` for the menu and footer. They follow the vocabulary of
the live site's own `/br/` pages ("list stacking", "loadboard",
"transportadoras"), and the About page's three paragraphs are taken word for
word from the live `/br/about`. Build it after all the English pages:

```bash
python3 tools/build_editorial_pt.py
```

The build reports any string it could not find a translation for, and leaves
that string in English. After changing English copy, run `extract` to add the
new strings to the JSON files with empty translations, fill those in, then
build again:

```bash
python3 tools/build_editorial_pt.py extract
```

`tools/i18n_fill.py` lists a page's empty strings by number and fills them from
a numbered JSON file, which keeps long batches of translations lined up with
their English.

## Reference copies

`_ref/` holds pages from other people's sites, mirrored so a layout can be
resized and read offline instead of studied through screenshots. It is not part
of the portfolio: nothing links to it, and `tools/mirror.py` leaves it alone.
One page is in there so far, a case study by Maria João Abrantes. What it is
and what the mirror had to change are in `_ref/README.md`.

```bash
python3 tools/mirror_reference.py
```

## How the edits survive a rebuild

The mirror overwrites each page with whatever Webflow is serving, so the local
edits are not stored in the HTML. They live in one module per page under
`tools/` as exact old/new string pairs, and the mirror re-applies them as its
last step. That means those modules are also the list of changes to make by hand
in Webflow.

A pair that no longer matches stops the build rather than passing silently, so
if Webflow republishes with different wording you find out immediately. Shared
machinery and the CSS block are in `tools/fixes_common.py`.

## Differences from the live pages

- Google's WebFont loader is replaced by `assets/css/fonts.css`. Only the two
  families the pages actually render are bundled, Google Sans Flex and Varela.
  The live loader asks Google for ten more that nothing uses.
- The Mixpanel snippet is gone. It ran session recording at 100%, and clicking
  around a local copy has no business landing in the production project.
- No `integrity` or `crossorigin` attributes. Those hashes covered the CDN
  copies and would block the local files.
- Webflow's badge is hidden. Local copy only. On the live site the badge is tied
  to the plan, and hiding it with CSS there would break Webflow's terms.
- Copy edits, listed in the per-page fixes modules.
- The `/br` Portuguese pages are not mirrored. Links to them from the nav and
  footer will 404.

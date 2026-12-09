<p align="center">
  <img src="assets/logo/logo.png" alt="Slides logo" width="140">
</p>

<h1 align="center">Slides</h1>

<p align="center"><strong>A visual-first skill for making browser-ready presentations.</strong></p>

---

Slides helps a coding agent turn a brief, rough notes, or an existing PowerPoint
into a designed HTML deck. The agent chooses a visual system that fits the content
and audience, then builds the deck directly—no generated theme-preview round is
required.

> Repository: [Slides](https://github.com/zakiuhh/slides) ·
> Claude Chat: upload [`dist/slides.SKILL`](dist/slides.SKILL) ·
> AI coding agents: `npx skills add zakiuhh/slides --skill slides`

## Contents

- [What you can make](#what-you-can-make)
- [How to use it](#how-to-use-it)
- [The workflow](#the-workflow)
- [Choose a visual language](#choose-a-visual-language)
- [Design sense and taste](#design-sense-and-taste)
- [Responsive behavior](#responsive-behavior)
- [Breathing room and morphing](#breathing-room-and-morphing)
- [Theme screenshot gallery](#theme-screenshot-gallery)
- [Fixed-stage design](#fixed-stage-design-readable-everywhere)
- [Motion and transitions](#motion-and-transitions)
- [Review and share](#review-and-share)
- [Maintain the skill package](#maintain-the-skill-package)
- [Automated releases](#automated-releases)
- [Project map](#project-map)
- [Credits](#credits)
- [License](#license)

## What you can make

- **A new deck** from a topic, outline, meeting notes, research, or a draft script
- **A talk or keynote** paced for a live speaker, with concise copy and strong visual beats
- **A reading deck** with more context, comparisons, tables, and explanatory detail
- **A web version of a PowerPoint** that preserves extracted text, images, and speaker notes for the redesign process
- **An improvement pass** on an existing HTML presentation, including layout and overflow fixes
- **Interactive moments** such as theme-matched buttons, links with underline-reveal animations, navigation, tabs, expands, comparison toggles, filter chips, hotspots, and stat counters; UI controls stay invisible by default and a first-time welcome screen confirms the reader understands them before the deck begins
- **Buttery morphing motion** when it serves the content: GSAP Flip card morphs, label swaps, segmented indicators, SVG path morphs, and damped settles, added as progressive enhancement with a CSS fallback
- **Breathing room and interactive morphs** — consistent margins and a quiet zone per slide, plus click/tap/keyboard-driven morphs (card expand, toggle thumb, accordion, icon, image crop) that keep the surrounding layout still
- **A deck that fits any screen** — the 16:9 stage scales and refits on resize, rotation, zoom, and mobile viewport changes, while chrome and overlays adapt with safe-area and dynamic-height support
- **A shareable deliverable** as a browser-ready HTML file, PDF, or reviewed screenshot set

The generated deck is a single HTML file with inline CSS and JavaScript. It runs
in a browser without a framework or build step, and its slide stage scales as a
whole instead of reflowing the layout on smaller screens.

## The workflow

1. **Set the brief.** Clarify the audience, purpose, length, and whether slides
   are meant for a live talk or for reading later. Share a logo, brand guide,
   approved fonts, or colors if you have them; these are optional.
2. **Approve the storyboard.** Review a slide-by-slide plan with each slide's
   purpose, takeaway, and any planned image. Request changes before design begins.
3. **Select a visual direction.** The agent chooses one fitting theme or design
   system from the approved brief, honoring any style or brand rules you named.
4. **Build the deck.** Carry the approved story and selected style across opening,
   section, content, data, quote, and closing slides. Use one button system with
   primary, secondary, ghost, and link variants, and add tabs, accordions, toggles,
   hotspots, or counters only where they make the content clearer. Deck chrome stays
   invisible by default and appears on interaction, and a first-time welcome screen
   walks the reader through the controls and requires confirmation before the slides
   begin. Optional GSAP morphing is layered on top as progressive enhancement, and a
   separate speaker-notes companion is added when requested.
5. **Review and refine.** Inspect screenshots and motion for clipping, overlap,
   weak hierarchy, accessibility, and browser errors. Make focused revisions,
   preserving approved story and style choices unless asked to change them.
6. **Share it.** Hand over the reviewed HTML and QA status; export a PDF or deploy
   the deck only if requested.

### Try a request

```text
Use Slides to make a 10-slide product launch deck for a live audience.
The audience is design-conscious founders. Use any brand assets or guidelines
I provide. First show me a slide-by-slide storyboard and wait for my approval.
Then choose a fitting visual direction and build the full deck. Don't generate
theme-preview options unless I ask for them.
```

Other useful starts:

```text
Turn these notes into a reading-first strategy presentation.
Convert this PowerPoint to an editable web presentation.
Review this HTML deck for overflow and visual consistency, then improve it.
```

## How to use it

Choose an installation option for your tool, then use the prompt below to
start a deck. The skill guides content discovery, chooses a fitting visual
direction, and proceeds to the full deck after storyboard approval.

### Install in Claude Chat

Upload [`dist/slides.SKILL`](dist/slides.SKILL) from Claude's **Customize →
Skills** area, then enable Slides. Keep the archive intact when uploading; it
contains the complete `slides/` skill folder and supporting references.

### Install in AI coding agents

From your project directory, run:

```bash
npx skills add zakiuhh/slides --skill slides
```

Choose the coding agent when prompted. To target Claude Code directly:

```bash
npx skills add zakiuhh/slides --skill slides --agent claude-code
```

### Claude Chat — copy, paste, customize

Replace the bracketed details and send this as a chat message:

```text
Use the Slides skill and workflow from this repository:
https://github.com/zakiuhh/slides

Create a presentation about [TOPIC] for [AUDIENCE]. Its purpose is [PURPOSE],
and it should be about [NUMBER] slides. This is a [LIVE TALK / READING DECK].

Follow the skill's content discovery process. First show me a slide-by-slide
storyboard with each slide's purpose and takeaway, and wait for my approval.
Use any brand assets or guidelines I provide. Then choose one visual direction
that fits the brief and build the deck directly. Don't generate theme-preview
options unless I ask for them. Deliver a browser-ready HTML file. If
you cannot open the repository from this chat, tell me and ask me to attach
SKILL.md and the supporting files rather than guessing what they say.
```

### Claude Code — use the repository instructions

Paste this into Claude Code and replace the bracketed details:

```text
Use the Slides skill from https://github.com/zakiuhh/slides. Read SKILL.md and
load the supporting files it references when needed. If you cannot access the
repository directly, ask me for the relevant files.

Create a presentation about [TOPIC] for [AUDIENCE], for [PURPOSE], with about
[NUMBER] slides. This is a [LIVE TALK / READING DECK]. Use any brand assets or
guidelines I provide. Ask me the skill's content-discovery questions, then
propose a slide-by-slide storyboard and wait for my approval. Choose a visual
direction that fits the approved brief, then build the full deck without a
theme-preview selection round. Save the finished HTML and its assets in
./slides-output/.
```

Other coding agents can follow the same link-first approach: give them the
repository URL and ask them to read [`SKILL.md`](SKILL.md) before creating the
deck.

## Choose a visual language

There are **24 curated visual presets** in [`STYLE_PRESETS.md`](STYLE_PRESETS.md), plus
**34 optional bold design systems** in [`bold-template-pack/`](bold-template-pack/).
The agent uses the brief to select one direction and moves straight into the deck;
name a specific theme if you already know what you want. Ask for comparisons only
when you want to explore alternatives.

A few starting points:

| If you want… | Try… |
| --- | --- |
| Calm editorial structure | Coastal Ledger, Paper & Ink, or Notebook Tabs |
| Precise, technical storytelling | Arctic Signal, Swiss Modern, or Blueprint Lab |
| Distinctive, warm character | Ember Archive, Terracotta Atelier, or Mineral Study |
| A more expressive direction | Creative Voltage, Plum Observatory, or Analog Future |

The themes are design systems, not color swaps: each should have a distinct
composition and information hierarchy. Motifs should help communicate or
organize the content—not decorate every slide by default.

## Design sense and taste

Choosing a theme is only half the job. The skill also carries a design-sense
reference that keeps the deck from collapsing into "generated" defaults:

- **One focal idea per slide.** If everything is emphasized, nothing is.
- **Composition follows the content.** A claim gets a statement slide, a
  chronology gets a timeline, a comparison gets aligned columns—not the same
  card grid on every slide.
- **Restraint is the taste test.** Remove a decorative element; if the slide says
  the same thing, leave it removed.
- **Hierarchy before ornament.** Scale, spacing, alignment, and contrast do the
  work that glows and gradients are usually asked to fake.
- **Specific beats generic.** No invented metrics, quotes, logos, or destinations
  to fill a layout.

The reference also includes a slide-by-slide [review
checklist](design-review-checklist.md) and a critique mode that ranks findings by
impact: blocker, high, medium, then polish. It adapts the review method from the
`design-sense` skill for the constraints of a fixed-stage deck.

## Responsive behavior

"Responsive" in a fixed-stage deck has a precise meaning:

- **The stage fits.** The 1920×1080 canvas scales uniformly and stays centered at
  every aspect ratio—ultrawide, short laptop windows, portrait phones, and split
  screen. It letterboxes instead of reflowing slide content.
- **The chrome adapts.** Navigation, progress, the welcome screen, and editing
  overlays use fluid widths, dynamic viewport height, and safe-area insets so they
  stay reachable on notched phones.
- **Nothing is clipped.** The page never scrolls horizontally, focus rings are
  never cut off, and the current slide survives a resize or rotation.
- **Touch still works.** Controls keep comfortable targets after scaling, and no
  essential action depends on hover or precision.

The stage refits on `resize`, `orientationchange`, browser zoom, and
`visualViewport` changes, which covers mobile browser bars and on-screen
keyboards. See
[`responsive-accessibility-checklist.md`](responsive-accessibility-checklist.md)
for the verification matrix.

## Breathing room and morphing

A deck should feel composed, not packed. The skill treats space as a design
material and morphing as a way to show state change—not as decoration.

### Space that lets the content breathe

- A consistent outer margin of **96–120px** at stage size, never below 72px.
- An **8px spacing scale** reused across the deck instead of arbitrary gaps.
- One deliberate **quiet zone** per slide, so not every corner is filled.
- Whitespace targets by mode: **45–65%** for speaker-led slides, **25–40%** for
  reading-first slides.
- Body copy limited to a readable measure (30–45 characters per line), never
  stretched across the full 1920 canvas.
- A simple **breathing test**: remove about 20% of the content. If the message
  survives, keep it removed. Crowding is fixed by splitting the slide, not by
  shrinking type.

### Motion that breathes

Ambient motion is optional and deliberately quiet:

- One slow loop per slide (`6–10s`, `scale ≤ 1.018`, `translate ≤ 6px`).
- Decorative layers only—never text, controls, or the surface behind body copy.
- Paused when the slide is inactive and disabled entirely under reduced motion.

### Interactive morphing

A morph animates **one object between two real states**: the same card opening, the
same label swapping, the same indicator sliding. If two different elements change
places, that is a transition, not a morph.

| Target | Rest → active |
| --- | --- |
| Card | Summary tile → detail panel |
| Button | Idle label → "Copied" / "Following" |
| Toggle | Off thumb → on thumb |
| Accordion | Closed → open panel |
| Tabs | Indicator on one tab → another |
| Image | Wide crop → tall crop |
| Hotspot | Pin → detail popover |
| Icon | Play → pause |
| Counter | 0 → final value |

Morphs keep the layout still (Flip with `absolute: true`), run in 240–620ms with a
single ease family, are triggered by click, tap, or keyboard—never hover alone—and
apply their final state instantly when reduced motion is requested. The collapsed
state must still make sense on its own.

See [`animation-patterns.md`](animation-patterns.md#interactive-morphing) for the
recipes and [`html-template.md`](html-template.md#breathing-room-and-morphing-components)
for working components.

## Theme screenshot gallery

A few screenshots from the optional Bold Template Pack show how different
systems handle cover, content, and later slides. The images are stored locally
in [`assets/theme-screenshots/`](assets/theme-screenshots/), so the gallery
still works without loading image files from another site. Each template title
links to its original design source.

### [Soft Editorial](https://github.com/zarazhangrui/beautiful-html-templates/tree/main/templates/soft-editorial/)

<p>
  <img src="assets/theme-screenshots/soft-editorial-4.png" width="32%" alt="Soft Editorial — slide 4" />
  <img src="assets/theme-screenshots/soft-editorial-6.png" width="32%" alt="Soft Editorial — slide 6" />
  <img src="assets/theme-screenshots/soft-editorial-10.png" width="32%" alt="Soft Editorial — slide 10" />
</p>

> Warm paper, expressive Cormorant Garamond, and gentle color accents.

### [Cobalt Grid](https://github.com/zarazhangrui/beautiful-html-templates/tree/main/templates/cobalt-grid/)

<p>
  <img src="assets/theme-screenshots/cobalt-grid-1.png" width="32%" alt="Cobalt Grid — slide 1" />
  <img src="assets/theme-screenshots/cobalt-grid-3.png" width="32%" alt="Cobalt Grid — slide 3" />
  <img src="assets/theme-screenshots/cobalt-grid-5.png" width="32%" alt="Cobalt Grid — slide 5" />
</p>

> Electric cobalt, editorial type, and a graph-paper grid.

### [Vellum](https://github.com/zarazhangrui/beautiful-html-templates/tree/main/templates/vellum/)

<p>
  <img src="assets/theme-screenshots/vellum-1.png" width="32%" alt="Vellum — slide 1" />
  <img src="assets/theme-screenshots/vellum-4.png" width="32%" alt="Vellum — slide 4" />
  <img src="assets/theme-screenshots/vellum-8.png" width="32%" alt="Vellum — slide 8" />
</p>

> Deep navy, warm yellow, and restrained serif typography.

### [Blue Professional](https://github.com/zarazhangrui/beautiful-html-templates/tree/main/templates/blue-professional/)

<p>
  <img src="assets/theme-screenshots/blue-professional-1.png" width="32%" alt="Blue Professional — slide 1" />
  <img src="assets/theme-screenshots/blue-professional-6.png" width="32%" alt="Blue Professional — slide 6" />
  <img src="assets/theme-screenshots/blue-professional-8.png" width="32%" alt="Blue Professional — slide 8" />
</p>

> A restrained professional layout with paper tones and electric cobalt accents.

### [Emerald Editorial](https://github.com/zarazhangrui/beautiful-html-templates/tree/main/templates/emerald-editorial/)

<p>
  <img src="assets/theme-screenshots/emerald-editorial-1.png" width="32%" alt="Emerald Editorial — slide 1" />
  <img src="assets/theme-screenshots/emerald-editorial-3.png" width="32%" alt="Emerald Editorial — slide 3" />
  <img src="assets/theme-screenshots/emerald-editorial-6.png" width="32%" alt="Emerald Editorial — slide 6" />
</p>

> Magazine-inspired emerald, navy, and paper with a strong display serif.

### [Retro Windows](https://github.com/zarazhangrui/beautiful-html-templates/tree/main/templates/retro-windows/)

<p>
  <img src="assets/theme-screenshots/retro-windows-1.png" width="32%" alt="Retro Windows — slide 1" />
  <img src="assets/theme-screenshots/retro-windows-4.png" width="32%" alt="Retro Windows — slide 4" />
  <img src="assets/theme-screenshots/retro-windows-8.png" width="32%" alt="Retro Windows — slide 8" />
</p>

> A playful throwback to classic desktop windows and pixel-era interface chrome.

These preview images are from the MIT-licensed
[`beautiful-html-templates`](https://github.com/zarazhangrui/beautiful-html-templates)
project. Their attribution and license are included alongside the downloaded
assets.

## Fixed-stage design, readable everywhere

Slides are authored on a **1920×1080 canvas** and scale as a whole to fit the
browser. The stage stays 16:9 on phones and tablets; it letterboxes rather than
reflowing the slide content. Chrome and overlays fit fluidly around it, and the
skill calls for reduced-motion support, keyboard navigation, and layouts that fit
the selected speaking or reading density. See
[Responsive behavior](#responsive-behavior) for the rules.

## Motion and transitions

Unless you ask for a static deck, the skill adds both slide-to-slide transitions
and on-slide entrance animations. The default is a restrained 360ms cross-fade,
with content revealing in a short, deliberate sequence. The motion can be
adapted to the selected visual style, but should help guide attention—not delay
reading or decorate every element. Reduced-motion preferences disable
nonessential movement. See [`animation-patterns.md`](animation-patterns.md) for
examples and guidance.

### Interactive controls and widgets

Decks use a single token-driven control system instead of one-off styles:

- **Buttons** come in primary, secondary, ghost, and link variants, with small
  and large sizes, icon support, and full hover, focus, active, disabled, and
  pressed states. The same classes style either a `<button>` or an `<a>`, so a
  link can look like a button without losing link semantics.
- **Links** use a drawing underline that sweeps in on hover or keyboard focus
  and exits from the same side, rather than a static underline.
- **Widgets** are added only when they carry meaning: tabs with arrow-key
  navigation, accordions, comparison toggles, filter chips, image hotspots, and
  stat counters. Each widget keeps its own state, fits inside the fixed stage,
  and works with mouse, keyboard, touch, and reduced motion.

### Optional GSAP morphing

For motion that CSS handles poorly—a card expanding into a detail panel, a label
swapping inside a button, an indicator sliding between tabs, an SVG path changing
shape, or a number counting up—the skill can layer on GSAP. It is always
progressive enhancement:

- Loaded from a pinned CDN URL at the end of the document, with no build step.
- Every entry point is guarded on `window.gsap` and `prefers-reduced-motion`.
- The deck stays complete, readable, and navigable if the script is blocked or
  JavaScript is unavailable.
- Slide visibility is still owned by the CSS `.active` / `.visible` classes, so
  GSAP never becomes a requirement for showing content.

Without GSAP, interactive components still work: card and accordion states swap
instantly, and CSS handles the toggle, label, and indicator motion. GSAP adds the
in-between frames, not the behavior.

Generated presentations have no build step. Optional build-time utilities are
separate:

- PowerPoint extraction uses Python and `python-pptx`.
- PDF export uses Playwright and Chromium.
- Live deployment uses the Vercel CLI and a Vercel account.

## Review and share

### Preview QA

For an automated screenshot set, install the optional local browser tooling once
from the repository root:

```bash
npm install --no-save --no-package-lock playwright
npx playwright install chromium
node scripts/preview-qa.mjs ./my-deck/
```

The command captures every slide at 1920×1080, plus representative 1280×720,
390×844 phone, 2560×1080 ultrawide, and 1024×600 short-window views. It writes a
contact sheet and `qa-report.json` under `.frontend-slides-qa/`. At each viewport
it also checks that the stage stays fully inside the viewport, remains 16:9, and
does not introduce page scrolling. The report includes browser and layout issues,
plus an accessibility preflight for document language/title, image alt attributes,
control names, arrow-key slide navigation, reduced-motion behavior, SVG names,
small text, and contrast against confidently identified solid backgrounds.
Accessibility errors contribute to a failing exit status; small-text and
contrast findings are warnings for human review. Contrast checks intentionally
skip gradients, images, translucent colors, and other uncertain backgrounds.

Treat these results as prompts, not a complete WCAG audit. Inspect the contact
sheet yourself, check readability and color meaning in context, and manually
review cases the script cannot assess—especially text over imagery, gradients,
or layered backgrounds. Automated checks cannot judge whether a deck feels
clear, coherent, and right for its audience.

### Final review before delivery

Before treating a deck as finished or exporting/deploying it, inspect the rendered
slides and review the QA report. Check slide legibility and consistency, confirm
assets load, and test navigation and motion in a browser. Fix actionable errors;
review warnings in context and note any intentional exceptions. If Playwright is
unavailable, do a manual browser review and say so. If a later edit changes the
layout or behavior, rerun the relevant checks. Share the deck and available QA
artifacts with the user, summarize anything still unresolved, and invite
revision before optional export or deployment.

### Visual consistency pass

Review the contact sheet and compare slides with similar roles. Check that:

- **Typography:** heading and body styles use a coherent type scale and hierarchy.
- **Spacing:** margins, alignment, grid rules, and gaps follow a consistent rhythm.
- **Color:** palette choices and semantic color meanings stay stable across slides.
- **Charts:** comparable data visuals share a visual language for labels, axes,
  marks, and number formatting.
- **Motion:** transitions, easing, and entrance effects feel like one system,
  rather than unrelated effects chosen slide by slide.

Consistency does not mean every slide must look identical. Section openers,
quotes, data moments, and closing slides can intentionally shift emphasis or
layout when that change supports the storyboard. Keep recognizable design cues
across the change, and fix unexplained differences before delivery.

### Requesting revisions

For follow-up feedback, Slides makes targeted edits instead of rebuilding the
whole presentation. It preserves the approved story and visual direction for
untouched slides, reruns the relevant checks, and provides an updated review
status. A major narrative or style change may need a revised storyboard first.

### Optional speaker notes

For a live talk, ask for a separate notes companion only when it has not already
been requested or declined. When requested, `speaker-notes.md` can include
slide-by-slide speaking cues, transitions, evidence reminders, and estimated
timing for a user-provided duration. Timing is a planning estimate—not a
promise—and notes stay separate from the visible slide content.

### Export a PDF

```bash
bash scripts/export-pdf.sh ./my-deck/index.html
```

PDFs are static snapshots; animations are not preserved. For a smaller file,
add `--compact` to render at 1280×720.

### Deploy a live deck

```bash
bash scripts/deploy.sh ./my-deck/
```

The deploy helper prepares the deck and guides you through Vercel login when
needed. Review the deck and remove any QA artifacts before sharing.

## Maintain the skill package

The repository root is the source of truth; the packaged Claude Code skill
copy receives synchronized skill assets, scripts, and the bold-template pack.

```bash
py scripts/sync-plugin-package.py
py scripts/validate-repo.py
```

`validate-repo.py` checks the preset count, template-index JSON, indexed
template paths, and parity between the source files and packaged skill copy.
On macOS/Linux, use `python3` (or `python`) instead of `py`.

To rebuild the Claude Chat upload archive locally on Windows:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/package-claude-skill.ps1
```

This writes `dist/slides.SKILL` with ZIP-safe forward-slash paths.

## Automated releases

Pushing to `main` does **not** publish a release. When you want to publish,
open **Actions → Release Slides Skill → Run workflow** on `main`. The manual run
reads the semantic version from [`VERSION`](VERSION), rebuilds
[`dist/slides.SKILL`](dist/slides.SKILL) from the canonical skill files, creates
a `v<VERSION>` GitHub Release, and attaches the package. Before publishing,
[`scripts/validate-release.py`](scripts/validate-release.py) checks that the
version is newer than the latest release, required sources exist, the ZIP paths
are safe, and every packaged file matches its source. Any failed check stops the
release.

For each change, bump `VERSION` (patch by default), then commit and push to
`main`. The release description lists each commit since the previous published
release as a linked commit subject; the initial release lists all commits. If
that version already has a release, the workflow skips it.

The `.SKILL` asset is a ZIP-formatted Claude skill package with `slides/` as its
top-level directory, ready to upload in Claude Chat.

## Project map

| Path | Why it exists |
| --- | --- |
| `SKILL.md` | Workflow, design rules, fixed-stage and interaction requirements |
| `VERSION` | Semantic version used by the automatic GitHub release workflow |
| `.github/workflows/release.yml` | Creates a versioned release and attaches `dist/slides.SKILL` |
| `STYLE_PRESETS.md` | 24 curated style directions |
| `design-sense.md` | Taste principles, breathing room, composition instincts, and critique priorities |
| `design-review-checklist.md` | Slide-by-slide critique and delivery QA checklist |
| `responsive-accessibility-checklist.md` | Stage fitting, chrome, touch, keyboard, and contrast checks |
| `bold-template-pack/` | 34 optional, deeply specified design systems |
| `html-template.md` | Presentation markup, button and widget system, GSAP layer, breathing-room and morph components, and editing patterns |
| `viewport-base.css` | Required fixed-stage CSS |
| `animation-patterns.md` | Transition catalog, entrance recipes, breathing motion, interactive morphing, GSAP patterns, and reduced-motion fallbacks |
| `assets/theme-screenshots/` | Local preview images used in this README |
| `dist/slides.SKILL` | Claude Chat upload package and automatic GitHub release asset |
| `scripts/` | PPTX extraction, PDF export, deployment, visual QA, release validation, packaging, and maintenance tools |
| `plugins/frontend-slides/` | Packaged Claude Code skill assets |

## Credits

This Slides skill is a modified version of
[Zara Zhang’s Frontend Slides](https://github.com/zarazhangrui/frontend-slides).
Credit and thanks go to Zara Zhang for the original skill and design workflow.

Some template-reference screenshots are also sourced from her
[`beautiful-html-templates` gallery](https://github.com/zarazhangrui/beautiful-html-templates).
Their local copies, attribution, and MIT license notice are in
[`assets/theme-screenshots/`](assets/theme-screenshots/).

The design-sense, review, and responsive references adapt the review method from
the `design-sense` skill for the constraints of a fixed 16:9 stage.

## License

MIT. See [`LICENSE`](LICENSE).

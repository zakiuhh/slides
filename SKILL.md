---
name: slides
description: Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation, convert a PPT/PPTX to web, or create slides for a talk/pitch. Helps non-designers discover their aesthetic through visual exploration rather than abstract choices.
---

# Slides

Create zero-dependency, animation-rich HTML presentations that run entirely in the browser.

## Core Principles

1. **Zero Dependencies** — Single HTML files with inline CSS/JS. No npm, no build tools.
2. **Design from context** — Choose a cohesive visual direction from the brief, audience, content, and supplied assets. Do not add a generated-preview selection step by default.
3. **Distinctive Design** — No generic "AI slop." Every presentation must feel custom-crafted.
4. **Progressive Disclosure** — Read lightweight style indexes first. For bold templates, choose one fitting candidate from metadata, then load only that candidate's full `design.md` before generating.
5. **Fixed 16:9 Stage (NON-NEGOTIABLE)** — Every deck uses a 1920×1080 slide canvas scaled as a whole to the viewport. Slides must stay 16:9 on every screen, including phones. Do not reflow slide content to fit the device.

## Design Aesthetics

You tend to converge toward generic, "on distribution" outputs. In frontend design, this creates what users call the "AI slop" aesthetic. Avoid this: make creative, distinctive frontends that surprise and delight.

Focus on:

- Typography: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics.
- Color & Theme: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes. Draw from IDE themes and cultural aesthetics for inspiration.
- Motion: Unless the user asks for a static deck, include both intentional slide-to-slide transitions and restrained on-slide entrance animations. Use CSS for HTML, keep one consistent motion language, and let motion clarify hierarchy or pacing rather than decorate every element.
- Backgrounds: Create atmosphere and depth rather than defaulting to solid colors. Layer CSS gradients, use geometric patterns, or add contextual effects that match the overall aesthetic.

Avoid generic AI-generated aesthetics:

- Overused font families (Inter, Roboto, Arial, system fonts)
- Cliched color schemes (particularly purple gradients on white backgrounds)
- Predictable layouts and component patterns
- Cookie-cutter design that lacks context-specific character

**Theme distinctiveness check:** A theme must be more than a palette and font pairing. Give it a recognizable composition and information hierarchy that works across title, content, data, and closing slides. Use signature motifs only when they reinforce the subject or help organize information; avoid stacking decorative shorthand like gratuitous glow, particles, scan lines, glitch effects, or orbit graphics. When two themes share a mood or palette, make their layouts clearly different. Before building, ensure the chosen direction can carry a coherent deck—not just a striking cover.

Interpret creatively and make unexpected choices that feel genuinely designed for the context. Vary between light and dark themes, different fonts, different aesthetics. You still tend to converge on common choices (Space Grotesk, for example) across generations. Avoid this: it is critical that you think outside the box!

## Fixed Stage Rules

These invariants apply to EVERY slide in EVERY presentation:

- Every deck has a viewport wrapper that fills the browser window.
- Every slide is authored inside a fixed 1920×1080 stage.
- The stage scales uniformly to fit the viewport. It may letterbox/pillarbox; it must not re-layout content.
- Do not use responsive breakpoints to rearrange slide content for phones.
- Use fixed internal slide measurements at the 1920×1080 design size.
- Slide visibility must be controlled by `.active` / `.visible` using `visibility`, `opacity`, and `pointer-events` from `viewport-base.css`. Do not use `display: none` / `display: block` for slide switching; later layout classes such as `.slide-content { display: flex; }` can override them and make every slide visible at once.
- Use `clamp()` only for non-slide UI outside the stage.
- Include `prefers-reduced-motion` support; reduced-motion settings must effectively disable nonessential transitions and animations.
- Unless the user requests no motion, include a consistent slide transition plus purposeful entrance reveals; use `.active` / `.visible` state changes so transitions remain compatible with the fixed-stage controller.
- Never negate CSS functions directly (`-clamp()`, `-min()`, `-max()` are silently ignored) — use `calc(-1 * clamp(...))` instead

**When generating, read `viewport-base.css` and include its full contents in every presentation.**

### Content Density Modes

Ask the user whether this is primarily a reading deck or a speaking deck, then design around that answer:

| Density mode | Best for | Design behavior |
| ------------- | -------- | --------------- |
| **Low density / speaker-led** | Public talks, keynote-style sharing, live explanation | One idea per slide, large type, strong visual hierarchy, generous negative space, 1-3 bullets max, more slides if needed |
| **High density / reading-first** | Reports, handouts, async review, detailed internal docs | More self-contained slides, structured grids/tables/annotations, 4-8 bullets or 4-6 cards when readable, tighter but still intentional spacing |

Baseline limits still apply: no scrolling, no overflow, no overlapping panels, and no text below comfortable reading size. If content exceeds the selected density mode, split it into more slides instead of shrinking until it becomes cramped.

---

## Phase 0: Detect Mode

Determine what the user wants:

- **Mode A: New Presentation** — Create from scratch. Go to Phase 1.
- **Mode B: PPT Conversion** — Convert a .pptx file. Go to Phase 4.
- **Mode C: Enhancement** — Improve an existing HTML presentation. Read it, understand it, enhance. **Follow Mode C modification rules below.**

### Mode C: Modification Rules

When enhancing existing presentations, fixed-stage fitting is the biggest risk:

1. **Before adding content:** Count existing elements, check against density limits
2. **Adding images:** Fit them inside the 1920×1080 slide canvas. If slide already has max content, split into two slides
3. **Adding text:** Max 4-6 bullets per slide. Exceeds limits? Split into continuation slides
4. **After ANY modification, verify:** the slide stage remains 16:9, no text overflows its card, no panels overlap, and screenshots look correct at 1280×720 plus one phone viewport
5. **Proactively reorganize:** If modifications will cause overflow, automatically split content and inform the user. Don't wait to be asked

**When adding images to existing slides:** Move image to a new slide or reduce other content first. Never add images without checking if existing content already fills the 1920×1080 slide stage.

---

## Phase 1: Content Discovery (New Presentations)

**Ask ALL questions together** so the user fills everything out at once. If the current environment provides a native structured-question UI, use it; otherwise ask in one concise message with clearly numbered choices:

**Question 1 — Purpose** (header: "Purpose"):
What is this presentation for? Options: Pitch deck / Teaching-Tutorial / Conference talk / Internal presentation

**Question 2 — Length** (header: "Length"):
Approximately how many slides? Options: Short 5-10 / Medium 10-20 / Long 20+

**Question 3 — Content** (header: "Content"):
Do you have content ready? Options: All content ready / Rough notes / Topic only

**Question 4 — Density** (header: "Density"):
How dense should the deck feel? Options:

- "Low density / speaker-led" — Big ideas, fewer words, more visual breathing room
- "High density / reading-first" — More self-contained detail for async reading

**Do not ask about inline editing during Phase 1.** Users should not have to choose editing behavior before seeing a draft. Inline editing is a post-draft affordance: include it by default unless the user explicitly asks for a locked/export-only file.

Remember the user's density choice. It affects slide count, typography scale, amount of text per slide, layout density, and whether to favor cinematic presenter slides or self-contained reading slides.

For a live-talk deck, capture the target talk duration if the user provides one. Ask whether they want a separate speaker-notes and timing companion only if they have not already stated a preference; do not add another required discovery question for reading-first decks.

If user has content, ask them to share it. If they have a logo, brand guide, approved fonts, or palette, invite them to share those too—but do not make brand assets a prerequisite.

### Optional brand-kit intake

When the user supplies brand materials, inspect them before choosing the visual direction:

- Extract the usable logo, approved colors, font names/files, clear-space or placement rules, and any explicit do/don't guidance.
- Treat explicit brand constraints as stronger than inferred style preferences. Keep the brand recognizable without forcing the same logo or mark onto every slide.
- Preserve logo proportions and use the provided files rather than recreating a logo. If a required font is unavailable, say so and choose a close, clearly identified fallback.
- Maintain readable contrast and accessible text even when brand colors are low-contrast; use a suitable brand-approved variant or neutral surface where needed.
- Ask a concise question only when brand instructions conflict or a required asset is ambiguous. Otherwise continue without another approval gate.
- Do not invent brand colors, typography rules, or logo variants. If no kit is provided, proceed with a context-led visual direction as usual.

### Step 1.2: Image Evaluation (if images provided)

If the user selected "No images," skip image evaluation and continue to Step 1.3. The storyboard approval still applies.

If user provides an image folder:

1. **Scan** — List all image files (.png, .jpg, .svg, .webp, etc.)
2. **Inspect each image** — Use the agent's available image-understanding capability. If image reading is unavailable, use filenames/metadata and ask the user to clarify only when needed
3. **Evaluate** — For each: what it shows, USABLE or NOT USABLE (with reason), what concept it represents, dominant colors
4. **Co-design the outline** — Curated images inform slide structure alongside text. This is NOT "plan slides then add images" — design around both from the start (e.g., 3 screenshots → 3 feature slides, 1 logo → title/closing slide)
5. Carry usable image candidates and their proposed roles into Step 1.3. Do not ask for a separate outline confirmation here; Step 1.3 is the single storyboard approval gate.

**Logo use:** If a usable logo was identified, include it in the full deck's opening and other appropriate brand moments. Do not create separate style previews just to show logo treatments.

### Step 1.3: Storyboard Approval (required before design)

Before choosing the visual direction or building the deck, propose a concise slide-by-slide storyboard based on the brief, supplied content, density choice, and any usable images. This approval gate applies to new presentations and PPT conversions. Skip it only when the user has already provided an explicit, approved slide outline or asks to proceed without review.

Show one row per planned slide:

| # | Slide title / purpose | Key takeaway | Content or image role |
|---|-----------------------|--------------|-----------------------|

- Make the sequence tell a coherent story: opening/context, development/evidence, and a useful conclusion or next step where appropriate.
- Keep titles specific to the user's material. Don't invent facts to fill the outline; mark information that is missing or needs confirmation.
- Match the requested slide count and speaking/reading density. Combine or split beats as needed rather than planning an overstuffed slide.
- Identify where supplied images will be used; don't force an image onto a slide if it doesn't support the story.
- Ask one clear approval question using the available structured-question UI when possible: "Does this storyboard look right?" Offer **Approve**, **Revise**, and **Skip approval**.
- Pause until the user approves or requests revisions. Update the storyboard and reconfirm after revisions. Do not begin visual design or generate the full deck before approval.
- If the user chooses **Skip approval**, continue directly to Phase 2 without repeatedly asking for it.

---

## Phase 2: Select a visual direction

After storyboard approval, choose one visual system that best serves the deck. Proceed directly to full-deck generation; do not create separate style-preview slides or ask the user to choose among generated theme images by default.

### Selection process

1. **Honor explicit direction.** If the user names a preset, template, brand, or visual reference, use it as the primary direction.
2. **Read the brief and brand kit.** Consider audience, purpose, speaking/reading density, subject matter, supplied images, any explicit brand rules, and the storyboard's slide roles.
3. **Choose one fitting system.** Consult [STYLE_PRESETS.md](STYLE_PRESETS.md) and, when useful, the compact [bold-template-pack/selection-index.json](bold-template-pack/selection-index.json). Match mood, tone, formality, density, and suitability; treat `best_for` and `avoid_for` as guidance, not hard rules.
4. **Use custom design only when it fits better.** If the library has no strong match, create a context-specific design system following the Design Aesthetics section. Do not force a template or use generic decorative effects.
5. **Explain briefly, then proceed.** Tell the user the chosen direction and the reason in a sentence, but do not pause for style approval. The user can still request a change at any point.

If a bold template is selected, use its `preview.md` only as a lightweight written reference if useful. It is not a generated preview and is not shown as a style-choice gate. Read only the chosen template's full `design.md` in Phase 3 before generating; do not read every template's design file.

Do not generate `style-a.html`, `style-b.html`, `style-c.html`, or similar one-slide options by default. If the user explicitly asks to compare directions, offer concise written descriptions first; generate visual alternatives only when they specifically request them.

---

## Phase 3: Generate Presentation

Generate the full presentation using content from Phase 1 (text, or text + curated images) and style from Phase 2.

### Motion and transitions (required by default)

Unless the user requests a static deck, every presentation must include both a slide-to-slide transition and on-slide entrance animation. Read [animation-patterns.md](animation-patterns.md) and choose motion that supports the deck's pace and visual system.

- Use the base cross-fade from `viewport-base.css` as the restrained default. A directional transition may be used when it reinforces sequence or section changes.
- Use [animation-patterns.md](animation-patterns.md) as a broader motion catalog: vary transitions (such as push, zoom, wipe, curtain, or a subtle 3D hinge) and use complex entrances (such as masked headlines, line draws, chart builds, timelines, layered imagery, or a short multi-beat hero sequence) when they serve the story. Pick at most one signature transition and one complex entrance motif per section; keep the rest simple and consistent. Keep copy readable immediately and avoid animating every object.
- Trigger slide transitions through `.active` / `.visible` classes. Never switch slides with `display: none`; it prevents the outgoing slide from transitioning and can disrupt layout.
- Respect `prefers-reduced-motion`; the reduced-motion stylesheet must remove nonessential movement and transition delays.
- Test navigation in both directions and inspect transitions in the browser. Static screenshots are not enough to confirm timing or that the outgoing slide is layered correctly.

If images were provided, the approved storyboard already incorporates them from Step 1.3. If not, CSS-generated visuals (gradients, shapes, patterns) provide visual interest — this is a fully supported first-class path.

### Interactive elements (when they add value)

Add controls when they help the audience navigate, explore, compare, practice, or take a useful next step. Do not add interactions just for decoration. Examples include:

- Themed buttons and calls to action with working links to relevant resources, or actions that jump to another slide or section.
- Tabs, expandable details, image hotspots, data filters, comparison toggles, and short knowledge checks when they make the content easier to understand.
- Navigation and playback controls that fit the deck's existing presentation flow.

Treat controls as part of the selected theme's component grammar: match its typography, palette, shapes, spacing, icon style, and motion. Give interactive controls clear hover, focus, active, selected, and disabled states as applicable. Never rely on hover alone; interactions must also work with touch and keyboard.

Use semantic links for navigation and buttons for in-page actions. Make every control do what its label promises; do not create decorative or nonfunctional buttons. Use only URLs supplied by the user or verified from a trusted source—never invent destinations. Give controls accessible names, visible keyboard focus, and appropriate ARIA state for expandable or selectable content. Avoid conflicts between control shortcuts and the deck's slide-navigation keys.

Keep interactions inside the fixed 1920×1080 stage without causing reflow, overflow, or overlap. Make controls easy to identify and operate after the stage scales down, and avoid hover-only or precision-only interactions. Respect reduced-motion preferences. During final QA, test each control with mouse, keyboard, and touch-sized viewport where applicable, and verify all links and state changes work.

#### Buttons and link underline animations

Use themed buttons for calls to action and in-page navigation (jump to another slide or section), and semantic `<a>` links for external resources. Match buttons to the theme's typography, palette, and radius. Give every control hover, focus, active, and disabled states; never rely on hover alone.

Style links so the underline draws in on hover instead of using a static `text-decoration: underline`:

```css
.deck-link {
    position: relative;
    text-decoration: none;
    color: var(--accent);
    font-weight: 600;
    white-space: nowrap;
}
.deck-link::after {
    content: "";
    position: absolute;
    left: 0;
    bottom: -3px;
    width: 0;
    height: 2px;
    background: var(--accent);
    transition: width 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}
.deck-link:hover::after,
.deck-link:focus-visible::after {
    width: 100%;
}
@media (prefers-reduced-motion: reduce) {
    .deck-link::after { transition: none; }
    .deck-link:hover::after,
    .deck-link:focus-visible::after { width: 100%; transition: none; }
}
```

Use `<a class="deck-link" href="..." target="_blank" rel="noopener">` for links the user supplied or verified, and `<button type="button">` for actions that change the deck (for example, jumping to a slide). Never invent link destinations.

#### Invisible UI controls

Deck chrome — navigation arrows, progress, page counter — lives outside the 1920×1080 stage and should be invisible by default so it never competes with slide content. Controls appear only when the user interacts (pointer move, key press, or tap) and fade back out after a short delay.

```css
.deck-controls {
    position: fixed;
    left: 50%;
    bottom: 22px;
    transform: translateX(-50%);
    z-index: 1000;
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.35s ease;
}
.deck-controls.show {
    opacity: 1;
    pointer-events: auto;
}
.deck-controls.hide {
    opacity: 0;
    pointer-events: none;
}
```

The controller toggles `.show` on any pointer, keyboard, or touch activity and starts a ~2.5s timer to re-hide. Touch devices keep controls visible briefly on tap. Reduced-motion users still see the controls; only the fade timing shortens.

#### First-time welcome screen (first visit only)

Show a welcome screen before the slide deck the first time someone opens the presentation. It explains the invisible UI controls, keyboard navigation, and interactive links, and requires an explicit confirmation before the deck becomes visible. After the first confirmation, the welcome screen is suppressed on later visits.

Store the "seen" state in `localStorage` under the key `slides-welcome-seen`. The overlay sits outside the slide stage so it never affects the fixed 1920×1080 canvas or slide layout.

```html
<div id="welcomeScreen" class="welcome-screen">
    <div class="welcome-card">
        <h2>Welcome</h2>
        <p>Navigation is invisible by default. Move your mouse, press a key, or tap to reveal the controls.</p>
        <p>Use the arrow keys, Space, or the on-screen arrows to move between slides. Underlined links open resources.</p>
        <button id="welcomeConfirm" type="button">I have read this — start the presentation</button>
    </div>
</div>
```

```css
.welcome-screen {
    position: fixed;
    inset: 0;
    z-index: 10000;
    background: var(--slide-bg, #fff);
    display: flex;
    align-items: center;
    justify-content: center;
}
.welcome-screen.hidden {
    display: none;
}
.deck-viewport {
    visibility: hidden;
}
.deck-viewport.ready {
    visibility: visible;
}
```

```javascript
const welcomeScreen = document.getElementById('welcomeScreen');
const welcomeConfirm = document.getElementById('welcomeConfirm');
const deckViewport = document.querySelector('.deck-viewport');

if (!localStorage.getItem('slides-welcome-seen')) {
    welcomeScreen.classList.remove('hidden');
} else {
    deckViewport.classList.add('ready');
}

welcomeConfirm.addEventListener('click', () => {
    localStorage.setItem('slides-welcome-seen', '1');
    welcomeScreen.classList.add('hidden');
    deckViewport.classList.add('ready');
    presentation.showSlide(0);
});
```

The welcome screen itself stays outside the fixed stage, so the 16:9 slide canvas is unaffected.

#### Knowledge-check / toggle reveal

Use a toggle-reveal for knowledge checks, quiz answers, or optional detail on content slides. A button reveals a hidden answer block without leaving the slide, so the audience stays in place.

```html
<div class="knowledge-check">
    <p class="question">What is the primary benefit of a fixed 16:9 stage?</p>
    <button type="button" class="reveal-btn" aria-controls="answer-1" aria-expanded="false">Reveal answer</button>
    <div id="answer-1" class="answer" hidden>
        Consistent layout on every screen, from desktop to phone.
    </div>
</div>
```

```css
.answer {
    margin-top: 16px;
    padding: 20px;
    background: var(--bg-secondary);
    border-left: 4px solid var(--accent);
    border-radius: 6px;
}
.answer[hidden] { display: none; }
.reveal-btn {
    background: transparent;
    border: 1px solid var(--accent);
    color: var(--accent);
    border-radius: 6px;
    padding: 10px 20px;
    cursor: pointer;
    font-family: inherit;
}
.reveal-btn:hover { background: var(--accent); color: var(--bg-primary); }
```

```javascript
document.querySelectorAll('.reveal-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const target = document.getElementById(btn.getAttribute('aria-controls'));
        const expanded = btn.getAttribute('aria-expanded') === 'true';
        btn.setAttribute('aria-expanded', String(!expanded));
        if (expanded) {
            target.setAttribute('hidden', '');
        } else {
            target.removeAttribute('hidden');
        }
    });
});
```

Keep each toggle inside the fixed 1920×1080 stage so it never overflows or reflows other content. Use `hidden` (not `display: none` on slides themselves) so slide switching still relies on `.active` / `.visible`.

#### Progress indicator (invisible by default)

A thin bottom progress bar shows the reader's position through the deck. Like the other UI chrome, it stays invisible until the user interacts, then fades back out.

```html
<div class="deck-controls">
    <div class="progress-track">
        <div id="progressFill" class="progress-fill"></div>
    </div>
    <span class="progress-text" id="progressText">1 / 5</span>
</div>
```

```css
.progress-track {
    position: relative;
    width: 320px;
    height: 4px;
    background: rgba(255, 255, 255, 0.15);
    border-radius: 2px;
    overflow: hidden;
}
.progress-fill {
    position: absolute;
    inset: 0;
    width: 0;
    height: 100%;
    background: var(--accent);
    transition: width 0.3s ease;
}
.progress-text {
    margin-top: 8px;
    font-size: 14px;
    color: var(--text-secondary);
}
@media (prefers-reduced-motion: reduce) {
    .progress-fill { transition: none; }
}
```

```javascript
function updateProgress() {
    const total = presentation.slides.length;
    const current = presentation.currentSlide + 1;
    const fill = document.getElementById('progressFill');
    const text = document.getElementById('progressText');
    if (fill && text) {
        fill.style.width = `${(current / total) * 100}%`;
        text.textContent = `${current} / ${total}`;
    }
}

// Call updateProgress() inside showSlide() after toggling active/visible,
// and once on init so the first slide reports correctly.
```

Keep the progress bar outside the slide stage so it never affects the 1920×1080 canvas. Pair it with the invisible controls so it appears on interaction and fades with them.

#### Theme toggle (light/dark)

A small toggle lets the reader switch between a dark and light theme. The choice persists in `localStorage` and is applied to the root CSS variables so the whole stage recolors without reflow.

```html
<button type="button" id="themeToggle" class="theme-toggle" aria-label="Toggle dark mode" aria-pressed="false">����</button>
```

```css
:root {
    --theme-bg: #0a0f1c;
    --theme-text: #ffffff;
    --theme-secondary: #9ca3af;
}
[data-theme="light"] {
    --theme-bg: #f7f5f0;
    --theme-text: #111827;
    --theme-secondary: #4b5563;
}
.deck-viewport { background: var(--theme-bg); }
.deck-stage { background: var(--theme-bg); }
.slide { background: var(--theme-bg); color: var(--theme-text); }
```

```javascript
const themeToggle = document.getElementById('themeToggle');
const savedTheme = localStorage.getItem('slides-theme');
if (savedTheme) {
    document.documentElement.setAttribute('data-theme', savedTheme);
    themeToggle.setAttribute('aria-pressed', savedTheme === 'light');
}
themeToggle.addEventListener('click', () => {
    const isLight = document.documentElement.getAttribute('data-theme') === 'light';
    const next = isLight ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('slides-theme', next);
    themeToggle.setAttribute('aria-pressed', String(next === 'light'));
});
```

Place the toggle inside `.deck-controls` so it appears with the other invisible controls. Because it only swaps CSS variables, the fixed 1920×1080 stage and slide layout stay unchanged.

#### Embedded media controls

When a slide contains `<video>` or `<audio>`, provide play/pause controls and automatically pause media when navigating away, so audio does not bleed across slides.

```html
<video class="slide-media" controls src="assets/intro.mp4" poster="assets/intro-poster.jpg"></video>
<button type="button" class="media-pause" data-target="slide-media">Pause media</button>
```

```css
.slide-media {
    max-width: 100%;
    max-height: 70vh;
    border-radius: 8px;
    display: block;
    margin: 0 auto;
}
.media-pause {
    background: var(--accent);
    color: var(--bg-primary);
    border: none;
    border-radius: 6px;
    padding: 10px 20px;
    cursor: pointer;
    font-family: inherit;
    font-weight: 600;
}
.media-pause:hover { opacity: 0.9; }
```

```javascript
function pauseAllMedia() {
    document.querySelectorAll('video, audio').forEach(media => {
        if (!media.paused) media.pause();
    });
}

// Call pauseAllMedia() inside showSlide() before toggling the active slide,
// so media stops when the reader moves to the next slide.
```

Keep media and its controls inside the fixed 1920×1080 stage so they scale with the deck and never overflow. The automatic pause on navigation respects the reader's focus and prevents overlapping audio.

Apply the user's density choice throughout the deck:

- **Low density / speaker-led:** Use more slides with fewer ideas per slide. Favor large headings, short phrases, visual metaphors, section beats, quote/statement slides, and presenter-friendly pacing.
- **High density / reading-first:** Make slides more self-contained. Use structured grids, comparison tables, annotated diagrams, captions, and concise explanatory copy. Keep hierarchy strong so it feels designed, not like a document pasted onto slides.

If the user's stated needs are mixed, choose the closer of the two modes instead of inventing a middle option: live audience persuasion defaults low-density; async circulation or detailed review defaults high-density.

Never let high density become visual clutter. If a high-density slide starts to overflow, split it or redesign it into a clearer structure.

### Optional speaker notes and rehearsal timing

Create speaker notes only when requested or accepted by the user. Keep them separate from visible slide copy: save a companion `speaker-notes.md` beside the HTML deck, with entries keyed by slide number and title. For each slide, include a concise speaking cue, useful transition, and any evidence, pronunciation, or caveat the presenter should remember. Do not turn notes into a verbatim script unless asked.

If the user provides a target duration, estimate per-slide timing and total runtime from the actual notes and intended speaking pace. Label the timing as an estimate, leave room for pauses and audience interaction, and flag when the outline is unlikely to fit instead of rushing or deleting important ideas silently. Never invent source details or facts for notes; mark missing support as a prompt for the presenter. Keep the HTML self-contained and deliver the notes as an optional companion file.

If Phase 2 selected a bold template from `bold-template-pack`, read that one template's full `design.md` before generating. Do not read the other bold templates. Treat `design.md` as the design recipe:

- Preserve its fonts, palette, decorative vocabulary, spacing rhythm, and component grammar.
- Generate the final deck as a fixed 1920×1080 stage scaled uniformly to the viewport, regardless of whether the source template originally used `deck-stage.js` or viewport-fluid CSS.
- Treat viewport-fluid values in `design.md` as design proportions to translate into 1920×1080 stage coordinates. Do not keep them as live viewport reflow rules in the final deck.
- Keep the output as a single self-contained Frontend Slides HTML file.
- Do not copy demo slide content or mimic the source template too literally.
- Use `template.html` only as a last-resort implementation reference for the selected template.
- After generating, verify both content overflow and panel overlap in rendered browser screenshots. `scrollHeight` checks alone are not enough because grid panels can visually cover each other.
- When Node.js and Playwright are available, run `node scripts/preview-qa.mjs <deck.html-or-folder>` and inspect the generated contact sheet. Review every slide at 1920×1080 plus representative 1280×720 and phone-sized captures. Fix browser errors, missing local assets, clipping, and overlap before delivery. The automated warnings are prompts to inspect, not proof of visual defects.
- Treat the report's accessibility findings as a preflight, not a complete WCAG audit. Fix errors such as missing document language/title, image alt attributes, unnamed controls, broken arrow-key slide navigation, or motion that remains active under reduced-motion settings. Review warnings for SVG naming, text under 18px, and low contrast; the contrast estimate only covers colors on identifiable opaque solid backgrounds, so check gradient, image, translucent, and layered backgrounds manually.
- Review text size and contrast in context: small labels can be intentional, but body copy and key information must remain comfortably readable. Confirm captions, diagrams, and color-coded meaning are understandable without relying on color alone. Address warnings or record why an exception is appropriate before delivery.
- If Playwright is unavailable, open the deck in a browser and inspect every slide manually at presentation size and a phone viewport; do not skip visual verification.

If Phase 2 selected a custom visual direction, define its fonts, palette, spacing rhythm, grid logic, and component grammar before generating. Apply the same system across the full deck, designing missing layouts from that system rather than switching to an unrelated preset or template.

**Before generating, read these supporting files:**

- [html-template.md](html-template.md) — HTML architecture and JS features
- [viewport-base.css](viewport-base.css) — Mandatory CSS (include in full)
- [animation-patterns.md](animation-patterns.md) — Animation reference for the chosen feeling

**Key requirements:**

- Single self-contained HTML file, all CSS/JS inline
- Include the FULL contents of viewport-base.css in the `<style>` block
- Use fonts from Fontshare or Google Fonts — never system fonts
- Add detailed comments explaining each section
- Every section needs a clear `/* === SECTION NAME === */` comment block

---

## Phase 4: PPT Conversion

When converting PowerPoint files:

1. **Extract content** — Run `python scripts/extract-pptx.py <input.pptx> <output_dir>` (install python-pptx if needed: `pip install python-pptx`)
2. **Confirm extracted material** — Present slide titles, content summaries, image counts, and notes for confirmation
3. **Approve storyboard** — Propose a slide-by-slide redesign outline that respects the original narrative and content; use Step 1.3 and wait for approval before visual design
4. **Select visual direction** — Proceed to Phase 2; choose one fitting style from the approved content and proceed without a preview-selection pause
5. **Generate HTML** — Convert to the chosen style, preserving confirmed text, images (from assets/), slide order, and speaker notes (as HTML comments)

---

## Phase 5: Final Review & Delivery

### Required final review gate

Before calling a deck finished or offering export/deployment, perform a final review of the actual rendered output:

1. **Inspect the deck** — Review every slide at presentation size and the generated contact sheet. Check representative landscape and phone-sized captures for clipped text, overlap, visual hierarchy, consistency, and legibility. Verify images load and navigation/animations behave in a browser.
2. **Resolve QA findings** — Fix browser errors, missing assets, layout defects, and accessibility errors. Review accessibility warnings in context; when a warning is intentionally retained, note why it is acceptable. If a content, layout, interaction, or motion change is made, rerun the relevant checks and inspect affected slides again.
3. **Be transparent about coverage** — Never say automated or visual QA passed unless it was run. If Playwright is unavailable, report that and do the manual browser review; if neither can be done, identify review as outstanding rather than implying completion.
4. **Show the user the result** — Share the HTML deck and, when available, the contact sheet and `qa-report.json`. Summarize what was checked, any unresolved warnings, and any limitations. Invite revisions or confirmation before proceeding with optional export or deployment.

### Revision loop

When the user requests changes after seeing a draft:

1. Classify the feedback as a local slide edit, a deck-wide visual/content adjustment, or a structural story change. Ask a concise clarifying question only if the request is ambiguous or contradictory.
2. Preserve the approved storyboard and style choices for unrelated slides. Make the smallest set of changes that fully addresses the feedback; do not regenerate the entire deck for a local edit.
3. If the requested change materially alters the narrative, slide count, or approved visual direction, summarize that impact and confirm the revised plan unless the user explicitly asks you to proceed without another approval.
4. Recheck the changed slides. Rerun full-deck QA for shared CSS, navigation, animation, or other deck-wide changes; update the contact sheet and report when their results are stale.
5. Hand back the revised deck with a brief summary of what changed and the current review status. Keep previous findings visible until verified fixed.

### Deliver the deck

1. **Clean up** — Delete `.frontend-slides/slide-previews/` if it exists
2. **Open** — Use `open [filename].html` to launch in browser
3. **Summarize** — Tell the user:
   - File location, style name, slide count, and any supporting asset folder
   - Navigation: Arrow keys, Space, swipe/tap if enabled
   - Review status: what was inspected, where the QA artifacts are, and any unresolved findings
   - How to customize: `:root` CSS variables for colors, font link for typography, `.reveal` class for animations
   - Inline text editing is available: Hover top-left corner or press E to enter edit mode, click any text to edit, Ctrl+S to save
   - Offer the natural post-draft actions: ask for revisions, edit text directly in the browser, or export/share

---

## Phase 6: Share & Export (Optional)

After delivery, **ask the user:** _"Would you like to share this presentation? I can deploy it to a live URL (works on any device including phones) or export it as a PDF."_

Options:

- **Deploy to URL** — Shareable link that works on any device
- **Export to PDF** — Universal file for email, Slack, print
- **Both**
- **No thanks**

If the user declines, stop here. If they choose one or both, proceed below.

### 6A: Deploy to a Live URL (Vercel)

This deploys the presentation to Vercel — a free hosting platform. The link works on any device (phones, tablets, laptops) and stays live until the user takes it down.

**If the user has never deployed before, guide them step by step:**

1. **Check if Vercel CLI is installed** — Run `npx vercel --version`. If not found, install Node.js first (`brew install node` on macOS, or download from https://nodejs.org).

2. **Check if user is logged in** — Run `npx vercel whoami`.
   - If NOT logged in, explain: _"Vercel is a free hosting service. You need an account to deploy. Let me walk you through it:"_
     - Step 1: Ask user to go to https://vercel.com/signup in their browser
     - Step 2: They can sign up with GitHub, Google, email — whatever is easiest
     - Step 3: Once signed up, run `vercel login` and follow the prompts (it opens a browser window to authorize)
     - Step 4: Confirm login with `vercel whoami`
   - Wait for the user to confirm they're logged in before proceeding.

3. **Deploy** — Run the deploy script:

   ```bash
   bash scripts/deploy.sh <path-to-presentation>
   ```

   The script accepts either a folder (with index.html) or a single HTML file.

4. **Share the URL** — Tell the user:
   - The live URL (from the script output)
   - That it works on any device — they can text it, Slack it, email it
   - To take it down later: visit https://vercel.com/dashboard and delete the project
   - The Vercel free tier is generous — they won't be charged

**⚠ Deployment gotchas:**

- **Local images/videos must travel with the HTML.** The deploy script auto-detects files referenced via `src="..."` in the HTML and bundles them. But if the presentation references files via CSS `background-image` or unusual paths, those may be missed. **Before deploying, verify:** open the deployed URL and check that all images load. If any are broken, the safest fix is to put the HTML and all its assets into a single folder and deploy the folder instead of a standalone HTML file.
- **Prefer folder deployments when the presentation has many assets.** If the presentation lives in a folder with images alongside it (e.g., `my-deck/index.html` + `my-deck/logo.png`), deploy the folder directly: `bash scripts/deploy.sh ./my-deck/`. This is more reliable than deploying a single HTML file because the entire folder contents are uploaded as-is.
- **Filenames with spaces work but can cause issues.** The script handles spaces in filenames, but Vercel URLs encode spaces as `%20`. If possible, avoid spaces in image filenames. If the user's images have spaces, the script handles it — but if images still break, renaming files to use hyphens instead of spaces is the fix.
- **Redeploying updates the same URL.** Running the deploy script again on the same presentation overwrites the previous deployment. The URL stays the same — no need to share a new link.

### 6B: Export to PDF

This captures each slide as a screenshot and combines them into a PDF. Perfect for email attachments, embedding in documents, or printing.

**Note:** Animations and interactivity are not preserved — the PDF is a static snapshot. This is normal and expected; mention it to the user so they're not surprised.

1. **Run the export script:**

   ```bash
   bash scripts/export-pdf.sh <path-to-html> [output.pdf]
   ```

   If no output path is given, the PDF is saved next to the HTML file.

2. **What happens behind the scenes** (explain briefly to the user):
   - A headless browser opens the presentation at 1920×1080 (standard widescreen)
   - It screenshots each slide one by one
   - All screenshots are combined into a single PDF
   - The script needs Playwright (a browser automation tool) — it will install automatically if missing

3. **If Playwright installation fails:**
   - The most common issue is Chromium not downloading. Run: `npx playwright install chromium`
   - If that fails too, it may be a network/firewall issue. Ask the user to try on a different network.

4. **Deliver the PDF** — The script auto-opens it. Tell the user:
   - The file location and size
   - That it works everywhere — email, Slack, Notion, Google Docs, print
   - Animations are replaced by their final visual state (still looks great, just static)

**⚠ PDF export gotchas:**

- **First run is slow.** The script installs Playwright and downloads a Chromium browser (~150MB) into a temp directory. This happens once per run. Warn the user it may take 30-60 seconds the first time — subsequent exports within the same session are faster.
- **Slides must use `class="slide"`.** The export script finds slides by querying `.slide` elements. If the presentation uses a different class name, the script will report "0 slides found" and fail. All presentations generated by this skill use `.slide`, so this only matters for externally-created HTML.
- **Local images must be loadable via HTTP.** The script starts a local server and loads the HTML through it (so Google Fonts and relative image paths work). If images use absolute filesystem paths (e.g., `src="/Users/name/photo.png"`) instead of relative paths (e.g., `src="photo.png"`), they won't load. Generated presentations always use relative paths, but converted or user-provided decks might not — check and fix if needed.
- **Local images appear in the PDF** as long as they are in the same directory as (or relative to) the HTML file. The export script serves the HTML's parent directory over HTTP, so relative paths like `src="photo.png"` resolve correctly — including filenames with spaces. If images still don't appear, check: (1) the image files actually exist at the referenced path, (2) the paths are relative, not absolute filesystem paths like `/Users/name/photo.png`.
- **Large presentations produce large PDFs.** Each slide is captured as a full 1920×1080 PNG screenshot. An 18-slide deck can produce a ~20MB PDF. If the PDF exceeds 10MB, ask the user: _"The PDF is [size]. Would you like me to compress it? It'll look slightly less sharp but the file will be much smaller."_ If yes, re-run the export with the `--compact` flag:
  ```bash
  bash scripts/export-pdf.sh <path-to-html> [output.pdf] --compact
  ```
  This renders at 1280×720 instead of 1920×1080, typically cutting file size by 50-70% with minimal visual difference.

---

## Supporting Files

| File                                               | Purpose                                                              | When to Read              |
| -------------------------------------------------- | -------------------------------------------------------------------- | ------------------------- |
| [STYLE_PRESETS.md](STYLE_PRESETS.md)               | 24 curated visual presets with colors, fonts, and signature elements | Phase 2 (visual direction) |
| [bold-template-pack/selection-index.json](bold-template-pack/selection-index.json) | Compact bold template metadata for candidate selection | Phase 2 (visual direction) |
| [bold-template-pack/templates/*/preview.md](bold-template-pack/templates/) | Optional written style summaries for explicitly requested comparisons | Phase 2 only when useful |
| [bold-template-pack/templates/*/design.md](bold-template-pack/templates/) | Full design recipe for the one selected bold template | Phase 3 before generation |
| [viewport-base.css](viewport-base.css)             | Mandatory fixed-stage CSS — copy into every presentation             | Phase 3 (generation)      |
| [html-template.md](html-template.md)               | HTML structure, JS features, code quality standards                  | Phase 3 (generation)      |
| [animation-patterns.md](animation-patterns.md)     | CSS/JS animation snippets and effect-to-feeling guide                | Phase 3 (generation)      |
| [scripts/extract-pptx.py](scripts/extract-pptx.py) | Python script for PPT content extraction                             | Phase 4 (conversion)      |
| [scripts/deploy.sh](scripts/deploy.sh)             | Deploy slides to Vercel for instant sharing                          | Phase 6 (sharing)         |
| [scripts/export-pdf.sh](scripts/export-pdf.sh)     | Export slides to PDF                                                 | Phase 6 (sharing)         |
| [scripts/preview-qa.mjs](scripts/preview-qa.mjs) | Capture rendered slides and report browser, layout, and accessibility preflight findings | Phase 3 (visual QA) |

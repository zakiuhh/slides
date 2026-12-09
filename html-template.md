# HTML Presentation Template

Reference architecture for generating slide presentations. Every presentation follows a fixed 16:9 stage model: slides are authored at 1920×1080 and the whole stage scales to fit the browser window.

## Base HTML Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Presentation Title</title>

    <!-- Fonts: use Fontshare or Google Fonts — never system fonts -->
    <link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=...">

    <style>
        /* ===========================================
           CSS CUSTOM PROPERTIES (THEME)
           Change these to change the whole look
           =========================================== */
        :root {
            /* Colors — from chosen style preset */
            --bg-primary: #0a0f1c;
            --bg-secondary: #111827;
            --text-primary: #ffffff;
            --text-secondary: #9ca3af;
            --accent: #00ffcc;
            --accent-glow: rgba(0, 255, 204, 0.3);

            /* Typography — authored at 1920×1080 stage size */
            --font-display: 'Clash Display', sans-serif;
            --font-body: 'Satoshi', sans-serif;
            --title-size: 112px;
            --subtitle-size: 34px;
            --body-size: 28px;

            /* Spacing — authored at 1920×1080 stage size */
            --slide-padding: 72px;
            --content-gap: 32px;

            /* Animation */
            --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
            --duration-normal: 0.6s;
        }

        /* ===========================================
           BASE STYLES
           =========================================== */
        * { margin: 0; padding: 0; box-sizing: border-box; }

        /* --- PASTE viewport-base.css CONTENTS HERE --- */

        /* ===========================================
           ANIMATIONS
           Trigger via .visible class on the active slide
           =========================================== */
        .reveal {
            opacity: 0;
            transform: translateY(30px);
            transition: opacity var(--duration-normal) var(--ease-out-expo),
                        transform var(--duration-normal) var(--ease-out-expo);
        }

        .slide.visible .reveal {
            opacity: 1;
            transform: translateY(0);
        }

        /* Stagger children for sequential reveal */
        .reveal:nth-child(1) { transition-delay: 0.1s; }
        .reveal:nth-child(2) { transition-delay: 0.2s; }
        .reveal:nth-child(3) { transition-delay: 0.3s; }
        .reveal:nth-child(4) { transition-delay: 0.4s; }

        /* ... preset-specific styles ... */
    </style>
</head>
<body>
    <div class="deck-viewport">
        <main class="deck-stage" id="deckStage">
            <section class="slide title-slide active">
                <h1 class="reveal">Presentation Title</h1>
                <p class="reveal">Subtitle or author</p>
            </section>

            <section class="slide">
                <div class="slide-content">
                    <h2 class="reveal">Slide Title</h2>
                    <p class="reveal">Content...</p>
                </div>
            </section>

            <!-- More slides... -->
        </main>
    </div>

    <script>
        /* ===========================================
           SLIDE PRESENTATION CONTROLLER
           =========================================== */
        class SlidePresentation {
            constructor() {
                this.slides = document.querySelectorAll('.slide');
                this.currentSlide = 0;
                this.stage = document.getElementById('deckStage');
                this.setupStageScale();
                this.setupKeyboardNav();
                this.setupTouchNav();
                this.showSlide(0);
            }

            setupStageScale() {
                const scale = () => {
                    const factor = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
                    const x = (window.innerWidth - 1920 * factor) / 2;
                    const y = (window.innerHeight - 1080 * factor) / 2;
                    this.stage.style.transform = `translate(${x}px, ${y}px) scale(${factor})`;
                };
                scale();
                window.addEventListener('resize', scale);
            }

            setupKeyboardNav() {
                // Arrow keys, Space, Page Up/Down
            }

            setupTouchNav() {
                // Touch/swipe support for mobile
            }

            showSlide(index) {
                // Stop media from the outgoing slide before switching.
                document.querySelectorAll('video, audio').forEach((media) => {
                    if (!media.paused) media.pause();
                });

                this.currentSlide = Math.max(0, Math.min(index, this.slides.length - 1));
                this.slides.forEach((slide, i) => {
                    slide.classList.toggle('active', i === this.currentSlide);
                    slide.classList.toggle('visible', i === this.currentSlide);
                });

                // Refresh the invisible progress chrome, when present.
                if (typeof window.updateProgress === 'function') window.updateProgress();
            }
        }

        // Expose the controller so widgets, buttons, and GSAP hooks can navigate.
        window.presentation = new SlidePresentation();
    </script>
</body>
</html>
```

## Required JavaScript Features

Every presentation must include:

1. **SlidePresentation Class** — Main controller with:
   - Keyboard navigation (arrows, space, page up/down)
   - Touch/swipe support
   - Mouse wheel navigation
   - Optional progress indicator or page count, kept outside the slide stage

2. **Stage Scaling** — For fixed 16:9 presentation behavior:
   - Keep all slides at 1920×1080 inside `.deck-stage`
   - Scale the whole stage with one transform
   - Letterbox/pillarbox as needed; never reflow slide content per device

3. **Optional Enhancements** (match to chosen style):
   - Custom cursor with trail
   - Particle system background (canvas)
   - Parallax effects
   - 3D tilt on hover
   - Magnetic buttons
   - Counter animations

4. **Interactive controls and widgets** (use when they carry meaning):
   - One button system with primary / secondary / ghost / link variants
   - Links that can look like buttons, and inline links with a drawing underline
   - Tabs, accordions, comparison toggles, filter chips, hotspots, stat counters
   - See "Button and Widget System" below

5. **Optional GSAP motion layer** (progressive enhancement, never required):
   - Loaded from a pinned CDN URL at the end of `<body>`
   - Guarded by `window.gsap` and `prefers-reduced-motion`
   - Used for morphing, Flip transitions, and physical settles
   - See "GSAP Motion Layer" below

6. **Inline Editing** (included by default after draft generation):
   - Edit toggle button (hidden by default, revealed via hover hotzone or `E` key)
   - Auto-save to localStorage
   - Export/save file functionality
   - See "Inline Editing Implementation" section below

## Inline Editing Implementation

Inline editing is a lightweight post-draft affordance. Do not ask the user whether they want it during the pre-generation Q&A. Include it by default unless the user explicitly asks for a locked/export-only presentation or no editing controls.

**Do NOT use CSS `~` sibling selector for hover-based show/hide.** The CSS-only approach (`edit-hotzone:hover ~ .edit-toggle`) fails because `pointer-events: none` on the toggle button breaks the hover chain: user hovers hotzone -> button becomes visible -> mouse moves toward button -> leaves hotzone -> button disappears before click.

**Required approach: JS-based hover with 400ms delay timeout.**

HTML:
```html
<div class="edit-hotzone"></div>
<button class="edit-toggle" id="editToggle" title="Edit mode (E)">✏️</button>
```

CSS (visibility controlled by JS classes only):
```css
/* Do NOT use CSS ~ sibling selector for this!
   pointer-events: none breaks the hover chain.
   Must use JS with delay timeout. */
.edit-hotzone {
    position: fixed; top: 0; left: 0;
    width: 80px; height: 80px;
    z-index: 10000;
    cursor: pointer;
}
.edit-toggle {
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.3s ease;
    z-index: 10001;
}
.edit-toggle.show,
.edit-toggle.active {
    opacity: 1;
    pointer-events: auto;
}
```

JS (three interaction methods):
```javascript
// 1. Click handler on the toggle button
document.getElementById('editToggle').addEventListener('click', () => {
    editor.toggleEditMode();
});

// 2. Hotzone hover with 400ms grace period
const hotzone = document.querySelector('.edit-hotzone');
const editToggle = document.getElementById('editToggle');
let hideTimeout = null;

hotzone.addEventListener('mouseenter', () => {
    clearTimeout(hideTimeout);
    editToggle.classList.add('show');
});
hotzone.addEventListener('mouseleave', () => {
    hideTimeout = setTimeout(() => {
        if (!editor.isActive) editToggle.classList.remove('show');
    }, 400);
});
editToggle.addEventListener('mouseenter', () => {
    clearTimeout(hideTimeout);
});
editToggle.addEventListener('mouseleave', () => {
    hideTimeout = setTimeout(() => {
        if (!editor.isActive) editToggle.classList.remove('show');
    }, 400);
});

// 3. Hotzone direct click
hotzone.addEventListener('click', () => {
    editor.toggleEditMode();
});

// 4. Keyboard shortcut (E key, skip when editing text)
document.addEventListener('keydown', (e) => {
    if ((e.key === 'e' || e.key === 'E') && !e.target.getAttribute('contenteditable')) {
        editor.toggleEditMode();
    }
});
```

## Button and Widget System

One token-driven control system covers every interactive affordance. Style `.btn` once, then switch variants and sizes with modifier classes. Links may adopt `.btn` styling, but the element must match the behavior: `<a>` navigates, `<button>` acts.

### Markup

```html
<!-- External resource: a link that looks like a button -->
<a class="btn btn--primary btn--lg" href="https://example.com" target="_blank" rel="noopener noreferrer">
    <svg class="btn__icon" aria-hidden="true" viewBox="0 0 24 24"><!-- icon --></svg>
    Open the report
    <span class="sr-only"> (opens in a new tab)</span>
</a>

<!-- In-page navigation: a button wired to data-slide-index -->
<button class="btn btn--secondary" type="button" data-slide-index="6">See the case study</button>

<!-- Low-emphasis action with a morphing label -->
<button class="btn btn--ghost" type="button" id="compareToggle" aria-pressed="false">
    <span class="btn__labels">
        <span>Compare options</span>
        <span aria-hidden="true">Hide comparison</span>
    </span>
</button>

<!-- Inline link with a drawing underline -->
<p>Read the <a class="deck-link" href="https://example.com/method">full method</a> before slide six.</p>
```

### Styles

```css
.sr-only {
    position: absolute;
    width: 1px; height: 1px;
    padding: 0; margin: -1px;
    overflow: hidden;
    clip: rect(0 0 0 0);
    white-space: nowrap;
    border: 0;
}

.btn {
    --btn-bg: transparent;
    --btn-fg: var(--text-primary);
    --btn-border: transparent;
    --btn-radius: 10px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    min-height: 64px;
    padding: 0 32px;
    border: 1px solid var(--btn-border);
    border-radius: var(--btn-radius);
    background: var(--btn-bg);
    color: var(--btn-fg);
    font: 600 22px/1 var(--font-body);
    text-decoration: none;
    cursor: pointer;
    user-select: none;
    transition: background-color .25s var(--ease-out-expo),
                color .25s var(--ease-out-expo),
                border-color .25s var(--ease-out-expo),
                transform .25s var(--ease-out-expo),
                box-shadow .25s var(--ease-out-expo);
}

.btn--primary   { --btn-bg: var(--accent); --btn-fg: var(--bg-primary); --btn-border: var(--accent); }
.btn--secondary { --btn-fg: var(--accent); --btn-border: var(--accent); }
.btn--ghost     { --btn-bg: var(--bg-secondary); --btn-border: rgba(255,255,255,.14); }
.btn--link      { min-height: auto; padding: 0; border: 0; background: none; color: var(--accent); }
.btn--sm        { min-height: 48px; padding: 0 22px; font-size: 18px; }
.btn--lg        { min-height: 76px; padding: 0 40px; font-size: 24px; }

.btn:hover              { transform: translateY(-2px); }
.btn:active             { transform: translateY(0) scale(.985); }
.btn:focus-visible      { outline: 3px solid var(--accent); outline-offset: 4px; }
.btn[disabled],
.btn[aria-disabled="true"] { opacity: .45; pointer-events: none; }

.btn__icon  { width: 22px; height: 22px; flex: none; }
.btn__arrow { transition: transform .25s var(--ease-out-expo); }
.btn--link:hover .btn__arrow { transform: translateX(6px); }

/* Label stack for GSAP morphing without layout shift */
.btn__labels { display: grid; }
.btn__labels > * { grid-area: 1 / 1; }
.btn__labels > *:last-child { opacity: 0; }

@media (prefers-reduced-motion: reduce) {
    .btn, .btn__arrow { transition: none; }
    .btn:hover { transform: none; }
}

.deck-link { position: relative; color: var(--accent); font-weight: 600; text-decoration: none; white-space: nowrap; }
.deck-link::after {
    content: "";
    position: absolute;
    left: 0; bottom: -3px;
    width: 100%; height: 2px;
    background: currentColor;
    transform: scaleX(0);
    transform-origin: right center;
    transition: transform .35s cubic-bezier(.16, 1, .3, 1);
}
.deck-link:hover::after,
.deck-link:focus-visible::after { transform: scaleX(1); transform-origin: left center; }
```

### Widgets

Build each widget as a small class with explicit state. Do not share state between slides.

```javascript
/* === TABS === */
class TabsWidget {
    constructor(root) {
        this.root = root;
        this.tabs = [...root.querySelectorAll('[role="tab"]')];
        this.panels = [...root.querySelectorAll('[role="tabpanel"]')];
        this.indicator = root.querySelector('.tabs__indicator');

        this.tabs.forEach((tab, index) => {
            tab.addEventListener('click', () => this.select(index));
            tab.addEventListener('keydown', (event) => this.onKey(event, index));
        });
        this.select(0);
    }

    onKey(event, index) {
        const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
        if (step) {
            event.preventDefault();
            this.select((index + step + this.tabs.length) % this.tabs.length, true);
        }
        if (event.key === 'Home') { event.preventDefault(); this.select(0, true); }
        if (event.key === 'End') { event.preventDefault(); this.select(this.tabs.length - 1, true); }
    }

    select(index, focus = false) {
        this.tabs.forEach((tab, i) => {
            const active = i === index;
            tab.setAttribute('aria-selected', String(active));
            tab.tabIndex = active ? 0 : -1;
            this.panels[i].hidden = !active;
        });
        if (focus) this.tabs[index].focus();
        if (this.indicator) {
            this.indicator.style.width = `${this.tabs[index].offsetWidth}px`;
            this.indicator.style.transform = `translateX(${this.tabs[index].offsetLeft}px)`;
        }
    }
}

/* === ACCORDION === */
class AccordionWidget {
    constructor(root) {
        this.items = [...root.querySelectorAll('.accordion__item')];
        this.single = root.dataset.single === 'true';
        this.items.forEach((item) => {
            const trigger = item.querySelector('.accordion__trigger');
            const panel = item.querySelector('.accordion__panel');
            trigger.addEventListener('click', () => this.toggle(item, trigger, panel));
        });
    }

    toggle(item, trigger, panel) {
        const open = trigger.getAttribute('aria-expanded') === 'true';
        if (this.single && !open) {
            this.items.forEach((other) => {
                const otherTrigger = other.querySelector('.accordion__trigger');
                const otherPanel = other.querySelector('.accordion__panel');
                otherTrigger.setAttribute('aria-expanded', 'false');
                otherPanel.hidden = true;
            });
        }
        trigger.setAttribute('aria-expanded', String(!open));
        panel.hidden = open;
    }
}

document.querySelectorAll('[data-widget="tabs"]').forEach((el) => new TabsWidget(el));
document.querySelectorAll('[data-widget="accordion"]').forEach((el) => new AccordionWidget(el));
```

Widget inventory and rules:

- Tabs: `role="tablist"` / `role="tab"` / `role="tabpanel"`, roving `tabindex`, arrow/Home/End keys.
- Accordion: `aria-expanded` on the trigger, `hidden` on the panel, optional `data-single="true"`.
- Comparison toggle: `<button aria-pressed>` that swaps two pre-rendered states; never rebuild layout mid-slide.
- Filter chips: `aria-pressed`, update a visible count, keep a reset control.
- Hotspots: numbered buttons with an accessible popover; one open at a time; dismiss with Escape.
- Stat counters: final value stays in the HTML; animate only when GSAP is available and motion is allowed.
- Every widget must fit inside the 1920×1080 stage without reflow, clipping, or overlap.
- Reset widget state on slide change unless the state is intentionally deck-wide.

## GSAP Motion Layer

GSAP is optional. The deck must remain complete with the script blocked.

```html
<!-- End of <body>, pinned version, deferred so first paint is not blocked -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/Flip.min.js" defer></script>
```

```javascript
/* === GSAP SETUP: guarded, scoped, reduced-motion aware === */
window.addEventListener('load', () => {
    if (!window.gsap) return;                       // CSS fallback already applied

    const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduceMotion) return;                       // leave final CSS states untouched

    if (window.Flip) gsap.registerPlugin(Flip);

    const deck = document.getElementById('deckStage');

    /* Card morph between collapsed and expanded states */
    document.querySelectorAll('[data-morph-card]').forEach((card) => {
        card.addEventListener('click', () => {
            const state = Flip.getState(card, { props: 'borderRadius,padding' });
            card.classList.toggle('is-expanded');
            Flip.from(state, {
                duration: .62,
                ease: 'power3.inOut',
                absolute: true,
                nested: true,
                prune: true
            });
        });
    });

    /* Per-slide entrance timeline, killed when the slide deactivates */
    const contexts = new WeakMap();

    function animateSlide(slide) {
        contexts.set(slide, gsap.context(() => {
            gsap.from(slide.querySelectorAll('.reveal'), {
                y: 28,
                opacity: 0,
                duration: .6,
                ease: 'power3.out',
                stagger: .07,
                overwrite: 'auto'
            });
        }, slide));
    }

    function resetSlide(slide) {
        const context = contexts.get(slide);
        if (context) { context.revert(); contexts.delete(slide); }
    }

    // Hook into the deck controller's slide change.
    const presentation = window.presentation;
    if (presentation) {
        const originalShow = presentation.showSlide.bind(presentation);
        presentation.showSlide = (index) => {
            resetSlide(presentation.slides[presentation.currentSlide]);
            originalShow(index);
            if (!reduceMotion) animateSlide(presentation.currentSlide);
        };
    }
});
```

Rules for the motion layer:

- Guard on `window.gsap`; if it is missing, do nothing and let CSS carry the motion.
- Keep the GSAP tween and the CSS reveal from both hiding the same element; pick one per element.
- Use `gsap.context()` and `revert()` so returning to a slide does not replay stale tweens.
- Animate `transform`, `opacity`, `filter`, and color. Use Flip for geometry.
- Do not tie slide visibility to a GSAP callback. `.active` / `.visible` still control the stage.
- Re-test with the CDN blocked and reduced motion enabled before delivery.

## Image Pipeline (Skip If No Images)

If user chose "No images" in Phase 1, skip this entirely. If images were provided, process them before generating HTML.

**Dependency:** `pip install Pillow`

### Image Processing

```python
from PIL import Image, ImageDraw

# Circular crop (for logos on modern/clean styles)
def crop_circle(input_path, output_path):
    img = Image.open(input_path).convert('RGBA')
    w, h = img.size
    size = min(w, h)
    left, top = (w - size) // 2, (h - size) // 2
    img = img.crop((left, top, left + size, top + size))
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size, size], fill=255)
    img.putalpha(mask)
    img.save(output_path, 'PNG')

# Resize (for oversized images that inflate HTML)
def resize_max(input_path, output_path, max_dim=1200):
    img = Image.open(input_path)
    img.thumbnail((max_dim, max_dim), Image.LANCZOS)
    img.save(output_path, quality=85)
```

| Situation | Operation |
|-----------|-----------|
| Square logo on rounded aesthetic | `crop_circle()` |
| Image > 1MB | `resize_max(max_dim=1200)` |
| Wrong aspect ratio | Manual crop with `img.crop()` |

Save processed images with `_processed` suffix. Never overwrite originals.

### Image Placement

**Use direct file paths** (not base64) — presentations are viewed locally:

```html
<img src="assets/logo_round.png" alt="Logo" class="slide-image logo">
<img src="assets/screenshot.png" alt="Screenshot" class="slide-image screenshot">
```

```css
.slide-image {
    max-width: 100%;
    max-height: min(50vh, 400px);
    object-fit: contain;
    border-radius: 8px;
}
.slide-image.screenshot {
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}
.slide-image.logo {
    max-height: min(30vh, 200px);
}
```

**Adapt border/shadow colors to match the chosen style's accent.** Never repeat the same image on multiple slides (except logos on title + closing).

**Placement patterns:** Logo centered on title slide. Screenshots in two-column layouts with text. Full-bleed images as slide backgrounds with text overlay (use sparingly).

---

## Code Quality

**Comments:** Every section needs clear comments explaining what it does and how to modify it.

**Accessibility:**
- Semantic HTML (`<section>`, `<nav>`, `<main>`)
- Keyboard navigation works fully
- ARIA labels where needed
- `prefers-reduced-motion` support (included in viewport-base.css)

## File Structure

Single presentations:
```
presentation.html    # Self-contained, all CSS/JS inline
assets/              # Images only, if any
```

Multiple presentations in one project:
```
[name].html
[name]-assets/
```

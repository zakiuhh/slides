# Responsive and Accessibility Checklist (Fixed-Stage Decks)

The deck has one non-negotiable rule: slides are authored at 1920×1080 and the
whole stage scales uniformly. Responsiveness therefore has two jobs:

1. **Fit the stage** to any viewport without reflowing slide content.
2. **Adapt the chrome and overlays** outside the stage to any viewport.

Keep that boundary clear. Never add a breakpoint that rearranges content inside a
slide.

---

## What responds and what does not

| Element | Responsive behavior | Never do |
| --- | --- | --- |
| `.deck-stage` | Uniform scale + centering transform | Change the 1920×1080 layout per device |
| Slide content | None; authored at stage size | Reflow columns or resize type by viewport |
| `.deck-controls` | Fluid spacing, can hide labels on narrow screens | Let controls cover slide content |
| Welcome / edit overlays | Fluid padding, scroll if taller than viewport | Clip the confirm button |
| Widgets inside slides | Sizes in stage pixels | Use `vw`/`vh` inside the stage |
| Fonts inside slides | Fixed stage sizes | `clamp()` on slide typography |

`clamp()` is allowed for chrome outside the stage. Inside the stage, use fixed
stage measurements.

---

## Stage scaling

The controller must:

- Compute `factor = Math.min(innerWidth / 1920, innerHeight / 1080)`.
- Center with `translate((innerWidth - 1920*factor)/2, (innerHeight - 1080*factor)/2)`.
- Apply `transform-origin: 0 0` and a single `scale(factor)`.
- Recalculate on `resize`, `orientationchange`, and when fonts settle.
- Clamp the factor to a sane minimum so the stage never becomes unusable.
- Keep the body locked: no page scroll, no rubber-banding, no stray overflow.

```javascript
const STAGE_W = 1920;
const STAGE_H = 1080;

function fitStage(stage) {
    const viewport = window.visualViewport;
    const width = viewport ? viewport.width : window.innerWidth;
    const height = viewport ? viewport.height : window.innerHeight;
    const factor = Math.min(width / STAGE_W, height / STAGE_H);
    const x = (width - STAGE_W * factor) / 2;
    const y = (height - STAGE_H * factor) / 2;
    stage.style.transform = `translate(${x}px, ${y}px) scale(${factor})`;
}

// Recalculate on resize, orientation change, and visual viewport changes
// (mobile browser chrome and on-screen keyboards change the usable height).
['resize', 'orientationchange'].forEach((event) => window.addEventListener(event, fitStage));
if (window.visualViewport) {
    window.visualViewport.addEventListener('resize', fitStage);
    window.visualViewport.addEventListener('scroll', fitStage);
}
```

Check these cases:

- [ ] Ultrawide (e.g. 3440×1440): pillarboxed and centered, never stretched.
- [ ] Portrait phone (390×844): letterboxed, fully visible, controls reachable.
- [ ] Short window (1024×600): the whole slide remains visible.
- [ ] Browser zoom 200%: no clipping; chrome still usable.
- [ ] Split-screen at half width: no horizontal scroll.
- [ ] Rotating a tablet mid-slide: stage refits without losing the current slide.

---

## Overflow diagnosis

There are two different overflow problems. Fix the right one.

**Inside the stage (content overflow):**

1. Identify the element whose box exceeds its parent.
2. Check fixed heights, long unbroken strings, oversized images, and grid children
   with implicit minimum widths.
3. Split the slide, reduce content, or adjust the authored layout at stage size.
4. Never fix it with a global `overflow: hidden` that hides content.

**Outside the stage (page overflow):**

1. Compare `document.documentElement.scrollWidth` with the viewport width.
2. Inspect fixed-position chrome, transforms, shadows, and overlays.
3. Constrain the offending element, not the whole document.
4. Use clipping only when nothing interactive is lost.

- [ ] No incidental horizontal scrollbar.
- [ ] Focus rings and shadows are not clipped.
- [ ] Swipe gestures do not block vertical scrolling of an overlay.

---

## Chrome and overlays

- Use `100dvh` or `visualViewport.height` instead of `100vh` for full-screen
  overlays, so mobile browser bars do not clip the confirm button.
- Respect safe-area insets on notched devices:
  `padding: max(24px, env(safe-area-inset-top))`.
- Keep the welcome card within `min(90vw, 720px)` and allow it to scroll if the
  viewport is very short.
- Hide nonessential chrome labels below ~700px wide; keep the controls usable.
- Ensure the invisible-controls reveal does not cover slide content or the click
  target that revealed it.
- Keep the edit hotzone away from the welcome confirm button.

---

## Touch targets

- After stage scaling, a 64px stage button is roughly 37px at 1280×720 and ~25px
  on a small phone. Scale up critical controls or keep them outside the stage.
- Minimum comfortable target: 44×44 CSS px for chrome; 64px stage height inside
  the deck.
- Space controls at least 12px apart so they are not mis-tapped.
- Do not require hover, long-press, or precision drag for essential actions.

---

## Keyboard and focus

- [ ] Arrow keys, Space, Page Up/Down, Home/End move between slides.
- [ ] Tab reaches every control in reading order; Enter/Space activate.
- [ ] Escape closes popovers, hotspots, and any open panel.
- [ ] Tabs use roving `tabindex` with Arrow/Home/End.
- [ ] Focus is visible on every variant and both themes.
- [ ] Focus is never trapped except inside a modal overlay, which must be
      dismissible and restore focus.
- [ ] Slide changes do not steal focus from an open widget unexpectedly.

---

## Screen readers and dynamic state

- [ ] `lang` and a meaningful `<title>` are set.
- [ ] Decorative SVGs and images are hidden; informative images have alt text.
- [ ] Icon-only buttons have `aria-label`.
- [ ] `aria-expanded`, `aria-selected`, `aria-pressed`, and `aria-controls`
      reflect real state.
- [ ] Collapsed panels are `hidden`, not just visually transparent.
- [ ] Live regions are limited to genuine status updates.
- [ ] Automatic slide advancement, if any, can be paused.
- [ ] Every slide's essential text exists in the DOM, not only in an animation.

---

## Color, contrast, and meaning

- [ ] Body text and key labels meet comfortable contrast at stage size.
- [ ] Text over imagery, gradients, and translucent panels is checked manually.
- [ ] Focus indicators are visible against both component and background.
- [ ] Status is not conveyed by hue alone.
- [ ] Disabled elements are distinguishable and remain readable.
- [ ] Both light and dark themes are verified if supported.

---

## Motion

- [ ] `prefers-reduced-motion` removes nonessential transitions and delays.
- [ ] No flashing or rapid motion; no perpetual background movement behind text.
- [ ] Ambient breathing loops are decorative, one per slide, and paused when the
      slide is inactive.
- [ ] Interactive morphs settle quickly and never move surrounding content.
- [ ] Content is readable before entrance animations finish.
- [ ] GSAP is optional; blocking the CDN leaves a complete deck.
- [ ] Animations pause or complete when a slide deactivates.
- [ ] No autoplay media with sound.

---

## Print and PDF

- [ ] Every slide prints as one 1920×1080 page.
- [ ] Chrome, controls, and overlays are hidden in print.
- [ ] Text is not left transparent by a reveal animation.
- [ ] Page breaks fall between slides, not inside them.

---

## Verification pass

| Width × height | Check |
| --- | --- |
| 320×568 | Smallest practical phone; confirm button fits |
| 390×844 | Modern phone portrait |
| 844×390 | Phone landscape; letterbox behaves |
| 1024×600 | Short laptop window |
| 1280×720 | Common projection size |
| 1920×1080 | Native stage size |
| 2560×1080 | Ultrawide pillarboxing |

For each, confirm: stage fully visible, no content clipped, controls reachable,
no horizontal scroll, focus visible, and the current slide unchanged after resize.

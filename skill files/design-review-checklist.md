# Design Review Checklist (Slide Decks)

Use this for a design critique, a substantial redesign, or the final visual QA
pass. It is a thinking aid, not a form to complete for every small fix.

Prioritize by user impact, and tie every finding to something observable.

---

## 1. First read

- [ ] Is the slide's point clear within a few seconds?
- [ ] Is there one focal element, or are several competing?
- [ ] Does the eye land in the intended order: title → evidence → takeaway?
- [ ] Is the primary action or next step obvious where one is needed?
- [ ] Does the slide work without the speaker explaining it? (For reading decks,
      it must; for speaker-led decks, the cue should still be visible.)

## 2. Composition and hierarchy

- [ ] Does the composition fit the content shape (statement, comparison,
      sequence, data, quotation, imagery)?
- [ ] Are related elements grouped by proximity rather than boxed by default?
- [ ] Do major edges align to a consistent grid and margin?
- [ ] Is the text measure comfortable at stage size?
- [ ] Is whitespace intentional, with no unexplained dead zones?
- [ ] Is there one deliberate quiet zone, rather than every corner filled?
- [ ] Is the outer margin generous (96–120px) and identical across slides?
- [ ] Is the spacing drawn from a consistent scale rather than ad hoc gaps?
- [ ] Does each group read through proximity before borders or cards?
- [ ] Are repeated slides consistent without being identical?
- [ ] Are cards used only where they clarify grouping, selection, or action?
- [ ] Is there one clear accent or emphasis, not five?
- [ ] Would removing one decorative element improve the slide?

## 3. Typography and content

- [ ] Is the type hierarchy consistent across title, content, data, and closing?
- [ ] Are heading and body sizes comfortable at 1920×1080 and after scaling?
- [ ] Does body copy meet comfortable contrast and line height?
- [ ] Do labels explain what controls do?
- [ ] Are claims, numbers, and quotes accurate and sourced?
- [ ] Do long headings wrap without colliding with badges or controls?
- [ ] Are numbers and metadata distinct without competing with the headline?

## 4. Color and surface

- [ ] Are colors drawn from the deck's tokens rather than one-off values?
- [ ] Does text meet contrast on its actual background, including gradients,
      images, and translucent panels?
- [ ] Are selected, active, disabled, success, warning, and error states distinct?
- [ ] Does the deck hold up for the people who will see it? Check the light/dark
      theme if both exist.
- [ ] Is meaning communicated with more than hue?
- [ ] Do borders and shadows clarify layering rather than decorate?

## 5. Interaction and states

- [ ] Is every interactive element recognizable as interactive?
- [ ] Are hover, focus-visible, pressed, selected, expanded, disabled, and
      loading states coherent across buttons, links, and widgets?
- [ ] Do buttons and links do exactly what their labels promise?
- [ ] Are external links real, verified, and safe to open?
- [ ] Do tabs, accordions, toggles, chips, and hotspots expose correct state?
- [ ] Does widget state reset or persist intentionally between slides?
- [ ] Is there no hover-only content and no precision-only target?
- [ ] Does media pause when leaving its slide?

## 6. Motion

- [ ] Does the transition clarify progression rather than decorate?
- [ ] Is timing short enough that copy is readable immediately?
- [ ] Is there one motion language, not unrelated effects per slide?
- [ ] Do entrance reveals use a consistent stagger and easing?
- [ ] Is ambient breathing motion limited to decorative layers, one per slide,
      paused off-screen, and subtle enough to ignore?
- [ ] Does every interactive morph change one real object between two real states?
- [ ] Do surrounding elements stay still during a morph, with focus preserved?
- [ ] Are morphs limited to 240–620ms and one ease family?
- [ ] Under reduced motion, is every final state visible with no hidden content?
- [ ] With GSAP blocked, does the deck still look intentional?
- [ ] Does the outgoing slide stay visible long enough to transition cleanly?

## 7. Fixed-stage fit (1920×1080)

- [ ] Is every slide exactly 16:9 with no content outside the stage bounds?
- [ ] Does any text overflow its card, column, or panel?
- [ ] Do panels overlap visually, even when `scrollHeight` checks pass?
- [ ] Are images and video contained and undistorted?
- [ ] Is the slide free of scrollbars and clipped focus rings?
- [ ] Does the stage stay centered at ultrawide, portrait, and short viewports?

## 8. Responsive behavior

- [ ] Does the stage scale uniformly with no reflow of slide content?
- [ ] Does it recalculate on resize, orientation change, and browser zoom?
- [ ] Does the chrome remain reachable and legible at phone scale?
- [ ] Does the welcome screen fit small screens without clipping its button?
- [ ] Are touch targets comfortable after scaling?
- [ ] Is there no page-level horizontal scroll?
- [ ] Do overlays respect safe-area insets and dynamic viewport height?

## 9. Accessibility

- [ ] Document language and title are set.
- [ ] Heading order is meaningful; decorative images are hidden.
- [ ] Every control has an accessible name and accurate state.
- [ ] Keyboard navigation works, including arrows, Space, Enter, Escape, and Tab.
- [ ] Focus is visible and not clipped; there are no keyboard traps.
- [ ] Expanded content is removed from the accessibility tree when collapsed.
- [ ] Live regions are used sparingly and only for useful updates.
- [ ] Color is never the only signal.
- [ ] Motion respects `prefers-reduced-motion`.

## 10. Consistency and storyboard fit

- [ ] Does the deck still follow the approved storyboard and slide order?
- [ ] Do section openers, content slides, data slides, and closers share cues
      without becoming identical?
- [ ] Are icon style, radii, borders, spacing, and easing consistent?
- [ ] Does the direction suit the audience rather than a generic trend?
- [ ] Were approved content, links, and brand constraints preserved?

---

## Verification matrix

Inspect the rendered deck at:

| View | Why |
| --- | --- |
| 1920×1080 | Authoring size; read every slide |
| 1280×720 | Common presentation window |
| 390×844 (portrait) | Phone; stage scale and chrome reachability |
| 2560×1080 (ultrawide) | Letterboxing and centering |
| 1024×600 (short) | Vertical fitting and control overlap |

Also re-check with reduced motion enabled and with the GSAP script blocked.

---

## Issue priority

1. **Blocker** — the story or a slide cannot be understood or operated.
2. **High** — hierarchy, readability, overflow, contrast, or navigation failure.
3. **Medium** — repetition, weak grouping, inconsistent component style.
4. **Polish** — alignment, spacing, easing, small refinements.

Record each finding as observation, impact, evidence, fix, and trade-off. Do not
claim a rendered inspection you did not perform.

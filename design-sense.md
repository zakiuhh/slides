# Design Sense & Taste for Slide Decks

Use this reference when choosing a visual direction, critiquing a deck, or making
a deck feel designed rather than generated. It is adapted for the fixed 16:9
slide model: composition and taste are decided at the 1920×1080 stage size, while
responsiveness applies to the stage scale and the chrome outside it.

Taste is not decoration. It is judgment about what to emphasize, what to remove,
and what to make consistent.

---

## 1. The four questions before design

Answer these internally before choosing fonts or colors:

1. **Purpose** — What must the audience understand, decide, or do after this deck?
2. **Audience** — What do they already know, and what tone earns their attention?
3. **Hierarchy** — What is read first, second, and last on a typical slide?
4. **One idea** — What is the single point of each slide?

If two slides answer the same question, merge them. If one slide answers three,
split it.

---

## 2. What taste looks like

| Signal of taste | Signal of generation |
| --- | --- |
| One focal element per slide | Every element styled with equal emphasis |
| Type scale chosen for the content | Random sizes that "look big" |
| Color used semantically | Accent sprinkled on everything |
| Whitespace creates pace | Empty space appears accidental |
| Composition changes with the story | Same card grid on every slide |
| Motion clarifies sequence | Motion decorates every element |
| Details align to a grid | Elements almost align |
| Few, deliberate effects | Glow + gradient + particles + scanlines |
| Copy is specific and sourced | Filler phrases and invented claims |

**The restraint test:** remove one decorative element. If the slide communicates
the same thing, it should probably stay removed.

---

## 3. Composition instincts

Choose a composition because the content has that shape, not because it is easy.

| Content shape | Composition | Watch for |
| --- | --- | --- |
| A claim or turning point | Full-slide statement, one line, generous field | Do not bury it under a subtitle and three badges |
| Cause and effect, before/after | Editorial split with a clear seam | Keep both sides legible at stage scale |
| A process or chronology | Horizontal timeline with numbered nodes | Do not imply strict order when steps are optional |
| Comparison | Two-column or table with aligned attributes | Do not force tiny columns; reduce attributes instead |
| A hierarchy of ideas | Layered stack with one elevated tier | Vary size by meaning, not by decoration |
| A single object or image | Focal panel with a narrow caption column | Keep the caption readable, not a caption strip |
| A set of parallel items | Open list or bento, grouped by proximity | Do not card-wrap everything |
| A number that matters | Oversized figure plus one sentence of context | Label the unit and the source |
| A quotation | Large type, attribution set apart, quiet field | Avoid adding ornament around a good quote |
| A section change | Divider slide with one motif and a clear label | Do not repeat the title slide verbatim |

**Decision rule:** the simplest composition that makes the information obvious
wins. Interaction is not a substitute for hierarchy.

---

## 4. Typography taste

- Define a small hierarchy and hold it: display, section heading, body, label,
  metadata. Four or five roles are enough.
- Pick fonts with a point of view that matches the subject. Avoid default
  system stacks and the overused "safe" choices.
- Set the type scale at 1920×1080, then let the stage scale it. Do not change
  font sizes with viewport breakpoints.
- Give headings room. A display line needs more surrounding space than body copy.
- Keep body copy at a comfortable reading size and line height; a deck is read
  at a distance and on phones.
- Do not set long paragraphs in all caps or with tight tracking.
- Check wrapping at real content lengths, not placeholder text. A headline that
  needs three lines is a copy problem before it is a type problem.
- Use weight and color for hierarchy before adding rules, boxes, or underlines.

---

## 5. Color and surface taste

- Commit to a dominant field, a text scale, and one or two accents. Even
  distribution of color reads as indecision.
- Name tokens semantically: background, surface, text, muted text, border,
  accent, accent-strong, success, warning, danger.
- Check contrast on the actual surface, including image and gradient overlays.
  Text over a busy image needs a scrim or a quieter area.
- Do not use color alone to encode meaning; pair it with label, shape, or icon.
- Use borders and shadows to separate layers that genuinely sit at different
  depths. Do not simulate hierarchy with glow.
- Test the palette in the values the deck actually uses: large display type,
  small labels, thin rules, and disabled states.
- If a light and dark theme exist, both must be intentional. A mechanically
  inverted palette usually loses hierarchy.

---

## 6. Density and rhythm

- Match density to the deck's job. Speaker-led decks breathe; reading decks
  carry more structure.
- Vary density deliberately across the arc: a dense evidence slide lands harder
  after a quiet statement slide.
- Keep a consistent outer margin and baseline rhythm. Internal variety should not
  move the frame.
- Use one strong alignment edge per slide. Centered layouts need symmetry to feel
  intentional.
- Leave one element of asymmetry or scale contrast to create a focal point.
- Never let density become clutter. Split the slide instead of shrinking the type.

---

## 6b. Breathing room

Air is hierarchy. Space tells the eye what belongs together, what is separate, and
what matters. A deck with generous, consistent breathing room reads as confident;
a deck packed edge to edge reads as anxious.

**The breathing test:** remove one element, or about 20% of the copy. If the slide
still communicates, the removal is the improvement. Never solve crowding by
shrinking type; split the slide.

### Space at 1920×1080

| Measure | Value | Notes |
| --- | --- | --- |
| Outer safe margin | 96–120px | Never below 72px; keep the frame consistent |
| Content column max | 1560–1720px | Leave the frame visibly open |
| Headline → body gap | 28–48px | Larger for display type |
| Gap within a group | 24–32px | Proximity creates the group |
| Gap between groups | 48–72px | Separation creates the hierarchy |
| Gap between sections | 64–96px | Only on composite slides |
| Card padding | 32–40px | Text never touches a card edge |
| Card gutter | 24–32px | Consistent across the deck |
| Text inset over imagery | ≥ 96px | Plus a scrim for contrast |
| Body line height | 1.45–1.6 | 1.5 is a safe default |
| Heading line height | 1.1–1.2 | Tighter is acceptable |
| Display line height | 0.95–1.05 | Only for one or two lines |
| Body measure | 30–45 characters | Never span the full 1920 width |

### Rhythm rules

- Build on an 8px grid: 8, 12, 16, 24, 32, 48, 64, 96. Reuse those values; do not
  sprinkle arbitrary pixel gaps.
- Reserve one dominant quiet zone per slide. The empty region is a compositional
  element, not leftover space.
- Do not fill every corner. A slide with four busy corners has no focal point.
- Keep the outer frame identical across slides so the deck feels like one object
  moving, not a sequence of unrelated pages.
- Let a single element overhang the grid for tension; do not overhang several.
- Prefer proximity over boxes. A group formed by space reads lighter than a group
  formed by a border.
- Give a big number or a statement more air than its importance suggests—scale and
  silence reinforce each other.

### Breathing target by density

| Mode | Whitespace share | Behavior |
| --- | --- | --- |
| Speaker-led | 45–65% | One idea, wide margins, large type, quiet edges |
| Reading-first | 25–40% | More structure but still a clear frame and gutters |

---

## 7. Motion taste

- Motion exists to direct attention or explain change. If it does neither,
  remove it.
- One signature transition and one complex entrance idea per section is enough.
- Prefer short, eased movement with a clear end state. Avoid long intros that
  delay reading.
- Keep continuity: the same easing and timing family across the deck.
- Animate transforms and opacity, not layout.
- Under reduced motion, present the final state immediately. Never gate content
  behind an animation completing.
- A morph is only tasteful when both states are real and meaningful; otherwise it
  is a transition with extra risk.
- Ambient "breathing" motion belongs on decorative layers only: slow, low
  amplitude, never behind body copy, and paused when the slide is inactive.
- Interactive morphs must communicate a state change of the same object (a card
  opening, a label swapping, an indicator sliding). Do not morph unrelated
  elements just to show off.

---

## 8. Responsive taste

The slide canvas is fixed; responsiveness is about fitting it and the chrome
around it gracefully:

- Scale the whole 1920×1080 stage uniformly. Letterbox rather than reflow.
- Keep the stage centered and fully visible at every aspect ratio, including
  portrait phones, ultrawide monitors, and split-screen windows.
- Chrome, overlays, and the welcome screen may use fluid units and breakpoints;
  slide content may not.
- Controls must remain reachable and readable after the stage scales down.
- Recalculate on resize, orientation change, and browser zoom.
- No page scroll, no accidental horizontal overflow, no clipped focus rings.

See [`responsive-accessibility-checklist.md`](responsive-accessibility-checklist.md)
for the verification pass.

---

## 9. Design critique mode

When reviewing a deck, report findings by impact:

1. **Blocker** — the story or a key slide cannot be understood or operated.
2. **High** — hierarchy, readability, overflow, contrast, or navigation problem.
3. **Medium** — repetition, weak grouping, inconsistent component style.
4. **Polish** — alignment, spacing, easing, small refinements.

For each finding, state:

- **Observation** — what is visibly wrong.
- **Impact** — who it affects and how.
- **Evidence** — slide number, viewport, state, or screenshot.
- **Fix** — the smallest change that addresses the cause.
- **Trade-off** — what else that change affects.

Do not present a hypothesis as verified. If you did not inspect the rendered
deck, say so.

---

## 10. Failure patterns to avoid

- Reusing one layout for every slide.
- Adding cards, glows, gradients, or particles to compensate for weak content.
- Fixing overflow by shrinking type until it is unreadable.
- Hiding overflow with `overflow: hidden` instead of fixing the offending element.
- Choosing a palette or font pairing that could belong to any deck.
- Designing only at desktop size and assuming the stage scale handles the rest.
- Adding interactions that hide essential content or require hover.
- Letting motion conflict with reduced-motion preferences.
- Packing slides edge to edge with no resting space, then blaming the type scale.
- Filling every corner, or repeating the same margins but no quiet zone.
- Animating unrelated elements as a "morph" instead of changing one object's state.
- Ambient loops behind text or running on inactive slides.
- Inventing metrics, quotes, logos, or links to fill a layout.

---

## 11. Completion response

After a design pass, state briefly:

- What changed and why, tied to the story or hierarchy.
- Which reference files were used.
- What was inspected and at which sizes.
- Any intentional exception and its reason.
- Any check that could not be run.

Adapted for slide decks from the `design-sense` skill.

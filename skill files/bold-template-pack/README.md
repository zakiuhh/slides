# Bold Template Pack

This pack adds optional, fully specified design systems to the `slides` skill.
Use one when it fits the brief; the pack does not replace the curated presets or
become the default for every presentation.

## What to read

1. Read `selection-index.json` first and shortlist candidates from its mood, tone,
   suitability, formality, density, and color-scheme metadata.
2. Choose one direction that best fits the user's brief. Honor a named template
   when the user supplied one; otherwise make the design choice yourself.
3. Read the chosen candidate's `preview.md` only as a short written style
   summary when useful. It is not a generated slide and is not a user-choice
   checkpoint.
4. Before generating the deck, read the full `design.md` for that one selected
   template. Do not bulk-read the other design files.
5. Read or copy `template.html` only if the selected `design.md` lacks a critical
   implementation detail.

The full source metadata index is not bundled in the user-facing skill. Use
`selection-index.json` for candidate selection.

## Choosing a template

- Match the approved storyboard, audience, mood, purpose, density, brand assets,
  and formality—not just the industry label or palette.
- Treat `best_for` and `avoid_for` as useful signals, not rigid rules.
- For legal, regulatory, healthcare, investor-update, or highly formal decks,
  favor restrained, high-formality systems and avoid decorative choices that
  weaken authority.
- For expressive or editorial decks, choose a strong bold system when it serves
  the subject; use a custom direction if the pack has no good fit.
- Do not generate three competing title slides or ask the user to select one by
  default. Proceed with the single best-fit direction after storyboard approval.
  If the user explicitly asks for alternatives, offer them as a separate,
  opt-in exploration.

## Implementation contract

`design.md` is the selected system's design recipe; `preview.md` is only a
lightweight written summary. Keep the user's content primary and do not copy
demo content or render internal template names, slugs, or process labels.

When generating the deck:

- Keep the output as a single self-contained HTML file.
- Include the complete contents of `viewport-base.css`.
- Use a fixed 1920×1080 stage scaled uniformly to the viewport, even if the
  source template was originally viewport-fluid.
- Translate `vw`, `vh`, and `clamp()` values in source design docs into fixed
  stage proportions.
- Preserve the selected system's typography, palette, spacing rhythm,
  decorative vocabulary, and component grammar across the deck.
- Verify rendered output for text overflow and panel overlap; an element can
  pass `scrollHeight` checks while still being visually covered.

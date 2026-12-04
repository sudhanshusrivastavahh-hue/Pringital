# Pringital News site

After adding or updating an edition (e.g. unzipping an edition package over the repo root),
always run `python3 scripts/publish.py` before committing. It rolls the site over to the newest
`archive/YYYY-MM-DD/` edition: landing-page dates, the archive list and LATEST badge, and
archived-edition markings on all older editions, and the shareable front-page PDF behind
the "Share on WhatsApp" button. If PDF generation fails, fix it before pushing. Review `git diff` afterwards.

## Front-page layout standard (the editor's standing rules — apply to every new edition)

These are the default for every edition, **except when the editor asks for a different layout** —
then follow his new instructions for that edition instead.

Build with `"center": "print4"`; `editions/2026-12-04.json` is the reference edition.

- **Links:** every headline and ↗ opens the exact news article. Never link round-up, aggregator or
  summary pages (cracktarget, "current affairs" digests, live-news bulletins of many stories).
- **Lead** (`"three": true`): two-line headline sitting only above the lead text and graphic; lead
  text one column on the left in two paragraphs (break with `</p><p class="copy">`); graphic beside
  it; right shoulder "ALSO TODAY" = 4–5 heading+intro briefs *related to the lead*.
- **Kicker** (red line above the lead headline, `lead.k`): a sensible line about the lead story,
  e.g. "India's 17th entry on the UNESCO heritage list" — not "Lead · Section · Tag".
- **Graphics:** colourful, consistent sizes, each sized to its story. Use the editor's own graphics
  when supplied (check them for errors first and flag any).
- **Order of the centre:** lead → Delhi + second story → lighter side → Parliament story at the bottom
  (`"feature_bottom": true`).
- **Lighter side:** graphic and text aligned at the top, graphic as tall as the story, then a compact
  row of three heading+intro briefs (`human.fill`).
- **No white space anywhere.** Fill gaps with small heading+intro briefs (`fill` lists) or lengthen
  brief text. Side-column items carry a one-line intro (4th element of each item). Don't repeat a
  story in two places on the page.
- **Footer:** "Pringital News · pringital.com" (no "Page 1"; build_classic.py strips it).
- **Size:** exact A4 paper page; check with the overflow script before publishing.
- **PDF:** the bulletin button links to the live page with `#listen`, which starts the bulletin at once.
- Show a preview first; publish only when the editor says "publish".

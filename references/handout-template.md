# Review Handout Template

Use this file in **Phase 5** when generating the final personalized PDF (or HTML) summary handout, and whenever the learner asks for a condensed review sheet. Visual modules used inside the handout (mind maps, tables) follow [`visual-modules.md`](visual-modules.md). Colour, type, logo rules and spacing are in [`assets/brand/BRAND.md`](../assets/brand/BRAND.md).

## Implementation templates

| Language / direction | File |
| --- | --- |
| English, LTR | [`templates/handout.html`](../templates/handout.html) |
| Persian, RTL | [`templates/handout-fa.html`](../templates/handout-fa.html) |
| Shared tokens & components | [`templates/deepteach.css`](../templates/deepteach.css) |

Copy the matching template, replace the sample renal-anatomy content with the learner's source, and keep the structure below. For other RTL languages, start from `handout-fa.html`, set `lang` and `dir="rtl"`, and use a font that covers that script (Vazirmatn for Persian). Brand typography: **Unbounded** for English display, **Space Grotesk** for English body, **Vazirmatn** (400–900) for Persian.

Do not invent a third layout. If you need a second page, repeat the header and continue the same sections.

## When to generate

- The study unit is complete, or the learner asks for the handout early.
- Include **weak areas and missed questions** logged in Socratic checks, milestone quizzes and question-bank sessions, and put them where the template already does — in the comparison-table highlights and in the "Weak points — revise first" panel, not in a long prose recap.

## Page structure (keep this order)

Every handout is one (or more) cream pages with a faint halftone dot grid and a single coloured halftone corner. Never put the halftone behind running text.

1. **Header.** The DeepTeach logo and wordmark on the left (`assets/brand/logo.svg` on light backgrounds). On the right, a sticker for "Review handout" and a short unit label (e.g. "Unit 4 · Urinary system"). Use the `dt-header` block from `deepteach.css`. This header is required on every output, including extra pages.

2. **Title block.**
   - An eyebrow with the source (textbook and chapter, or the uploaded file name and page range).
   - A short title for the unit, with at most one highlighted word.
   - A small mastery badge (headings cleared, e.g. `4 / 5`). Do not invent a percentage score.

3. **Mind map.** One central concept, 4–6 branches, short phrases. Built with Diagrammer. This is the first body section, not an appendix.

4. **Comparison table** (when the material has a natural contrast: left vs right, layers, two pathways). Use `table.dt`. Highlight rows that were weak points (`tr.weak`). If there is no honest contrast in the source, omit this section rather than forcing one.

5. **High-density recap of a key sequence or mnemonic** (optional but recommended): a short card with a fixed order (e.g. hilum, front to back: Vein · Artery · Pelvis) and two or three bullets. Prose stays in short paragraphs.

6. **Weak points — revise first.** A clearly marked panel listing missed or shaky items, each with its difficulty sticker (Medium / Advanced / Veteran) and a one-line correction tied to the source. This panel is the point of the handout. If the learner had no misses, say so in one line and use the space for the two or three highest-yield facts instead.

7. **Footer.** `DeepTeach` plus a short source-grounded line and a page number (`page 1 / n`).

## Content rules

- **Weak areas first, visually.** They appear in the weak-point panel and as highlighted table rows. Do not hide them in a closing paragraph.
- **Diagrams, maps and tables over walls of text.** If a paragraph runs longer than about four short sentences, split it or turn it into a list, a table or a map.
- **Never dump 80+ pages** into one summary unless the learner explicitly asked for a Conceptual Overview only. A handout covers the unit just studied, not the whole textbook.
- **Source fidelity.** Facts, orders, relations and numbers come from the learner's PDF or named textbook. When editions disagree, follow the source used in the session. Caption the source on the title block and, where useful, on individual figures.
- **Language.** Write the entire handout in the learner's language, including stickers and section titles. Keep the wordmark "DeepTeach" untranslated in the header.

## Brand rules (summary)

Full rules: [`assets/brand/BRAND.md`](../assets/brand/BRAND.md).

- Ink outlines (`#0D0D0D`), cream page (`#FFF6E0`), highlighter yellow (`#FFD60A`). Difficulty colours: Medium mint (`#2BD9A0`), Advanced cobalt (`#3D5AFE`), Veteran pink (`#FF4F81`).
- 3 px borders, 14 px card radius, hard offset shadows only (`6px 6px 0` on cards; mirrored `-6px 6px 0` in RTL). No blur, no gradients.
- Stickers and section ribbons may tilt ±1.5–2.5°. Body text, tables and diagrams stay straight.
- In RTL, also use `dir="rtl"` on the root, drop English letter-spacing and uppercase transforms, and switch headings to Vazirmatn.

## Producing a PDF

The templates are HTML. Print or export from a browser (`File → Print → Save as PDF`), or render headlessly, for example:

```bash
google-chrome --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf=handout.pdf templates/handout.html
```

Keep background colours (`print-color-adjust: exact` is already in `deepteach.css`). Until a one-command exporter ships, this is enough. Do not flatten the handout into a plain Markdown file if the host can keep the HTML or PDF.

## Related templates (not the handout)

These share the header and the brand, but they are not the Phase 5 handout:

- Flashcards — [`templates/flashcards.html`](../templates/flashcards.html)
- Milestone quiz — [`templates/quiz.html`](../templates/quiz.html)
- Printable question bank — [`templates/question-bank.html`](../templates/question-bank.html)
- High-yield exam map — [`templates/exam-map.html`](../templates/exam-map.html)

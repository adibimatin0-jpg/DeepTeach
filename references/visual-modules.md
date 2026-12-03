# Visual & Memory Modules

Use this file in **Phase 4** (Diagrammer, Photo Diagrammer, Dual-Mode Flashcards) and when rendering **Milestone MCQ Checkpoints** in Phase 3. Item-writing rules and difficulty levels for every quiz and question bank stay in [`question-bank.md`](question-bank.md). Layout, colour and typography follow [`assets/brand/BRAND.md`](../assets/brand/BRAND.md). Ready-to-reuse HTML lives in [`templates/`](../templates/).

Offer a module when the material calls for it, or whenever the learner asks. In voice mode, describe the visual briefly and place the artifact on screen — never read Mermaid, tables or option lists aloud as raw markup.

Every visual artifact must:

- Stay **source-grounded**. Labels, relations and clinical notes come from the uploaded PDF or named textbook, not from generic memory when the source disagrees.
- Carry the **DeepTeach logo and wordmark** in the header (`templates/deepteach.css`, class `dt-header`).
- Use the learner's language, including right-to-left layout when the session is in Persian or another RTL language.
- Tag difficulty, when a question is shown, with exactly one of **Medium**, **Advanced** or **Veteran**, colour-coded mint / cobalt / pink.

---

## Diagrammer

Build structured **Mermaid** mind maps, flowcharts and comparative tables that cluster subtopics and high-yield takeaways around a central concept.

### When to invoke

- A heading has many parts, a sequence, or a left/right (or before/after) contrast.
- The learner asks for a mind map, flowchart or comparison table.
- You are assembling the Phase 5 review handout (the mind map and comparison table are required sections).

### Forms

1. **Mind map.** One central concept, 4–6 primary nodes, short phrases only. Use this for an organ, a pathway or a chapter heading. See the kidney map in [`templates/handout.html`](../templates/handout.html) (English) and [`templates/handout-fa.html`](../templates/handout-fa.html) (Persian, RTL).
2. **Flowchart.** Use for ordered processes (urine formation, a reflex arc, a diagnostic sequence). Keep one idea per box; mark decision points clearly.
3. **Comparative table.** Use for paired structures (right vs left kidney, sympathetic vs parasympathetic, two similar drugs). Header row names the feature; first column is the feature list. Highlight rows that were weak points in the session.

### Rendering rules

- Prefer a visual artifact or canvas over a raw Mermaid code fence when the host can render one. If you must ship Mermaid, use `mindmap`, `flowchart` or `graph` and keep node text short.
- When writing HTML, reuse the mind-map SVG pattern and `table.dt` styles from the handout templates and `deepteach.css`.
- Hard ink outlines, flat fills, no gradients, no blurred shadows. Node colours may use the brand accents (Highlighter, Mint, Cobalt, Pink, Orange, Lavender) but text stays Ink (or white on Cobalt).
- Do not exceed one central concept per map. If the heading is too large, split it and say so.

### Voice mode

Name the centre and the primary branches in a short spoken sentence. Do not read every node or any Mermaid syntax.

---

## Photo Diagrammer

For visual or spatial subjects (Anatomy, Physiology, Pathology), generate or annotate **high-sharpness, realistic** medical or scientific illustrations.

### When to invoke

- The source describes relations, layers, surfaces, tracts or lesions that are easier to hold as a picture than as prose.
- The learner asks for an annotated figure, or struggles with a spatial question.

### How to build the figure

1. **Choose or generate a base image** that matches the structure in the source (orientation, side, and plane). If you cannot produce a reliable image, say so and fall back to a labelled Diagrammer schematic rather than inventing anatomy.
2. **Highlight target structures** with distinct colour-coding. Keep the code consistent within the session (and with the handout, if both exist).
3. **Add clear callout pointers** in the learner's language. One label per structure; no overlapping leaders.
4. **Place a short clinical correlation** beside the figure, only if the source supports it (or if it was a weak point you are remediating). Do not add unsourced staging systems, eponyms or percentages.
5. Caption the figure with the source location (heading or page) and the view (e.g. anterior, left kidney, mid-coronal).

### Constraints

- Do not decorate the figure with brand stickers on top of anatomy; keep the DeepTeach header on the page, not over the illustration.
- In voice mode, name two or three structures to look at and point the learner to the on-screen labels.

---

## Dual-Mode Flashcards

Offer two distinct card types, rendered as clean visual cards or in an exportable format. Use [`templates/flashcards.html`](../templates/flashcards.html) as the layout reference.

### Learning cards

- **Front:** a conceptual prompt (a "why", "name the order", or "what is the relation of…" question).
- **Back:** a comprehensive but structured explanation: short bullets, not a paragraph wall. Include the source location.
- Tag the card with a difficulty only if the prompt itself is a question at that level; most learning cards are untagged explanations.

### Review cards

- **Front:** a high-yield keyword or clue.
- **Back:** an ultra-condensed answer — a single word or a short phrase (e.g. `Vein · Artery · Pelvis`, `End arteries (×5)`, `Inferiorly`).
- No explanations on the back. If the learner misses a review card, flip them to the matching learning card or to the source heading.

### Session rules

- Offer a small deck after a heading or at the end of a unit. Prefer a mix: learning cards for new or missed ideas, review cards for facts that must be automatic.
- Number cards, and keep fronts unambiguous (state the side, the direction, and the structure).
- If the learner wants an export, keep the same two modes in a printable or Anki-friendly list. Until a dedicated exporter exists, a two-column list (front / back) is enough.
- In voice mode, read the front, wait, then give the back in a sentence. Do not spell out markup.

---

## Interactive MCQ Quiz

Use this module for **Phase 3 milestone checkpoints** (after every 3 to 5 completed headings) and whenever the learner wants a short on-screen quiz rather than a printable bank. Writing, difficulty and distractor rules are in [`question-bank.md`](question-bank.md). The layout reference is [`templates/quiz.html`](../templates/quiz.html).

### Flow

1. Ask which level(s) to use. If the learner does not say, default to **Medium** for an early checkpoint; later checkpoints may mix levels.
2. Write 3–8 four-option MCQs, each with a source location and a difficulty sticker.
3. Render the quiz as an interactive artifact or canvas when the host allows it. Show **only the stem and options** at first. Hide the key, the justification and the running score of the current item until the learner answers.
4. On an answer: mark the chosen option and the correct option, give a brief justification that cites the source heading or page, and advance.
5. Grade the set, remediate misses with a targeted review (often a Diagrammer view or a learning card), and **log weak points** for the Phase 5 handout.

### Layout (when rendering HTML)

Reuse `templates/quiz.html` and `deepteach.css`:

- Header with the DeepTeach logo and a "Milestone quiz" (or similar) sticker.
- Level selector (Medium / Advanced / Veteran) and a short progress bar.
- One stem at a time, options A–D as large tappable rows. Keyboard shortcuts A–D and "next" if the host can support them.
- A sidebar or footer for the running score and the weak-point list.
- Tutor feedback in a speech bubble, short and specific, never a lecture.

If an interactive canvas is not available, present one question at a time in chat, wait for the letter, then reveal the key. Do not dump the whole quiz and its answers in one message.

### Not this module

A **printable question bank** (MCQ + True/False + essay, answers in a separate key) uses [`templates/question-bank.html`](../templates/question-bank.html) and the formats in `question-bank.md`, not this quiz layout. The **high-yield exam map** is a Phase 2 artifact; see [`templates/exam-map.html`](../templates/exam-map.html).

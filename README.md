<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark.svg">
  <img src="assets/brand/logo.svg" alt="DeepTeach" height="84">
</picture>

### Textbook in. Mastery out.
**An adaptive, mastery-based tutor skill for AI agents.**<br>
Turn textbooks and PDFs into Socratic tutoring, exam prep, question banks, mind maps, flashcards and review handouts.

[![License: MIT](https://img.shields.io/badge/license-MIT-0D0D0D?style=for-the-badge&labelColor=FFD60A)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/agent-skill-0D0D0D?style=for-the-badge&labelColor=2BD9A0)](SKILL.md)
[![Levels](https://img.shields.io/badge/levels-Medium%20·%20Advanced%20·%20Veteran-0D0D0D?style=for-the-badge&labelColor=FF4F81)](references/question-bank.md)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-0D0D0D?style=for-the-badge&labelColor=3D5AFE)](CONTRIBUTING.md)

<img src="assets/banner.png" alt="DeepTeach: learn it deep, prove it, move on" width="100%">

</div>

---

## Why DeepTeach?

Most AI "study helpers" summarise a chapter and stop. You read the summary, feel like you learned it, and find out otherwise in the exam.

DeepTeach works the way a good tutor does:

- **It sticks to your source.** Lessons and questions come from your PDF (up to 200 pages) or a named textbook, in the book's own order. No drifting into generic answers.
- **It gates progress on mastery.** It explains one heading, asks you to prove it, and only moves on when you get it, unless you say *skip*.
- **It aims at your exam.** Give it past questions or describe the professor, and it builds a high-yield map of what is most likely to be tested.
- **It leaves you something to revise from.** Weak points found during the session go to the top of a condensed review handout.

Built by a medical student for dense, figure-heavy subjects (anatomy, physiology, pathology), but nothing in the skill is limited to medicine.

## Features

| | |
| --- | --- |
| 🎓 **Socratic tutoring loop** | One heading at a time. Explain → check → evaluate → advance. Three depth modes: Conceptual Overview, Granular Deep-Dive, Full Interactive Mastery. |
| 🎯 **Exam-aligned mapping** | Reads sample questions, detects the instructor's testing profile, and builds a High-Yield Map. |
| 🧪 **Question bank** | MCQ (four options), True/False and essay items, each with answer key, source location and difficulty tag. Rubrics for essays. |
| 🔥 **Three difficulty levels** | **Medium**, **Advanced** and **Veteran**, defined precisely so the levels do not drift. |
| 🧠 **Diagrammer** | Mermaid mind maps, flowcharts and comparison tables around a central concept. |
| 🩻 **Photo Diagrammer** | Annotated, colour-coded visuals for anatomy, physiology and pathology, with callouts in your language. |
| 🃏 **Dual-mode flashcards** | *Learning cards* (concept → full explanation) and *Review cards* (clue → one phrase). |
| 📄 **Review handout PDF** | Mind maps, tables and short dense paragraphs, with your weak areas first. |
| 🎙️ **Voice-first mode** | Short, conversational turns with no markdown clutter, so text-to-speech sounds natural. |
| 🌍 **Bilingual by design** | Works in the learner's language, including right-to-left handouts (Persian sample included). |

## What it produces

Every output template carries the DeepTeach header. The HTML sources are in [`templates/`](templates).

<table>
<tr>
<td width="50%"><img src="assets/screenshots/01-review-handout.png" alt="Review handout with mind map and comparison table"><br><sub><b>Review handout</b>: mind map, comparison table, weak points first.</sub></td>
<td width="50%"><img src="assets/screenshots/02-review-handout-persian-rtl.png" alt="Persian right-to-left review handout"><br><sub><b>Persian / RTL handout</b>: same template, Vazirmatn typography.</sub></td>
</tr>
<tr>
<td colspan="2"><img src="assets/screenshots/03-flashcards.png" alt="Learning cards and review cards"><br><sub><b>Dual-mode flashcards</b>: learning cards explain, review cards drill.</sub></td>
</tr>
<tr>
<td colspan="2"><img src="assets/screenshots/04-mcq-quiz.png" alt="Interactive MCQ quiz with difficulty tags"><br><sub><b>Milestone MCQ quiz</b> with difficulty tags, tutor feedback and a running score.</sub></td>
</tr>
<tr>
<td width="50%"><img src="assets/screenshots/05-question-bank.png" alt="Printable question bank with answer key"><br><sub><b>Question bank</b>: printable, with a separate answer key.</sub></td>
<td width="50%"><img src="assets/screenshots/06-high-yield-map.png" alt="High-yield exam map"><br><sub><b>High-yield map</b>: where the marks are likely to hide.</sub></td>
</tr>
</table>

> The screenshots show sample content (renal anatomy, in the style of Snell's *Clinical Anatomy*) to demonstrate layout. Real sessions are grounded in your own source.

## How the learning loop works

```mermaid
flowchart LR
    A([Upload PDF or name a textbook]) --> B[Onboarding: depth, exam, study aids]
    B --> C{Sample exam questions?}
    C -- yes --> D[High-yield map]
    C -- no --> E
    D --> E[Explain one heading]
    E --> F[Socratic check]
    F --> G{Mastered?}
    G -- no --> H[Point out the gap, re-verify] --> F
    G -- yes --> I{3-5 headings done?}
    I -- yes --> J[Milestone quiz: Medium / Advanced / Veteran]
    I -- no --> E
    J --> K[Log weak points]
    K --> E
    K --> L([Review handout + flashcards + question bank])
```

## Difficulty levels

| Level | The learner must… | Typical item |
| --- | --- | --- |
| 🟩 **Medium** | Recall a general point stated in the notes. **No inference.** | "The right kidney lies lower because of the…?" |
| 🟦 **Advanced** | **Connect** different parts of the material and **analyse** them. | Join two headings to explain a clinical pattern. |
| 🟥 **Veteran** | **Master the whole text** and extract **new insights** that are not stated outright, but are still defensible from the text alone. | Infer what follows from a structural arrangement the text never discusses clinically. |

Every item carries an answer key, a source location and one difficulty tag. The item-writing rules (distractors, ambiguity, essay rubrics) live in [`references/question-bank.md`](references/question-bank.md).

## Install

DeepTeach is a standard skill folder: a `SKILL.md` with YAML front matter, plus supporting files. Clone it into the skills directory your agent reads.

**Claude Code**

```bash
# personal (all projects)
git clone https://github.com/adibimatin0-jpg/deepteach ~/.claude/skills/deepteach

# or per project
git clone https://github.com/adibimatin0-jpg/deepteach .claude/skills/deepteach
```

**Cursor**

```bash
# personal
git clone https://github.com/adibimatin0-jpg/deepteach ~/.cursor/skills/deepteach

# or per project
git clone https://github.com/adibimatin0-jpg/deepteach .cursor/skills/deepteach
```

Cursor also reads `.claude/skills/`, so the Claude Code location works there too.

**Other agent skill loaders**

Any loader that follows the `SKILL.md` convention should work. A common vendor-neutral location is `.agents/skills/deepteach/` (project) or `~/.agents/skills/deepteach/` (user). Check your tool's documentation for the exact folder. If it has no skills support, paste `SKILL.md` into your system prompt or rules file and attach `references/question-bank.md` when you want question banks.

Restart or reload your agent, then try one of the prompts below.

## Usage examples

```text
Teach me urinary anatomy based on Snell. Granular deep-dive, I have a block exam on Sunday.
```

```text
[attach chapter.pdf]
Teach me this chapter with full interactive mastery. Voice mode, please.
```

```text
Here are 6 questions from our professor's past exams. Build a high-yield map
for this chapter and teach the high-yield headings first.
```

```text
Write 10 questions from this chapter: 5 MCQ, 3 true/false, 2 essay.
Mix Medium and Advanced, and give me the answer key separately.
```

```text
Veteran-level MCQs only, 8 of them, on the renal fascia and renal vasculature.
```

```text
Make a mind map of the brachial plexus, then learning flashcards and review flashcards.
```

```text
Generate my final review handout in Persian. Put my weak points first.
```

## Repo structure

```text
deepteach/
├── SKILL.md                    # the skill: phases, steps and gotchas
├── references/
│   ├── question-bank.md        # question types, levels, item-writing rules, formats
│   ├── visual-modules.md       # Diagrammer, Photo Diagrammer, flashcards, MCQ quiz
│   └── handout-template.md     # review PDF/HTML handout structure
├── templates/                  # HTML output templates (reusable by the skill)
│   ├── deepteach.css           #   shared design tokens & components
│   ├── handout.html            #   review handout (mind map + comparison table)
│   ├── handout-fa.html         #   same handout, Persian / RTL
│   ├── flashcards.html         #   learning + review cards
│   ├── quiz.html               #   interactive MCQ quiz with difficulty tags
│   ├── question-bank.html      #   printable bank + answer key
│   └── exam-map.html           #   high-yield exam map
├── assets/
│   ├── banner.png              # README hero
│   ├── brand/                  # logo (SVG + PNG), brand board, BRAND.md
│   ├── screenshots/            # rendered template previews
│   └── src/                    # sources for the banner and brand board
├── scripts/                    # logo generator, PNG renderer, build_all.py
├── CONTRIBUTING.md
└── LICENSE
```

## Brand

Neo-brutalist comic: thick ink outlines, hard shadows, flat colour, halftone dots. Palette, fonts (all free, including Vazirmatn for Persian) and logo rules are in [`assets/brand/BRAND.md`](assets/brand/BRAND.md).

<p align="center"><img src="assets/brand/brand-board.png" alt="DeepTeach brand board" width="90%"></p>

## Roadmap

These are plans, not promises.

- [ ] Export the HTML templates to PDF with one command
- [ ] More sample sets beyond anatomy (physiology, pathology, pharmacology)
- [ ] Spaced-repetition export for the review flashcards (Anki-compatible)
- [ ] Printable answer-sheet and grading helper for question banks
- [ ] More languages and RTL samples (Arabic, Urdu)
- [ ] Tests that check every generated item has a key, a source location and a difficulty tag

## Contributing

Issues and pull requests are welcome, especially new subject samples, translations, template improvements and item-writing rule fixes. Read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## License

[MIT](LICENSE) © 2026 Matin Adibi Sedeh.

## Author

Made by **Matin Adibi Sedeh**, a medical student in Isfahan, Iran, who wanted a tutor that would not let him skip ahead.

---

<div align="center">

### ⭐ If DeepTeach helps you study, star the repo

It is the easiest way to help other students find it.

[**Star on GitHub**](https://github.com/adibimatin0-jpg/deepteach) · [Report an issue](https://github.com/adibimatin0-jpg/deepteach/issues) · [Suggest a feature](https://github.com/adibimatin0-jpg/deepteach/issues)

</div>

# Contributing to DeepTeach

Thanks for helping make DeepTeach better. Small, focused contributions are the easiest to review.

## Ways to help

- **Questions & rules:** improve the item-writing rules in `references/question-bank.md`, or report a case where a level drifts (a Medium item that needs inference, a Veteran item that needs outside knowledge).
- **Subjects:** add worked examples for other subjects (physiology, pathology, pharmacology, non-medical fields).
- **Templates:** improve or add output templates in `templates/`.
- **Translations / RTL:** add or polish samples in other languages.
- **Bugs:** open an issue with the prompt you used, what you expected, and what the agent did.

## Ground rules for `SKILL.md` and `references/`

1. **Source fidelity first.** Anything that asks the agent to generate content must stay grounded in the learner's source.
2. **Keep levels precise.** Medium = no inference. Advanced = connect and analyse. Veteran = whole-text mastery plus new insights defensible from the text.
3. **Keep the skill lean.** `SKILL.md` stays readable; long specs go in `references/`.
4. **Don't invent facts.** Examples must be accurate for the cited textbook, or clearly marked illustrative.
5. **No fake numbers.** No made-up statistics, users or testimonials anywhere in the repo.

## Working on templates and brand

- Templates are plain HTML/CSS with no build step. Shared tokens are in `templates/deepteach.css`.
- Follow `assets/brand/BRAND.md`: palette, fonts, 3 px ink borders, hard shadows, no blur or gradients.
- Every output template must show the DeepTeach logo and wordmark in its header.
- Right-to-left templates use `dir="rtl"` and Vazirmatn.
- Regenerate images with `python3 scripts/build_all.py` (needs Python 3, `fontTools` and Google Chrome). Commit the changed PNGs with your change.

## Pull requests

1. Fork and create a branch: `git checkout -b feat/short-description`.
2. Keep the change focused; explain *why* in the PR description.
3. For skill-behaviour changes, include an example prompt and what you observed.
4. By contributing you agree your work is released under the [MIT License](LICENSE).

Be kind and constructive. Learners of all levels use this project.
Maintained by Matin Adibi Sedeh.

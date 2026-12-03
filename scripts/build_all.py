"""Rebuild every generated asset: logos (SVG→PNG), brand board, banner, screenshots.
Requires: python3 + fontTools, Google Chrome (headless). Run from the repo root:  python3 scripts/build_all.py"""
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from render import render

subprocess.run([sys.executable, "scripts/build_logo.py"], check=True)
B = "assets/brand"
# logo PNGs (transparent)
for name, w, h in [("logo", 421, 101), ("logo-dark", 421, 101), ("logo-mark", 100, 101)]:
    render(f"{B}/{name}.svg", f"{B}/{name}.png", w, h, scale=4, transparent=True)
render("assets/src/brand-board.html", f"{B}/brand-board.png", 1600, 1250, 1.5)
render("assets/src/banner.html", "assets/banner.png", 1280, 640, 1.5)
shots = [("handout", "01-review-handout", 900, 1273), ("handout-fa", "02-review-handout-persian-rtl", 900, 1273),
         ("flashcards", "03-flashcards", 1280, 880), ("quiz", "04-mcq-quiz", 1280, 930),
         ("question-bank", "05-question-bank", 900, 1273), ("exam-map", "06-high-yield-map", 1280, 780)]
for src, out, w, h in shots:
    render(f"templates/{src}.html", f"assets/screenshots/{out}.png", w, h, 2)
print("done")

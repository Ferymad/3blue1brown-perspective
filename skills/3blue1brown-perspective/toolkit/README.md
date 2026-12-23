# 3Blue1Brown-style visual toolkit

Optional, runnable Manim CE scenes and Matplotlib chart templates that go with the `3blue1brown-perspective` skill. Reading the skill needs none of this.

```bash
bash setup.sh                                   # Python 3.12 venv + pinned TinyTeX; no sudo
python3 doctor.py                               # what works here
python3 render.py derivative --out ./3b1b-output
python3 charts/chart.py --kind annotated \
  --data charts/data/sample_monthly_sales.csv --x month --y revenue \
  --title "Revenue accelerated after the June launch" \
  --subtitle "Illustrative monthly figures, not a real company" \
  --xlabel Month --ylabel Revenue --unit "USD thousands" \
  --highlight Jun --note "June launch" --out ./3b1b-output/revenue.png
```

Recipes: `derivative`, `riemann`, `linear`, `fourier`, `bayes`, `attention`, `sorting`, `hello` (no-LaTeX smoke test). Charts: `line`, `annotated`, `bar`, `scatter`, `histogram`; `animated_bar.py` for ranked races and snapshot grow-ins; `animated_bars.py` for ordered vertical bars with peak/total annotations. Everything is silent: no synthetic voice, no unlicensed music.

The wrapper runs `manim`, copies the real MP4, runs `verify_render.py` (ffprobe codec, 1920×1080, 30 fps, duration, frames, silence) and writes a 3×2 contact sheet. A green check does not replace looking at the frames.

Read `../references/toolkit.md` for the full command reference, the documented-vs-our-stack table, truthfulness rules and fallbacks; `../references/animation-design.md` for storyboard and house style. Manim CE 0.19.0 is a different library from Grant's ManimGL; this is an accessible equivalent, not his exact setup.

#!/usr/bin/env bash
# Regenerate the public gallery from the tested toolkit. Run from the repo root.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
KIT="skills/3blue1brown-perspective/toolkit"
OUT="examples/renders"
mkdir -p "$OUT"

echo "== Manim recipes (high = 1920x1080 @ 30 fps) =="
THREEB1B_DERIV_A=2 python3 "$KIT/render.py" derivative --quality high --out "$OUT" --name derivative_secant_to_tangent
python3 "$KIT/render.py" riemann --quality high --out "$OUT"
python3 "$KIT/render.py" linear --quality high --out "$OUT"
python3 "$KIT/render.py" fourier --quality high --out "$OUT"
python3 "$KIT/render.py" bayes --quality high --out "$OUT"
python3 "$KIT/render.py" attention --quality high --out "$OUT"
python3 "$KIT/render.py" sorting --quality high --out "$OUT"

echo "== Static charts =="
python3 "$KIT/charts/chart.py" --kind annotated \
  --data "$KIT/charts/data/sample_monthly_sales.csv" --x month --y revenue \
  --title "Revenue accelerated after the June launch" \
  --subtitle "Illustrative monthly figures, not a real company" \
  --xlabel Month --ylabel Revenue --unit "USD thousands" \
  --highlight Jun --note "June launch" \
  --source "Illustrative data: sample_monthly_sales.csv" --out "$OUT/monthly_revenue_annotated.png"
python3 "$KIT/charts/chart.py" --kind scatter \
  --data "$KIT/charts/data/sample_study_hours.csv" --x hours --y score \
  --title "More study hours track with higher scores" \
  --subtitle "Illustrative data only; this is correlation, not proof of cause" \
  --xlabel "Study hours per week" --ylabel "Score" --unit "points out of 100" \
  --source "Illustrative data: sample_study_hours.csv" --out "$OUT/study_hours_scatter.png"
python3 "$KIT/charts/chart.py" --kind histogram \
  --data "$KIT/charts/data/sample_study_hours.csv" --x score --bins 9 \
  --title "Scores spread from the low 50s to the mid 90s" \
  --subtitle "Illustrative distribution, 36 students" \
  --xlabel "Score" --ylabel "Students" \
  --source "Illustrative data: sample_study_hours.csv" --out "$OUT/score_histogram.png"
python3 "$KIT/charts/chart.py" --kind bar \
  --data "$KIT/charts/data/sample_monthly_sales.csv" --x month --y revenue \
  --title "Revenue climbed from 42 to 94 across the year" \
  --subtitle "Illustrative monthly figures, not a real company" \
  --xlabel Month --ylabel Revenue --unit "USD thousands" \
  --highlight Jun --source "Illustrative data: sample_monthly_sales.csv" --out "$OUT/monthly_revenue_bars.png"

echo "== Animated data charts =="
python3 "$KIT/charts/animated_bars.py" \
  --data "$KIT/charts/data/sample_monthly_sales.csv" --x month --y revenue \
  --title "Revenue climbed to a December high" \
  --subtitle "Illustrative monthly figures, not a real company" \
  --xlabel Month --ylabel Revenue --unit "USD thousands" \
  --highlight Jun --note "June launch" --show-total --total-unit "USD thousands" \
  --source "Illustrative data: sample_monthly_sales.csv" --duration 16 \
  --out "$OUT/monthly_revenue_animated.mp4" --json-out "$OUT/monthly_revenue_animated.trace.json"
python3 "$KIT/charts/animated_bar.py" \
  --data "$KIT/charts/data/sample_developer_share.csv" \
  --title "Illustrative developer language share" \
  --subtitle "Made-up figures for a bar-race demo, not survey data" \
  --xlabel "Share of respondents" --unit "%" --top 6 --duration 12 \
  --source "Illustrative figures only; replace with real data." --out "$OUT/bar_race.mp4"

echo "Gallery regenerated in $OUT"

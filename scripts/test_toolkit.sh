#!/usr/bin/env bash
# Lightweight local smoke test for the optional visual toolkit.
# Requires: bash toolkit/setup.sh to have been run (network needed once).
# Renders a no-LaTeX scene, a MathTex scene, a static chart and a short
# animated bar chart; runs the math self-checks; verifies all outputs.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
KIT="$ROOT/skills/3blue1brown-perspective/toolkit"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/3b1b-toolkit-test.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT

echo "== doctor (strict: core + LaTeX) =="
python3 "$KIT/doctor.py" --strict

echo "== math and data self-checks =="
python3 "$KIT/selfcheck.py"

echo "== no-LaTeX scene =="
python3 "$KIT/render.py" hello --quality low --out "$TMP/hello"

echo "== MathTex scene =="
THREEB1B_DERIV_A=2 python3 "$KIT/render.py" derivative --quality low --out "$TMP/derivative" --name derivative_a2

echo "== static annotated chart =="
python3 "$KIT/charts/chart.py" --kind annotated \
  --data "$KIT/charts/data/sample_monthly_sales.csv" --x month --y revenue \
  --title "Revenue accelerated after the June launch" \
  --subtitle "Illustrative monthly figures, not a real company" \
  --xlabel Month --ylabel Revenue --unit "USD thousands" \
  --highlight Jun --note "June launch" \
  --out "$TMP/revenue.png" >/dev/null
python3 "$KIT/verify_render.py" "$TMP/revenue.png" --expect-width 1920 --expect-height 1080 >/dev/null
echo "  ok  chart verified (1920x1080)"

echo "== animated vertical bars (short) =="
python3 "$KIT/charts/animated_bars.py" \
  --data "$KIT/charts/data/sample_monthly_sales.csv" --x month --y revenue \
  --title "Revenue climbed to a December high" \
  --subtitle "Illustrative monthly figures, not a real company" \
  --xlabel Month --ylabel Revenue --unit "USD thousands" \
  --highlight Jun --note "June launch" --show-total --total-unit "USD thousands" \
  --duration 6 --out "$TMP/bars.mp4" >/dev/null

echo
echo "TOOLKIT SMOKE TEST PASSED"


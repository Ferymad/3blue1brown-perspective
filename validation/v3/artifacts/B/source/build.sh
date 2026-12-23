#!/usr/bin/env bash
# Task B build: CSV -> rendered frames -> H.264 MP4 -> verification -> manifest.
# Run from anywhere:   bash out/B/source/build.sh
# Reproduce from out/B: bash source/build.sh
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$(cd "$HERE/.." && pwd)"
ROOT="$(cd "$OUT/../.." && pwd)"
PY="${THREEB1B_PYTHON:-$HOME/.cache/3b1b-toolkit/venv/bin/python}"
export PYTHONDONTWRITEBYTECODE=1

if [ ! -x "$PY" ]; then
  echo "error: toolkit python not found at $PY (set THREEB1B_PYTHON to an env with matplotlib)" >&2
  exit 2
fi
if [ ! -f "$OUT/inputs/bike_share_trips.csv" ]; then
  echo "error: missing $OUT/inputs/bike_share_trips.csv" >&2
  exit 2
fi

mkdir -p "$ROOT/work"
cd "$OUT"

# write_invocation DEST ARGV... : save the exact argv and a shell-quoted display
# string as UTF-8 JSON (used by render.log and make_manifest.py).
write_invocation() {
  local dest="$1"; shift
  python3 - "$dest" "$@" <<'PY'
import json, shlex, sys
dest, *cmd = sys.argv[1:]
json.dump({"argv": cmd, "display": shlex.join(cmd)}, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
}

# Never let a stale artifact or trace survive a failed rebuild.
rm -f artifact.mp4 artifact-contact-sheet.jpg artifact.verification.json trace.json manifest.json

BUILD_START_UTC="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
BUILD_T0="$(python3 -c 'import time; print("%.6f" % time.time())')"

RENDER_ARGS=(
  source/animated_bars.py
  --data inputs/bike_share_trips.csv --x month --y trips_thousands
  --title "Trips climbed to a July peak, then dipped in August"
  --subtitle "Hypothetical monthly trips for the fictional North Pier Bike Share · Jan–Aug 2025"
  --xlabel "Month" --ylabel "Trips" --unit "thousands"
  --highlight "Jul" --note "July peak: 28.7 thousand trips"
  --show-total --total-label "Jan–Aug total" --total-unit "thousand trips"
  --dip "Aug"
  --source "Hypothetical data: inputs/bike_share_trips.csv · North Pier Bike Share, 2025"
  --footer "Bars grow month by month from zero; final frames hold the exact values."
  --duration 18 --fps 30 --width 1920 --height 1080
  --out artifact.mp4 --json-out trace.json
)
INVOCATION="$ROOT/work/render_invocation.json"
write_invocation "$INVOCATION" "$PY" "${RENDER_ARGS[@]}"
RENDER_CMD="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8"))["display"])' "$INVOCATION")"

RENDER_START_UTC="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
RENDER_T0="$(python3 -c 'import time; print("%.6f" % time.time())')"

: > render.log
{
  echo "\$ cd $OUT"
  echo "\$ $RENDER_CMD"
} >> render.log

set +e
"$PY" "${RENDER_ARGS[@]}" >> render.log 2>&1
RENDER_STATUS=$?
set -e
RENDER_T1="$(python3 -c 'import time; print("%.6f" % time.time())')"
RENDER_END_UTC="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
RENDER_SECONDS="$(T0="$RENDER_T0" T1="$RENDER_T1" python3 -c 'import os; print("%.3f" % (float(os.environ["T1"]) - float(os.environ["T0"])))')"
echo "render_exit_status=$RENDER_STATUS" >> render.log
echo "render_wall_seconds=$RENDER_SECONDS" >> render.log

if [ "$RENDER_STATUS" -ne 0 ]; then
  echo "[build] render failed with status $RENDER_STATUS" >&2
  cat render.log >&2
  exit "$RENDER_STATUS"
fi

# Independent brief checks: CSV/trace arithmetic + pixel measurement of the final encoded frame.
CHECK_REPORT="$ROOT/work/check_report.json"
CHECK_LOG="$ROOT/work/check_brief.log"
CHECK_ARGS=(source/check_brief.py --out-dir "$OUT" --json-out "$CHECK_REPORT")
CHECK_INVOCATION="$ROOT/work/check_invocation.json"
write_invocation "$CHECK_INVOCATION" "$PY" "${CHECK_ARGS[@]}"
rm -f "$CHECK_REPORT"
set +e
"$PY" "${CHECK_ARGS[@]}" > "$CHECK_LOG" 2>&1
CHECK_STATUS=$?
set -e
{
  echo
  echo "\$ $PY $(printf '%s ' "${CHECK_ARGS[@]}" | sed 's/ $//')"
  cat "$CHECK_LOG"
  echo "brief_check_exit_status=$CHECK_STATUS"
} >> render.log

BUILD_T1="$(python3 -c 'import time; print("%.6f" % time.time())')"
BUILD_END_UTC="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
BUILD_SECONDS="$(T0="$BUILD_T0" T1="$BUILD_T1" python3 -c 'import os; print("%.3f" % (float(os.environ["T1"]) - float(os.environ["T0"])))')"

"$PY" source/make_manifest.py \
  --out-dir "$OUT" \
  --build-start-utc "$BUILD_START_UTC" --build-end-utc "$BUILD_END_UTC" --build-seconds "$BUILD_SECONDS" \
  --render-start-utc "$RENDER_START_UTC" --render-end-utc "$RENDER_END_UTC" --render-seconds "$RENDER_SECONDS" \
  --render-exit "$RENDER_STATUS" \
  --check-exit "$CHECK_STATUS" --check-report "$CHECK_REPORT" \
  --render-invocation "$INVOCATION" --check-invocation "$CHECK_INVOCATION"

echo "[build] artifact: $OUT/artifact.mp4 ($(wc -c < artifact.mp4 | tr -d ' ') bytes)"
echo "[build] render wall-clock: ${RENDER_SECONDS}s; total build: ${BUILD_SECONDS}s"
if [ "$CHECK_STATUS" -ne 0 ]; then
  echo "[build] independent brief checks FAILED (exit $CHECK_STATUS); see render.log" >&2
  exit "$CHECK_STATUS"
fi
echo "[build] all checks passed"

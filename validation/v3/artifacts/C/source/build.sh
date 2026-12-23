#!/usr/bin/env bash
# Reproduce Task C's final artifact from source. Run from anywhere:
#   bash source/build.sh
# Writes out/C/{artifact.mp4,render.log,manifest.json,trace.json,verification.json,
#               artifact-contact-sheet.jpg,frames/,README.md,source/}
# and mirrors README.md, trace.json, manifest.json, render.log at the workspace root.
set -uo pipefail

SRC="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$SRC/.." && pwd)"
OUT="$ROOT/out/C"
FROZEN="${THREEB1B_FROZEN_SKILL:-$ROOT/../../frozen-skill}"
TOOLKIT_HOME="${THREEB1B_TOOLKIT_HOME:-$HOME/.cache/3b1b-toolkit}"
PY="${THREEB1B_PYTHON:-$TOOLKIT_HOME/venv/bin/python}"
TEXBIN="$(find "$TOOLKIT_HOME/TinyTeX/bin" -maxdepth 1 -mindepth 1 -type d 2>/dev/null | head -n 1)"
export PATH="${TEXBIN:+$TEXBIN:}$PATH"
export MPLBACKEND=Agg

MATRIX="${THREEB1B_MATRIX:-3,1,2,2}"
SCENE_FILE="$SRC/scene.py"
SCENE_CLASS="MatrixGridScene"
BUILD_DIR="$SRC/build/media"
LOG="$OUT/render.log"

mkdir -p "$OUT" "$SRC/build"
rm -rf "$BUILD_DIR" "$OUT/frames"
: > "$LOG"

log() { echo "$@" | tee -a "$LOG"; }

START_ISO="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
START_EPOCH="$(date +%s.%N 2>/dev/null || python3 -c 'import time;print(time.time())')"

log "[build] Task C - MatrixGridScene - start $START_ISO"
log "[build] root: $ROOT"
log "[build] python: $PY"
log "[build] matrix: $MATRIX"
log "[build] tex bin: ${TEXBIN:-<none found>}"
log "[build] render command: (cd $SRC && $PY -m manim -qh --fps 30 --disable_caching --media_dir build/media scene.py MatrixGridScene)"

RENDER_START="$(python3 -c 'import time;print(time.time())')"
( cd "$SRC" && "$PY" -m manim -qh --fps 30 --disable_caching --media_dir "$BUILD_DIR" scene.py "$SCENE_CLASS" ) >> "$LOG" 2>&1
MANIM_EXIT=$?
RENDER_END="$(python3 -c 'import time;print(time.time())')"
RENDER_SECONDS="$(python3 -c "print(round(float('$RENDER_END') - float('$RENDER_START'), 3))")"
log "[build] manim exit=$MANIM_EXIT render_wall_clock_seconds=$RENDER_SECONDS"

BUILT="$(find "$BUILD_DIR" -name "$SCENE_CLASS.mp4" -not -path '*partial_movie_files*' -type f 2>/dev/null | head -n 1)"
if [ "$MANIM_EXIT" -ne 0 ] || [ -z "$BUILT" ]; then
  log "[build] FAILED: no rendered video (manim exit $MANIM_EXIT)"
  exit 1
fi
cp "$BUILT" "$OUT/artifact.mp4"
log "[build] copied $BUILT -> $OUT/artifact.mp4"

DURATION="$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$OUT/artifact.mp4" | head -n 1)"
log "[build] ffprobe duration=${DURATION}s"
log "[build] writing trace.json"
"$PY" "$SRC/compute_trace.py" --matrix "$MATRIX" --out "$OUT/trace.json" --duration "$DURATION" --final-hold-from 11.26 >> "$LOG" 2>&1
TRACE_EXIT=$?
log "[build] trace exit=$TRACE_EXIT"

log "[build] verifying with frozen toolkit verify_render.py"
python3 "$FROZEN/toolkit/verify_render.py" "$OUT/artifact.mp4" \
  --expect-width 1920 --expect-height 1080 --expect-fps 30 --expect-codec h264 \
  --min-duration 15 --max-duration 25 \
  --contact-sheet "$OUT/artifact-contact-sheet.jpg" --frames-dir "$OUT/frames" --json-out "$OUT/verification.json" >> "$LOG" 2>&1
VERIFY_EXIT=$?
log "[build] verify exit=$VERIFY_EXIT"
[ -f "$ROOT/README.md" ] && cp "$ROOT/README.md" "$OUT/README.md"

# Copy the authoring tree into the deliverable out/C/source (no build caches).
mkdir -p "$OUT/source"
if command -v rsync >/dev/null 2>&1; then
  rsync -a --delete --exclude build --exclude __pycache__ --exclude '*.pyc' "$SRC/" "$OUT/source/"
else
  ( cd "$SRC" && find . -type f ! -path './build/*' ! -name '*.pyc' -print0 | while IFS= read -r -d '' f; do mkdir -p "$OUT/source/$(dirname "$f")"; cp "$f" "$OUT/source/$f"; done )
fi
log "[build] source synced to $OUT/source"

log "[build] writing manifest.json"
"$PY" "$SRC/make_manifest.py" --root "$ROOT" --start-iso "$START_ISO" --start-epoch "$START_EPOCH" \
  --render-seconds "$RENDER_SECONDS" --manim-exit "$MANIM_EXIT" --verify-exit "$VERIFY_EXIT" \
  --trace-exit "$TRACE_EXIT" --matrix "$MATRIX" >> "$LOG" 2>&1
MANIFEST_EXIT=$?
# Mirror conveniences at the workspace root (no further writes to render.log after this point).
cp "$OUT/trace.json" "$ROOT/trace.json"
cp "$OUT/manifest.json" "$ROOT/manifest.json"
cp "$OUT/render.log" "$ROOT/render.log"
# Keep out/C/manifest.json consistent with the final render.log hash (the manifest line was appended above).
"$PY" - "$ROOT" "$OUT" <<'EOF' >> "$LOG" 2>&1
import hashlib, json, sys
from pathlib import Path
root, out = Path(sys.argv[1]), Path(sys.argv[2])
m = json.loads((out / "manifest.json").read_text())
log = out / "render.log"
for entry in m["outputs"]:
    if entry["path"] == "out/C/render.log":
        entry["bytes"] = log.stat().st_size
        entry["sha256"] = hashlib.sha256(log.read_bytes()).hexdigest()
(out / "manifest.json").write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
(root / "manifest.json").write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
EOF
# (The line above is not logged; render.log stays byte-stable after this point.)
echo "[build] done: $OUT/artifact.mp4 ($DURATION s) manim=$MANIM_EXIT verify=$VERIFY_EXIT trace=$TRACE_EXIT manifest=$MANIFEST_EXIT"
[ "$MANIM_EXIT" -eq 0 ] && [ "$VERIFY_EXIT" -eq 0 ] && [ "$TRACE_EXIT" -eq 0 ] && [ "$MANIFEST_EXIT" -eq 0 ]

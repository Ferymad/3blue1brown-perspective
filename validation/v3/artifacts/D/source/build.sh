#!/usr/bin/env bash
# Build Task D: render the Manim scene, encode the silent H.264 artifact,
# verify it, and write trace.json + manifest.json.  Run from anywhere:
#   bash out/D/source/build.sh
set -euo pipefail
SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SOURCE_DIR/.." && pwd)"          # .../out/D
TOOLKIT_HOME="${THREEB1B_TOOLKIT_HOME:-$HOME/.cache/3b1b-toolkit}"
PY="$TOOLKIT_HOME/venv/bin/python"
TEXBIN="$(ls -d "$TOOLKIT_HOME"/TinyTeX/bin/* | head -1)"
export PATH="$TEXBIN:$PATH"
export PYTHONPATH="$SOURCE_DIR${PYTHONPATH:+:$PYTHONPATH}"
export MPLBACKEND=Agg
BUILD="$ROOT/.build"
START_ISO="$(date -u +%Y-%m-%dT%H:%M:%SZ)"; START_EPOCH="$(date +%s)"

echo "[build] Task D - Fourier epicycles building a square wave"
echo "[build] source: $SOURCE_DIR"
echo "[build] out:    $ROOT"
echo "[build] start:  $START_ISO"
"$PY" -c "import platform, manim, numpy, scipy, PIL; print('[build] python', platform.python_version(), '| manim', manim.__version__, '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| pillow', PIL.__version__)"
ffmpeg -version | head -1 | sed 's/^/[build] /'

rm -rf "$BUILD"; mkdir -p "$BUILD/media" "$ROOT/inspection"
echo "[build] step 1/5: manim -qh --fps 30 (1920x1080, 30 fps, scene FourierSquareWave)"
"$PY" -m manim -qh --fps 30 --disable_caching --media_dir "$BUILD/media" "$SOURCE_DIR/scenes/fourier_square.py" FourierSquareWave
RAW="$(find "$BUILD/media" -name 'FourierSquareWave.mp4' -not -path '*partial_movie_files*' | head -1)"
if [ -z "$RAW" ]; then echo "[build] ERROR: manim produced no MP4" >&2; exit 4; fi
mkdir -p "$BUILD/raw"; cp "$RAW" "$BUILD/raw/FourierSquareWave.mp4"

echo "[build] step 2/5: ffmpeg H.264 yuv420p, 30 fps, silent, faststart -> out/D/artifact.mp4"
ffmpeg -hide_banner -loglevel error -y -i "$BUILD/raw/FourierSquareWave.mp4" -map 0:v:0 -an \
  -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -r 30 -movflags +faststart \
  -metadata title="A square wave, built from odd harmonics" "$ROOT/artifact.mp4"

echo "[build] step 3/5: verify_render.py (ffprobe + decode + contact sheet + frames)"
"$PY" "$SOURCE_DIR/verify_render.py" "$ROOT/artifact.mp4" \
  --expect-width 1920 --expect-height 1080 --expect-fps 30 --expect-codec h264 \
  --min-duration 20 --max-duration 30 \
  --contact-sheet "$ROOT/inspection/contact-sheet.jpg" \
  --frames-dir "$ROOT/inspection/frames" --frame-count 6 \
  --json-out "$ROOT/inspection/verification.json"

echo "[build] step 4/5: trace.json from the same series definition"
"$PY" "$SOURCE_DIR/make_trace.py" "$ROOT/trace.json"

echo "[build] step 5/5: manifest.json"
rm -rf "$BUILD/media"
END_ISO="$(date -u +%Y-%m-%dT%H:%M:%SZ)"; END_EPOCH="$(date +%s)"; WALL="$((END_EPOCH - START_EPOCH))"
"$PY" "$SOURCE_DIR/make_manifest.py" --out "$ROOT/manifest.json" --root "$ROOT" --source-dir "$SOURCE_DIR" \
  --start "$START_ISO" --end "$END_ISO" --wall "$WALL" --raw "$BUILD/raw/FourierSquareWave.mp4"
echo "[build] end:    $END_ISO (wall ${WALL}s)"
echo "[build] DONE: $ROOT/artifact.mp4"

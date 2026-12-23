#!/usr/bin/env bash
# Reproduce Task A from this directory:  bash out/A/source/build.sh
# Writes trace.json, renders artifact.mp4 (1920x1080, 30 fps, H.264, silent),
# verifies it, and updates render.log + manifest.json inside out/A/.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOOLKIT_HOME="${THREEB1B_TOOLKIT_HOME:-$HOME/.cache/3b1b-toolkit}"
PY="$TOOLKIT_HOME/venv/bin/python"
if [ ! -x "$PY" ]; then
  echo "Toolkit venv not found at $PY (set THREEB1B_TOOLKIT_HOME or run setup.sh)." >&2
  exit 2
fi
exec "$PY" "$HERE/build.py"

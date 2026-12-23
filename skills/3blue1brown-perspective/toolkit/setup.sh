#!/usr/bin/env bash
# Install the optional visual toolkit into an isolated cache directory.
# It never installs into the system Python and never needs sudo.
#
#   bash toolkit/setup.sh          # Python env + pinned TinyTeX (LaTeX)
#   THREEB1B_SKIP_TINYTEX=1 bash toolkit/setup.sh   # skip TeX (charts and hello still work)
#
# Tested on macOS arm64, 2026-12-22.  Linux x86_64/arm64 download paths are
# included but were not exercised in this release.  Windows is not supported.
set -euo pipefail

TOOLKIT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOME_DIR="${THREEB1B_TOOLKIT_HOME:-$HOME/.cache/3b1b-toolkit}"
VENV_DIR="$HOME_DIR/venv"
TEX_DIR="${THREEB1B_TINYTEX_HOME:-$HOME_DIR/TinyTeX}"
TINYTEX_RELEASE="v2026.12.04"

need() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "Missing required command: $1" >&2
    echo "Install it first (for example: brew install $2), then rerun setup.sh." >&2
    exit 1
  fi
}

need uv uv
need ffmpeg ffmpeg
need ffprobe ffmpeg
need curl curl
need tar tar
need xz xz

mkdir -p "$HOME_DIR"
echo "==> Toolkit home: $HOME_DIR"

if [ ! -x "$VENV_DIR/bin/python" ]; then
  echo "==> Creating Python 3.12 virtual environment"
  uv venv "$VENV_DIR" --python 3.12
else
  echo "==> Reusing virtual environment at $VENV_DIR"
fi

echo "==> Installing pinned Python packages"
uv pip install --python "$VENV_DIR/bin/python" -r "$TOOLKIT_DIR/requirements.txt"

if [ "${THREEB1B_SKIP_TINYTEX:-0}" = "1" ]; then
  echo "==> Skipping TinyTeX (THREEB1B_SKIP_TINYTEX=1). Math scenes will not render."
else
  TEX_BIN="$(find "$TEX_DIR/bin" -mindepth 1 -maxdepth 1 -type d 2>/dev/null | head -n 1 || true)"
  if [ -n "$TEX_BIN" ] && [ -x "$TEX_BIN/pdflatex" ] && [ -x "$TEX_BIN/dvisvgm" ]; then
    echo "==> Reusing TinyTeX at $TEX_DIR"
  else
    OS="$(uname -s)"
    ARCH="$(uname -m)"
    case "$OS-$ARCH" in
      Darwin-*) ASSET="TinyTeX-1-darwin-${TINYTEX_RELEASE}.tar.xz" ;;
      Linux-x86_64) ASSET="TinyTeX-1-linux-x86_64-${TINYTEX_RELEASE}.tar.xz" ;;
      Linux-aarch64|Linux-arm64) ASSET="TinyTeX-1-linux-arm64-${TINYTEX_RELEASE}.tar.xz" ;;
      *)
        echo "Unsupported platform for the pinned TinyTeX bundle: $OS-$ARCH" >&2
        echo "Install TeX Live with pdflatex + dvisvgm yourself, or rerun with THREEB1B_SKIP_TINYTEX=1." >&2
        exit 1
        ;;
    esac
    URL="https://github.com/rstudio/tinytex-releases/releases/download/${TINYTEX_RELEASE}/${ASSET}"
    TMP_TEX="$(mktemp -d "${TMPDIR:-/tmp}/3b1b-tinytex.XXXXXX")"
    trap 'rm -rf "$TMP_TEX"' EXIT
    echo "==> Downloading $ASSET (about 67 MB)"
    curl -fsSL --retry 3 --retry-delay 2 -o "$TMP_TEX/tinytex.tar.xz" "$URL"
    echo "==> Extracting TinyTeX"
    tar -xJf "$TMP_TEX/tinytex.tar.xz" -C "$TMP_TEX"
    rm -rf "$TEX_DIR"
    mkdir -p "$(dirname "$TEX_DIR")"
    mv "$TMP_TEX/TinyTeX" "$TEX_DIR"
    TEX_BIN="$(find "$TEX_DIR/bin" -mindepth 1 -maxdepth 1 -type d | head -n 1)"
    export PATH="$TEX_BIN:$PATH"
    echo "==> Adding the packages Manim's MathTex needs (first run only)"
    tlmgr update --self
    # dvisvgm turns TeX's DVI into the SVG Manim assembles; babel-english is
    # required by Manim's default preview/standalone template.
    tlmgr install dvisvgm babel-english standalone preview amsmath amsfonts
  fi
fi

echo "==> Setup finished. Checking the installation:"
python3 "$TOOLKIT_DIR/doctor.py"


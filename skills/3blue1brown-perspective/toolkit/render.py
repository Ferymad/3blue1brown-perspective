#!/usr/bin/env python3
"""Render a tested Manim recipe, verify it with ffprobe, and make a contact sheet.

Run with any Python 3.9+ interpreter; this launcher only uses the standard
library.  The scientific stack lives in the toolkit's isolated environment
(created by setup.sh), not in the system Python.

Examples:
    python3 toolkit/render.py derivative
    python3 toolkit/render.py linear --matrix "1,-0.6,0.6,1" --out ./my-video
    python3 toolkit/render.py hello --quality low
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOOLKIT_DIR = Path(__file__).resolve().parent

# recipe -> (scene file relative to toolkit, scene class, human label)
RECIPES = {
    "hello": ("scenes/hello.py", "HelloVisual", "No-LaTeX smoke test / title card"),
    "derivative": ("scenes/derivative.py", "SecantToTangent", "Secant slopes approach the tangent of x^2"),
    "riemann": ("scenes/riemann.py", "RiemannSum", "Thin rectangles fill the area under a curve"),
    "linear": ("scenes/linear_transform.py", "MatrixTransform", "A 2x2 matrix transforms grid, basis and area"),
    "fourier": ("scenes/fourier.py", "SquareWaveEpicycles", "Rotating odd harmonics build a square wave"),
    "bayes": ("scenes/bayes.py", "BayesCounting", "Bayes' rule as counting the same people twice"),
    "attention": ("scenes/attention.py", "AttentionBlock", "Attention as a weighted blend of token values"),
    "sorting": ("scenes/sorting.py", "BubbleSort", "Bubble sort compared, swapped and settled"),
}

QUALITY = {
    "low": ("-ql", 854, 480, 15, "480p15"),
    "medium": ("-qm", 1280, 720, 30, "720p30"),
    "high": ("-qh", 1920, 1080, 30, "1080p30"),
}


def toolkit_home() -> Path:
    return Path(os.environ.get("THREEB1B_TOOLKIT_HOME", "~/.cache/3b1b-toolkit")).expanduser().resolve()


def venv_python() -> Path:
    override = os.environ.get("THREEB1B_PYTHON")
    if override:
        return Path(override).expanduser().resolve()
    return toolkit_home() / "venv" / "bin" / "python"


def environment() -> dict[str, str]:
    env = os.environ.copy()
    tex_home = Path(os.environ.get("THREEB1B_TINYTEX_HOME", toolkit_home() / "TinyTeX")).expanduser()
    for bin_dir in sorted(tex_home.glob("bin/*")):
        if bin_dir.is_dir():
            env["PATH"] = str(bin_dir) + os.pathsep + env.get("PATH", "")
    env["PYTHONPATH"] = str(TOOLKIT_DIR) + os.pathsep + env.get("PYTHONPATH", "")
    env.setdefault("MPLBACKEND", "Agg")
    return env


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("recipe", choices=sorted(RECIPES))
    ap.add_argument("--quality", choices=QUALITY, default="high", help="Manim quality preset (default high = 1080p30)")
    ap.add_argument("--out", default="./3b1b-output", help="directory for the final MP4, sheet and report")
    ap.add_argument("--name", help="output basename without extension (default: recipe name)")
    ap.add_argument("--no-sheet", action="store_true", help="skip the 3x2 contact sheet")
    ap.add_argument("--frames-dir", help="optional directory for six full-resolution frames")
    ap.add_argument("--keep-build", action="store_true", help="keep Manim's intermediate build directory")
    ap.add_argument("--matrix", help="for linear: four comma-separated entries, row-major")
    ap.add_argument("--sort-data", help="for sorting: comma-separated numbers, e.g. 5,2,9,1")
    ap.add_argument("--timeout", type=int, default=900, help="seconds before the render is stopped")
    args = ap.parse_args()

    py = venv_python()
    if not py.is_file():
        print(
            "Toolkit environment not found.\n"
            f"Expected: {py}\n"
            "Run: bash " + str(TOOLKIT_DIR / "setup.sh") + "\n"
            "Then check: python3 " + str(TOOLKIT_DIR / "doctor.py"),
            file=sys.stderr,
        )
        return 2

    scene_file, scene_class, _label = RECIPES[args.recipe]
    flag, expect_w, expect_h, expect_fps, quality_dir = QUALITY[args.quality]
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    basename = args.name or args.recipe
    build_dir = Path(tempfile.mkdtemp(prefix=f"3b1b-{args.recipe}-"))
    env = environment()
    if args.matrix:
        env["THREEB1B_MATRIX"] = args.matrix
    if args.sort_data:
        env["THREEB1B_SORT_DATA"] = args.sort_data

    cmd = [
        str(py),
        "-m",
        "manim",
        flag,
        "--fps",
        str(expect_fps),
        "--disable_caching",
        "--media_dir",
        str(build_dir),
        scene_file,
        scene_class,
    ]
    print(f"[render] {args.recipe} -> {basename}.mp4 ({args.quality}: {expect_w}x{expect_h} @ {expect_fps}fps)", flush=True)
    print("[render] " + " ".join(cmd), flush=True)
    try:
        proc = subprocess.run(cmd, cwd=TOOLKIT_DIR, env=env, text=True, capture_output=True, timeout=args.timeout)
    except subprocess.TimeoutExpired:
        print(f"[render] timed out after {args.timeout}s; nothing was published.", file=sys.stderr)
        shutil.rmtree(build_dir, ignore_errors=True)
        return 3
    if proc.returncode != 0:
        tail = "\n".join((proc.stdout + "\n" + proc.stderr).splitlines()[-28:])
        print("[render] FAILED\n" + tail, file=sys.stderr)
        combined = (proc.stdout + proc.stderr).lower()
        if "latex error" in combined or "pdflatex" in combined or "dvisvgm" in combined:
            print(
                "\nHint: this scene needs LaTeX. Run bash toolkit/setup.sh, then python3 toolkit/doctor.py.",
                file=sys.stderr,
            )
        if not args.keep_build:
            shutil.rmtree(build_dir, ignore_errors=True)
        return proc.returncode or 1

    candidates = [
        p for p in build_dir.rglob(f"{scene_class}.mp4")
        if "partial_movie_files" not in p.parts
    ]
    if not candidates:
        print("[render] Manim returned success but no MP4 was found.", file=sys.stderr)
        if not args.keep_build:
            shutil.rmtree(build_dir, ignore_errors=True)
        return 4
    built = max(candidates, key=lambda p: p.stat().st_size)
    final = out_dir / f"{basename}.mp4"
    shutil.copyfile(built, final)
    report = out_dir / f"{basename}.verification.json"
    sheet = None if args.no_sheet else out_dir / f"{basename}-contact-sheet.jpg"
    verify = [
        sys.executable,
        str(TOOLKIT_DIR / "verify_render.py"),
        str(final),
        "--expect-width", str(expect_w),
        "--expect-height", str(expect_h),
        "--expect-fps", str(expect_fps),
        "--json-out", str(report),
    ]
    if sheet is not None:
        verify += ["--contact-sheet", str(sheet)]
    if args.frames_dir:
        verify += ["--frames-dir", str(Path(args.frames_dir).expanduser().resolve())]
    checked = subprocess.run(verify, env=env, text=True, capture_output=True)
    if not args.keep_build:
        shutil.rmtree(build_dir, ignore_errors=True)
    if checked.returncode != 0:
        print("[verify] FAILED\n" + checked.stdout + checked.stderr, file=sys.stderr)
        return 5
    data = json.loads(report.read_text())
    print("[done] " + str(final))
    print(f"[done] {data['media']['width']}x{data['media']['height']}  {data['media']['fps']}fps  {data['media']['duration_s']}s  {data['media']['bytes']} bytes")
    if sheet is not None:
        print("[done] " + str(sheet))
    print("[done] " + str(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())

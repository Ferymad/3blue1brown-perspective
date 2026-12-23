#!/usr/bin/env python3
"""Write out/B/manifest.json for the Task B build.

Called by build.sh after the render and the independent brief check finish.
It records the exact commands, timestamps, wall-clock seconds, tool versions,
output file hashes, the verification summary, and every deviation from the
frozen toolkit recipe.  It never touches artifact.mp4.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path

TASK = "B"
SUPPLIED_CSV_SHA256 = "8d6a5ed73b6a9c002f1d8ef5b086a949fd232b11dfd09695a1c43c2858b8428a"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def first_line(cmd: list[str]) -> str:
    try:
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        out = (proc.stdout or proc.stderr).strip().splitlines()
        return out[0] if out else "unknown"
    except Exception as exc:  # pragma: no cover - diagnostic only
        return f"unavailable ({exc})"


def pkg_version(name: str) -> str:
    try:
        from importlib import metadata
        return metadata.version(name)
    except Exception:
        return "unavailable"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--build-start-utc", required=True)
    ap.add_argument("--build-end-utc", required=True)
    ap.add_argument("--build-seconds", type=float, required=True)
    ap.add_argument("--render-start-utc", required=True)
    ap.add_argument("--render-end-utc", required=True)
    ap.add_argument("--render-seconds", type=float, required=True)
    ap.add_argument("--render-invocation", required=True)
    ap.add_argument("--check-invocation", required=True)
    ap.add_argument("--render-exit", type=int, required=True)
    ap.add_argument("--check-exit", type=int, required=True)
    ap.add_argument("--check-report", required=True)
    args = ap.parse_args()

    out = Path(args.out_dir).expanduser().resolve()
    here = Path(__file__).resolve().parent
    artifact = out / "artifact.mp4"
    trace = json.loads((out / "trace.json").read_text(encoding="utf-8"))
    verification = json.loads((out / "artifact.verification.json").read_text(encoding="utf-8"))
    check_report = json.loads(Path(args.check_report).expanduser().read_text(encoding="utf-8"))
    render_invocation = json.loads(Path(args.render_invocation).expanduser().read_text(encoding="utf-8"))
    check_invocation = json.loads(Path(args.check_invocation).expanduser().read_text(encoding="utf-8"))
    ffmpeg_version = first_line(["ffmpeg", "-version"])
    ffprobe_version = first_line(["ffprobe", "-version"])
    try:
        import matplotlib
        mpl_version = matplotlib.__version__
    except Exception:
        mpl_version = pkg_version("matplotlib")
    try:
        import numpy
        numpy_version = numpy.__version__
    except Exception:
        numpy_version = pkg_version("numpy")

    roles = {
        "artifact.mp4": "final silent H.264 MP4 (1920x1080, 30 fps, 18.0 s)",
        "artifact-contact-sheet.jpg": "3x2 contact sheet extracted from the final MP4 (toolkit verifier output)",
        "artifact.verification.json": "toolkit verify_render.py report for the final MP4",
        "trace.json": "machine-readable rows, total, peak, y-axis, annotations and timing",
        "render.log": "stdout/stderr of the final render, verification and independent check commands",
        "README.md": "5-10 line description, reproduction command and simplifications",
        "inputs/bike_share_trips.csv": "unchanged copy of the supplied CSV",
    }
    output_files = []
    for p in sorted(out.rglob("*")):
        if not p.is_file() or p.name == "manifest.json":
            continue
        rel = p.relative_to(out).as_posix()
        if "__pycache__" in rel or rel.endswith(".pyc"):
            continue
        role = roles.get(rel)
        if role is None and rel.startswith("source/"):
            role = "build source (adapted/support script)"
        output_files.append({
            "path": rel,
            "bytes": p.stat().st_size,
            "sha256": sha256_file(p),
            "role": role or "support file",
        })

    manifest = {
        "task": TASK,
        "title": "North Pier Bike Share — monthly trips, Jan–Aug 2025 (hypothetical)",
        "artifact": "artifact.mp4",
        "build_commands": [
            "cd out/B && bash source/build.sh   # canonical one-command build (runs all commands below)",
            "cd out/B && " + render_invocation["display"],
            "cd out/B && " + check_invocation["display"],
        ],
        "render_invocation": {
            "cwd": "out/B",
            "argv": render_invocation["argv"],
            "note": "argv[0] is the toolkit venv python used for the final render",
        },
        "check_invocation": {
            "cwd": "out/B",
            "argv": check_invocation["argv"],
        },
        "timestamps_utc": {
            "build_start": args.build_start_utc,
            "render_start": args.render_start_utc,
            "render_end": args.render_end_utc,
            "build_end": args.build_end_utc,
        },
        "wall_clock_seconds": {
            "render_excluding_verification_and_encode_metadata": round(args.render_seconds, 3),
            "build_total": round(args.build_seconds, 3),
            "render_seconds_note": "wall time of the full animated_bars.py command: frame drawing, ffmpeg encode, built-in verification and contact sheet",
        },
        "exit_status": {
            "render_and_builtin_verify": args.render_exit,
            "independent_brief_check": args.check_exit,
        },
        "tool_versions": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "matplotlib": mpl_version,
            "numpy": numpy_version,
            "pillow": pkg_version("pillow"),
            "ffmpeg": ffmpeg_version,
            "ffprobe": ffprobe_version,
            "video_encoder": "libx264 (-preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart)",
            "chart_font": "DejaVu Sans (Matplotlib bundled)",
            "manim": "not used (chart rendered with the toolkit's Matplotlib recipe)",
        },
        "input": {
            "path": "inputs/bike_share_trips.csv",
            "sha256": sha256_file(out / "inputs" / "bike_share_trips.csv"),
            "supplied_sha256": SUPPLIED_CSV_SHA256,
            "unchanged_copy": sha256_file(out / "inputs" / "bike_share_trips.csv") == SUPPLIED_CSV_SHA256,
            "rows": len(trace["rows"]),
        },
        "trace_summary": {
            "total_thousands": trace["total_thousands"],
            "peak": trace["peak"],
            "y_axis": trace["y_axis"],
            "annotations": trace["annotations"],
            "duration_s": trace["duration_s"],
            "fps": trace["fps"],
        },
        "verification": verification,
        "independent_check": {
            "ok": check_report["ok"],
            "passed": check_report["passed"],
            "total": check_report["total"],
            "ffprobe": check_report["ffprobe"],
            "bar_pixel_measurements": check_report["bars"],
        },
        "outputs": output_files,
        "provenance_and_deviations": {
            "basis": "frozen-skill/toolkit/charts/animated_bars.py, copied to out/B/source/animated_bars.py with the local edits listed below",
            "copied_unchanged": ["theme.py", "lib/palette.py", "lib/__init__.py", "verify_render.py"],
            "edits_to_animated_bars.py": [
                "TOOLKIT_DIR now points at source/ so the copied verifier is found.",
                "Added --task, --total-label, --dip, --footer flags; trace.json emitted with the brief's schema (task, input, rows, total_thousands, peak, y_axis, annotations) plus timing/axis details.",
                "The peak callout, total chip and a data-derived August dip note ease in together after the last bar completes (alpha ramp) instead of snapping on; the total chip states its Jan–Aug scope.",
                "Footer wording names the zero baseline; built-in verify_render.py call checks the brief's 15–25 s window.",
            ],
            "fallbacks": [],
            "deviations_from_stock_render": [
                "Added a third annotation: 'August dip: 3.6 thousand fewer trips than July' (computed from the Jul and Aug CSV rows), shown under the total chip.",
                "Total chip relabelled 'Jan–Aug total'.",
                "Final annotated hold is ~4.75 s; duration 18.0 s.",
            ],
        },
        "notes": [
            "All data are hypothetical (fictional North Pier Bike Share); the subtitle, source line and footer say so on screen.",
            "The drawing code reads inputs/bike_share_trips.csv at render time; no trip values are typed into the chart code, and all annotation numbers are derived from the CSV rows.",
            "Bar values shown on screen (6.8 … 28.7) use the CSV's one-decimal precision; axis unit is 'Trips (thousands)'.",
        ],
    }
    dest = out / "manifest.json"
    dest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[manifest] wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

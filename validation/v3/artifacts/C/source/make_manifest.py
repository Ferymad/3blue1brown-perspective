#!/usr/bin/env python3
"""Write out/C/manifest.json for the final Task C build.

Run with the toolkit venv Python so the Manim / NumPy versions are the ones
that actually rendered the clip.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ver(cmd: list[str]) -> str:
    try:
        out = subprocess.run(cmd, text=True, capture_output=True, timeout=20)
        text = (out.stdout or out.stderr).strip().splitlines()
        return text[0] if text else "unknown"
    except Exception as exc:  # noqa: BLE001
        return f"unknown ({exc})"


def file_entry(root: Path, path: Path, role: str) -> dict:
    return {
        "path": str(path.relative_to(root)),
        "role": role,
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="Task C workspace root")
    ap.add_argument("--start-iso", required=True)
    ap.add_argument("--start-epoch", type=float, required=True)
    ap.add_argument("--render-seconds", type=float, required=True)
    ap.add_argument("--manim-exit", type=int, required=True)
    ap.add_argument("--verify-exit", type=int, required=True)
    ap.add_argument("--trace-exit", type=int, required=True)
    ap.add_argument("--matrix", default="3,1,2,2")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    out = root / "out" / "C"
    src = root / "source"
    end_epoch = time.time()
    end_iso = datetime.fromtimestamp(end_epoch, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    total = round(end_epoch - args.start_epoch, 3)

    import manim  # noqa: PLC0415
    import numpy  # noqa: PLC0415

    media = {}
    vjson = out / "verification.json"
    if vjson.is_file():
        media = json.loads(vjson.read_text()).get("media", {})

    outputs = []
    for name, role in [
        ("artifact.mp4", "final silent H.264 yuv420p 1920x1080 30 fps video"),
        ("trace.json", "machine-readable truth record computed from the matrix"),
        ("artifact-contact-sheet.jpg", "3x2 contact sheet extracted from artifact.mp4"),
        ("verification.json", "toolkit verify_render.py report for artifact.mp4"),
        ("README.md", "what the animation shows, reproduction, simplifications"),
    ]:
        p = out / name
        if p.is_file():
            outputs.append(file_entry(root, p, role))
    log = out / "render.log"
    if log.is_file():
        outputs.append(file_entry(root, log, "stdout/stderr of the final build (this manifest was written last)"))

    source_files = []
    for name, role in [
        ("scene.py", "Manim CE scene: computes grid, arrows, parallelogram and readouts from the matrix"),
        ("lib/palette.py", "pinned colour palette copied from the frozen toolkit (unmodified)"),
        ("lib/style.py", "text/style helpers copied from the frozen toolkit (unmodified)"),
        ("lib/__init__.py", "package marker copied from the frozen toolkit (unmodified)"),
        ("compute_trace.py", "derives trace.json (columns, image vertices, det, area) from the matrix"),
        ("make_manifest.py", "writes this manifest"),
        ("build.sh", "reproduces the final render, trace, verification and manifest"),
    ]:
        p = src / name
        if p.is_file():
            source_files.append(file_entry(root, p, role))

    matrix = [[3, 1], [2, 2]]
    if args.matrix != "3,1,2,2":
        vals = [float(x) for x in args.matrix.split(",")]
        matrix = [[vals[0], vals[1]], [vals[2], vals[3]]]

    manifest = {
        "task_id": "C",
        "title": "A 2x2 matrix acting on the standard grid and the unit square",
        "matrix": matrix,
        "matrix_row_major": args.matrix,
        "build": {
            "entrypoint": "bash source/build.sh",
            "commands": [
                "cd source && \"$THREEB1B_PYTHON\" -m manim -qh --fps 30 --disable_caching --media_dir build/media scene.py MatrixGridScene",
                "cp build/media/videos/scene/1080p30/MatrixGridScene.mp4 ../out/C/artifact.mp4",
                "\"$THREEB1B_PYTHON\" compute_trace.py --matrix \"3,1,2,2\" --out ../out/C/trace.json --duration <ffprobe duration> --final-hold-from 11.26",
                "python3 <frozen-skill>/toolkit/verify_render.py out/C/artifact.mp4 --expect-width 1920 --expect-height 1080 --expect-fps 30 --expect-codec h264 --min-duration 15 --max-duration 25 --contact-sheet out/C/artifact-contact-sheet.jpg --frames-dir out/C/frames --json-out out/C/verification.json",
                "\"$THREEB1B_PYTHON\" make_manifest.py --root <workspace> ...",
            ],
            "toolkit_venv_python": sys.executable,
            "toolkit_home": str(Path("~/.cache/3b1b-toolkit").expanduser()),
            "scene": "MatrixGridScene",
            "quality": "Manim -qh: 1920x1080, 30 fps, H.264/yuv420p, silent",
            "environment_overrides": {"THREEB1B_MATRIX": args.matrix},
        },
        "versions": {
            "python": sys.version.split()[0],
            "manim": manim.__version__,
            "numpy": numpy.__version__,
            "ffmpeg": ver(["ffmpeg", "-version"]),
            "ffprobe": ver(["ffprobe", "-version"]),
            "platform": platform.platform(),
            "toolkit": "frozen-skill/toolkit (Manim CE linear recipe adapted; own scene, own verification)",
        },
        "timing": {
            "start_utc": args.start_iso,
            "end_utc": end_iso,
            "render_wall_clock_seconds": round(args.render_seconds, 3),
            "total_build_wall_clock_seconds": total,
        },
        "status": {
            "manim_exit_code": args.manim_exit,
            "verify_exit_code": args.verify_exit,
            "trace_exit_code": args.trace_exit,
            "verification_ok": json.loads(vjson.read_text()).get("ok") if vjson.is_file() else None,
        },
        "media": media,
        "outputs": outputs,
        "source_files": source_files,
        "fallback_or_deviation": {
            "fallback": "none",
            "deviation_from_builtin_linear_recipe": (
                "The built-in linear recipe renders 12.6 s and lacks unit-square/image labels and a readable final hold. "
                "This workspace uses an adapted scene (source/scene.py) with the same matrix interface and palette: "
                "custom integer grid clipped to the plotting rectangle, coloured original/image basis arrows, "
                "labelled unit square and image parallelogram, area rows, det line and a 5.9 s final hold. "
                "The frozen toolkit was used read-only for its venv, library helpers, verifier and contact sheet."
            ),
            "eigen_directions": "optional item omitted (not shown on screen, not in trace.json as shown)",
            "audio": "none by design (silent)",
        },
    }

    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[manifest] wrote {out / 'manifest.json'} ({len(outputs)} outputs, {len(source_files)} source files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

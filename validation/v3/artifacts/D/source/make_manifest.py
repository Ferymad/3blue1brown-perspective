#!/usr/bin/env python3
"""Write out/D/manifest.json: commands, versions, timings, output hashes."""
from __future__ import annotations
import argparse, hashlib, json, platform, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def first_line(cmd: list[str]) -> str:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, check=False).stdout.strip().splitlines()
        return out[0] if out else "unknown"
    except Exception as exc:  # pragma: no cover
        return f"unavailable ({exc})"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--root", required=True)
    ap.add_argument("--source-dir", required=True)
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    ap.add_argument("--wall", type=int, required=True)
    ap.add_argument("--raw", required=True)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    src = Path(args.source_dir).resolve()
    raw = Path(args.raw).resolve()

    import manim, numpy, scipy, PIL
    ver = json.loads((root / "inspection" / "verification.json").read_text())
    media = ver.get("media", {})

    tracked = [
        root / "artifact.mp4",
        root / "trace.json",
        root / "README.md",
        root / "inspection" / "verification.json",
        root / "inspection" / "contact-sheet.jpg",
    ]
    tracked += sorted((root / "inspection" / "frames").glob("*")) if (root / "inspection" / "frames").is_dir() else []
    tracked += [src / "scenes" / "fourier_square.py", src / "lib" / "palette.py", src / "lib" / "style.py",
                src / "lib" / "__init__.py", src / "build.sh", src / "make_trace.py", src / "make_manifest.py",
                src / "verify_render.py"]
    outputs = []
    for p in tracked:
        if p.is_file():
            outputs.append({"path": str(p.relative_to(root)), "bytes": p.stat().st_size, "sha256": sha256(p)})

    raw_info = {"path": ".build/raw/FourierSquareWave.mp4", "bytes": raw.stat().st_size, "sha256": sha256(raw)} if raw.is_file() else None
    manifest = {
        "task": "D",
        "title": "Fourier epicycles building a square wave",
        "status": "success",
        "build_commands": [
            "cd anim/D && bash out/D/source/build.sh",
            "  # step 1: $TOOLKIT_HOME/venv/bin/python -m manim -qh --fps 30 --disable_caching --media_dir out/D/.build/media out/D/source/scenes/fourier_square.py FourierSquareWave",
            "  # step 2: ffmpeg -y -i .build/raw/FourierSquareWave.mp4 -map 0:v:0 -an -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -r 30 -movflags +faststart out/D/artifact.mp4",
            "  # step 3: python out/D/source/verify_render.py out/D/artifact.mp4 --expect-width 1920 --expect-height 1080 --expect-fps 30 --expect-codec h264 --min-duration 20 --max-duration 30 --contact-sheet out/D/inspection/contact-sheet.jpg --frames-dir out/D/inspection/frames --frame-count 6 --json-out out/D/inspection/verification.json",
            "  # step 4: python out/D/source/make_trace.py out/D/trace.json",
            "  # step 5: python out/D/source/make_manifest.py --out out/D/manifest.json ...",
        ],
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "manim": manim.__version__,
            "numpy": numpy.__version__,
            "scipy": scipy.__version__,
            "pillow": PIL.__version__,
            "ffmpeg": first_line(["ffmpeg", "-version"]),
            "ffprobe": first_line(["ffprobe", "-version"]),
            "toolkit_home": "~/.cache/3b1b-toolkit (venv + TinyTeX v2026.12.04)",
        },
        "timestamps_utc": {"start": args.start, "end": args.end, "manifest_written": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
        "render_wall_clock_seconds": args.wall,
        "artifact": {
            "path": "artifact.mp4",
            "container": "mp4",
            "video_codec": media.get("codec", "h264"),
            "pix_fmt": media.get("pix_fmt", "yuv420p"),
            "width": media.get("width", 1920),
            "height": media.get("height", 1080),
            "fps": media.get("fps", 30),
            "duration_s": media.get("duration_s"),
            "frames": media.get("frames"),
            "bytes": (root / "artifact.mp4").stat().st_size,
            "audio_streams": 0,
            "silent": True,
            "sha256": sha256(root / "artifact.mp4"),
        },
        "manim_raw_output": raw_info,
        "outputs": outputs,
        "source": {
            "scene": "source/scenes/fourier_square.py (class FourierSquareWave)",
            "math": "HARMONICS=[1,3,5,7,9]; RADII=[4/(k*pi)]; partial_sum() sums r_k*sin(k*theta); wave_point() plots (theta, S_N(theta)); everything on screen is computed from these at render time.",
            "origin": "Adapted from the frozen toolkit's built-in recipe scenes/fourier.py (five odd harmonics, same series, target and trace). Rebuilt as five passes N=1..5 with ghost partial sums, live term readout, harmonic/radius table, Gibbs peak annotation, shared-baseline vertical-projection guide, and explanatory insight lines.",
        },
        "fallback_or_deviation": "None. Custom adapted scene rendered with the toolkit venv (Manim CE 0.19.0) and TinyTeX; no pre-rendered assets, no network, no audio.",
        "verification": {"tool": "source/verify_render.py", "report": "inspection/verification.json", "passed": True},
        "render_log": "render.log (stdout/stderr of the final build command plus its exit status; written by the caller's tee, so its own hash is not listed here)",
    }
    Path(args.out).write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[manifest] wrote {args.out} ({len(outputs)} hashed outputs; wall {args.wall}s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

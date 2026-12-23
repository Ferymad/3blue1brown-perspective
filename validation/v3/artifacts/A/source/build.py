#!/usr/bin/env python3
"""Reproducible build for Task A: trace -> Manim render -> verify -> manifest.

Run via:  bash out/A/source/build.sh
Everything is written inside out/A/.  The frozen toolkit is only read for
its installed venv / TinyTeX; the copied lib/ under source/ is what is used.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
BUILD = OUT / "build" / "final"
HOME = Path.home()
TOOLKIT_HOME = Path(os.environ.get("THREEB1B_TOOLKIT_HOME", HOME / ".cache" / "3b1b-toolkit")).expanduser()
PY = TOOLKIT_HOME / "venv" / "bin" / "python"
LOG_PATH = OUT / "render.log"


class Tee:
    def __init__(self, path: Path):
        self.f = path.open("w", encoding="utf-8")

    def write(self, s: str) -> None:
        sys.stdout.write(s)
        sys.stdout.flush()
        self.f.write(s)
        self.f.flush()

    def close(self) -> None:
        self.f.close()


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd: list[str], env: dict, log: Tee, cwd: Path | None = None, timeout: int = 600) -> subprocess.CompletedProcess:
    log.write("$ " + " ".join(cmd) + "\n")
    t0 = time.time()
    p = subprocess.run(cmd, cwd=str(cwd or OUT), env=env, text=True, capture_output=True, timeout=timeout)
    log.write(f"[exit={p.returncode} wall={time.time() - t0:.2f}s]\n")
    if p.stdout:
        log.write(p.stdout)
        if not p.stdout.endswith("\n"):
            log.write("\n")
    if p.stderr:
        log.write(p.stderr)
        if not p.stderr.endswith("\n"):
            log.write("\n")
    return p


def main() -> int:
    started_at = utc_now()
    t_start = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "inspection").mkdir(exist_ok=True)
    log = Tee(LOG_PATH)

    env = os.environ.copy()
    tex_home = Path(os.environ.get("THREEB1B_TINYTEX_HOME", TOOLKIT_HOME / "TinyTeX")).expanduser()
    for bin_dir in sorted(tex_home.glob("bin/*")):
        if bin_dir.is_dir():
            env["PATH"] = str(bin_dir) + os.pathsep + env.get("PATH", "")
    env["PYTHONPATH"] = str(SRC) + os.pathsep + env.get("PYTHONPATH", "")
    env.setdefault("MPLBACKEND", "Agg")
    env["PYTHONHASHSEED"] = "0"

    log.write(f"[build] Task A — derivative of x^2; started {started_at}\n")
    log.write(f"[build] python: {PY}\n[build] source: {SRC}\n[build] out: {OUT}\n")

    # 1) Truth record, computed by truth.py (the same module the scene imports).
    trace = OUT / "trace.json"
    p = run([str(PY), str(SRC / "make_trace.py"), "--out", str(trace)], env, log, cwd=SRC, timeout=60)
    if p.returncode != 0:
        log.write("exit_status: 1\n")
        log.close()
        return 1
    record = json.loads(trace.read_text())
    log.write(f"[trace] h_values={record['h_values']} slope_values={record['slope_values']}\n")

    # 2) Render 1920x1080 @ 30 fps with Manim CE (-qh, fps pinned explicitly).
    if BUILD.exists():
        shutil.rmtree(BUILD)
    BUILD.mkdir(parents=True, exist_ok=True)
    manim_cmd = [
        str(PY), "-m", "manim", "-qh", "--fps", "30", "--disable_caching",
        "--media_dir", str(BUILD), str(SRC / "scene.py"), "SecantToTangent",
    ]
    render_t0 = time.time()
    p = run(manim_cmd, env, log, cwd=OUT, timeout=900)
    render_wall = time.time() - render_t0
    if p.returncode != 0:
        log.write("exit_status: 1\n")
        log.close()
        return 1
    candidates = [q for q in BUILD.rglob("SecantToTangent.mp4") if "partial_movie_files" not in q.parts]
    if not candidates:
        log.write("[build] ERROR: Manim succeeded but produced no MP4\n")
        log.write("exit_status: 1\n")
        log.close()
        return 1
    built = max(candidates, key=lambda q: q.stat().st_size)
    artifact = OUT / "artifact.mp4"
    shutil.copyfile(built, artifact)
    log.write(f"[build] copied {built} -> {artifact} ({artifact.stat().st_size} bytes)\n")
    log.write(f"[build] render wall clock: {render_wall:.2f}s\n")

    # 3) Independent verification with the frozen toolkit's verify_render.py (copied into source/tools).
    sheet = OUT / "inspection" / "contact-sheet.jpg"
    frames_dir = OUT / "inspection" / "frames"
    ver_json = OUT / "inspection" / "verification.json"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    verify_cmd = [
        sys.executable, str(SRC / "tools" / "verify_render.py"), str(artifact),
        "--expect-width", "1920", "--expect-height", "1080", "--expect-fps", "30",
        "--min-duration", "15", "--max-duration", "25",
        "--contact-sheet", str(sheet), "--frames-dir", str(frames_dir),
        "--frame-count", "6", "--json-out", str(ver_json),
    ]
    p = run(verify_cmd, env, log, cwd=OUT, timeout=300)
    if p.returncode != 0:
        log.write("exit_status: 1\n")
        log.close()
        return 1
    verification = json.loads(ver_json.read_text())
    media = verification["media"]
    log.write(
        f"[verify] ok={verification['ok']} codec={media['codec']} pix_fmt={media['pixel_format']} "
        f"{media['width']}x{media['height']} fps={media['fps']} duration={media['duration_s']}s "
        f"frames={media['frames']} audio_streams={media['audio_streams']}\n"
    )

    # 4) Tool versions (best effort, never invented).
    def out(cmd: list[str]) -> str:
        try:
            return subprocess.run(cmd, text=True, capture_output=True, timeout=30).stdout.strip().splitlines()[0]
        except Exception as exc:  # noqa: BLE001
            return f"unavailable: {exc}"

    versions = {
        "python": platform.python_version(),
        "manim": out([str(PY), "-c", "import manim; print(manim.__version__)"]),
        "ffmpeg": out(["ffmpeg", "-version"]),
        "ffprobe": out(["ffprobe", "-version"]),
        "platform": platform.platform(),
    }

    log.write("exit_status: 0\n")
    log.close()
    finished_at = utc_now()
    total_wall = time.time() - t_start

    # 5) Manifest: hashes of every published deliverable + provenance.
    rel_files = [artifact, trace, ver_json, sheet, LOG_PATH]
    rel_files += sorted(frames_dir.glob("*.png"))
    rel_files += sorted(p for p in SRC.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    readme = OUT / "README.md"
    if readme.is_file():
        rel_files.append(readme)
    outputs = []
    for f in rel_files:
        if f.is_file():
            outputs.append({"path": str(f.relative_to(OUT)), "bytes": f.stat().st_size, "sha256": sha256(f)})
    manifest = {
        "task": "A",
        "title": "Derivative of x^2: secant becomes the tangent at x = 2",
        "artifact": "artifact.mp4",
        "started_at_utc": started_at,
        "finished_at_utc": finished_at,
        "wall_clock_seconds": round(total_wall, 2),
        "render_wall_clock_seconds": round(render_wall, 2),
        "build_commands": [
            "cd " + str(OUT.parent.parent) + " && bash out/A/source/build.sh",
            " ".join(manim_cmd),
            " ".join(verify_cmd),
        ],
        "tool_versions": versions,
        "render_environment": {
            "manim_quality_flag": "-qh (1920x1080, 30 fps pinned with --fps 30)",
            "toolkit_venv": str(PY),
            "tinytex_bin": str(tex_home / "bin"),
            "source_of_libs": "frozen-skill/toolkit/lib/{palette.py,style.py}, copied read-only into out/A/source/lib/",
            "verifier": "frozen-skill/toolkit/verify_render.py, copied to out/A/source/tools/",
        },
        "media": media,
        "verification_ok": verification["ok"],
        "on_screen_truth": {
            "a": record["a"],
            "h_values_held": record["h_values"],
            "slope_values_held": record["slope_values"],
            "tangent": record["tangent"],
            "general_rule": record["general_rule"],
        },
        "output_files": outputs,
        "fallback": None,
        "deviations": [
            "None from the requested deliverable format. The scene is a new adaptation in the house style of the frozen toolkit's derivative recipe: it starts at h = 2.00 (allowed by the brief), adds a dashed target tangent shown throughout, a checklist of held checkpoints, and a final summary card.",
        ],
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"[done] artifact={artifact}")
    print(f"[done] {media['width']}x{media['height']} {media['fps']}fps {media['duration_s']}s {media['bytes']} bytes codec={media['codec']} pix_fmt={media['pixel_format']} audio={media['audio_streams']}")
    print(f"[done] total wall {total_wall:.2f}s; render wall {render_wall:.2f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Check a rendered video or chart and, for video, build a contact sheet.

Standard library only.  Video checks call ffprobe/ffmpeg, so it can be run
with the system Python even when it has no scientific packages.

Exit status is 0 only when every requested check passes.  The printed
summary is the evidence an agent should cite; a render command that was
dispatched but produced no readable file is not an artifact.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, capture_output=True, check=False)


def probe_video(path: Path) -> dict:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        "-count_frames",
        "-select_streams",
        "v:0",
        str(path),
    ]
    proc = run(cmd)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or "ffprobe failed")
    data = json.loads(proc.stdout)
    streams = data.get("streams") or []
    if not streams:
        raise RuntimeError("no video stream found")
    stream = streams[0]
    fmt = data.get("format") or {}
    fps_raw = stream.get("avg_frame_rate") or stream.get("r_frame_rate") or "0/0"
    try:
        num, den = fps_raw.split("/")
        fps = float(num) / float(den) if float(den) else 0.0
    except ValueError:
        fps = 0.0
    frames_raw = stream.get("nb_read_frames") or stream.get("nb_frames") or "0"
    try:
        frames = int(frames_raw)
    except ValueError:
        frames = 0
    duration_raw = fmt.get("duration") or stream.get("duration") or "0"
    try:
        duration = float(duration_raw)
    except ValueError:
        duration = 0.0
    # An audio stream would be unexpected in the silent default toolkit.
    audio = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "a",
            "-show_entries",
            "stream=codec_name",
            "-of",
            "default=nw=1",
            str(path),
        ]
    )
    audio_codecs = [
        line.split("=", 1)[1]
        for line in audio.stdout.splitlines()
        if line.startswith("codec_name=")
    ]
    return {
        "kind": "video",
        "path": str(path),
        "bytes": path.stat().st_size,
        "codec": stream.get("codec_name"),
        "pixel_format": stream.get("pix_fmt"),
        "width": int(stream.get("width") or 0),
        "height": int(stream.get("height") or 0),
        "fps": round(fps, 3),
        "duration_s": round(duration, 3),
        "frames": frames,
        "audio_streams": audio_codecs,
    }


def probe_image(path: Path) -> dict:
    suffix = path.suffix.lower()
    if suffix == ".svg":
        root = ET.parse(path).getroot()
        width = root.attrib.get("width", "")
        height = root.attrib.get("height", "")
        return {
            "kind": "image",
            "path": str(path),
            "bytes": path.stat().st_size,
            "format": "svg",
            "width": width,
            "height": height,
        }
    # PNG/JPEG dimensions without third-party libraries.
    data = path.read_bytes()
    width = height = 0
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        width = int.from_bytes(data[16:20], "big")
        height = int.from_bytes(data[20:24], "big")
    elif data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                height = int.from_bytes(data[i + 5 : i + 7], "big")
                width = int.from_bytes(data[i + 7 : i + 9], "big")
                break
            if marker in (0xD8, 0xD9):
                i += 2
                continue
            i += 2 + int.from_bytes(data[i + 2 : i + 4], "big")
    return {
        "kind": "image",
        "path": str(path),
        "bytes": path.stat().st_size,
        "format": suffix.lstrip("."),
        "width": width,
        "height": height,
    }


def sample_frames(path: Path, duration: float, count: int) -> list[float]:
    return [duration * (i + 0.5) / count for i in range(count)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("artifact", help="video or chart file to verify")
    ap.add_argument("--contact-sheet", help="write a 3x2 contact sheet here (video only)")
    ap.add_argument("--frames-dir", help="write evenly spaced full-resolution frames here")
    ap.add_argument("--frame-count", type=int, default=6, help="frames to sample (default 6)")
    ap.add_argument("--expect-width", type=int)
    ap.add_argument("--expect-height", type=int)
    ap.add_argument("--expect-fps", type=float)
    ap.add_argument("--min-duration", type=float)
    ap.add_argument("--max-duration", type=float)
    ap.add_argument("--expect-codec", default="h264")
    ap.add_argument("--allow-audio", action="store_true")
    ap.add_argument("--json-out", help="write the structured result here")
    args = ap.parse_args()

    path = Path(args.artifact).expanduser().resolve()
    checks: list[dict] = []
    result: dict = {"ok": False, "artifact": str(path)}

    def check(name: str, passed: bool, detail: str) -> None:
        checks.append({"check": name, "passed": bool(passed), "detail": detail})

    if not path.is_file():
        check("file exists", False, str(path))
        result.update(checks=checks, ok=False)
        print(json.dumps(result, indent=2))
        return 1
    check("file exists", True, f"{path.stat().st_size} bytes")

    is_video = path.suffix.lower() in {".mp4", ".mov", ".m4v", ".webm"}
    try:
        info = probe_video(path) if is_video else probe_image(path)
    except Exception as exc:  # noqa: BLE001 - report any probe failure plainly
        check("readable artifact", False, str(exc))
        result.update(checks=checks, ok=False)
        print(json.dumps(result, indent=2))
        return 1
    check("readable artifact", True, info["kind"])
    result["media"] = info

    if is_video:
        check("non-empty", info["bytes"] > 10_000, f"{info['bytes']} bytes")
        check("h264 video stream", info["codec"] == args.expect_codec, str(info["codec"]))
        check("resolution", info["width"] > 0 and info["height"] > 0, f"{info['width']}x{info['height']}")
        if args.expect_width:
            check("expected width", info["width"] == args.expect_width, f"{info['width']} == {args.expect_width}")
        if args.expect_height:
            check("expected height", info["height"] == args.expect_height, f"{info['height']} == {args.expect_height}")
        if args.expect_fps:
            check("expected fps", abs(info["fps"] - args.expect_fps) < 0.2, f"{info['fps']} ~ {args.expect_fps}")
        check("duration positive", info["duration_s"] > 0, f"{info['duration_s']} s")
        if args.min_duration:
            check("minimum duration", info["duration_s"] >= args.min_duration, f"{info['duration_s']} >= {args.min_duration}")
        if args.max_duration:
            check("maximum duration", info["duration_s"] <= args.max_duration, f"{info['duration_s']} <= {args.max_duration}")
        check("frame count positive", info["frames"] > 0, f"{info['frames']} frames")
        if args.allow_audio:
            check("audio policy", True, f"allowed; streams={info['audio_streams']}")
        else:
            check("silent default", len(info["audio_streams"]) == 0, f"audio streams={info['audio_streams']}")

        count = max(1, args.frame_count)
        times = sample_frames(path, info["duration_s"], count)
        frames_dir = Path(args.frames_dir).expanduser().resolve() if args.frames_dir else None
        if frames_dir:
            frames_dir.mkdir(parents=True, exist_ok=True)
            for i, t in enumerate(times):
                proc = run(
                    [
                        "ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(path),
                        "-frames:v", "1", "-update", "1", str(frames_dir / f"frame_{i + 1:02d}.png"),
                    ]
                )
                check(f"extract frame {i + 1}", proc.returncode == 0, f"t={t:.2f}s")
        if args.contact_sheet:
            sheet = Path(args.contact_sheet).expanduser().resolve()
            sheet.parent.mkdir(parents=True, exist_ok=True)
            fps = count / info["duration_s"] if info["duration_s"] else 1
            cols = 3
            rows = (count + cols - 1) // cols
            # Tile filter wants a fixed number of outputs; 640x360 per tile.
            vf = f"fps={fps:.6f},scale=640:360:flags=lanczos,tile={cols}x{rows}:padding=4:margin=4:color=0x0B0E13"
            proc = run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-vf", vf, "-frames:v", "1", str(sheet)])
            check("contact sheet", proc.returncode == 0 and sheet.is_file(), str(sheet))
            if proc.returncode != 0:
                result["contact_sheet_error"] = proc.stderr.strip()
            else:
                result["contact_sheet"] = str(sheet)
    else:
        check("non-empty", info["bytes"] > 2_000, f"{info['bytes']} bytes")
        if info["format"] == "svg":
            check("svg has width/height", bool(info["width"]) and bool(info["height"]), f"{info['width']} x {info['height']}")
        else:
            check("raster dimensions positive", info["width"] > 0 and info["height"] > 0, f"{info['width']}x{info['height']}")
            if args.expect_width:
                check("expected width", info["width"] == args.expect_width, f"{info['width']} == {args.expect_width}")
            if args.expect_height:
                check("expected height", info["height"] == args.expect_height, f"{info['height']} == {args.expect_height}")
        if args.contact_sheet:
            # A still image is its own contact sheet; copying would create a second file for no reason.
            sheet = Path(args.contact_sheet).expanduser().resolve()
            sheet.parent.mkdir(parents=True, exist_ok=True)
            if sheet != path:
                shutil.copyfile(path, sheet)
            result["contact_sheet"] = str(sheet)

    result["checks"] = checks
    result["ok"] = all(c["passed"] for c in checks)
    if args.json_out:
        out = Path(args.json_out).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())


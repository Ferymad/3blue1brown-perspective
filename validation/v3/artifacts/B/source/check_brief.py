#!/usr/bin/env python3
"""Independent Task B acceptance checks for out/B/artifact.mp4.

This script is deliberately separate from the renderer.  It:
  1. re-reads the supplied CSV and checks the copy's SHA-256 and every value;
  2. recomputes the sum and peak with Decimal and checks trace.json against them;
  3. checks the annotation claims (July peak 28.7, total 145.0, August dip 3.6);
  4. probes artifact.mp4 with ffprobe for codec, size, fps, duration and silence;
  5. extracts the last frame from the encoded MP4 and measures each bar's pixel
     top and bottom, checking the shared zero baseline and that bar heights are
     proportional to the CSV values.

Usage:  python3 check_brief.py [--out-dir out/B] [--json-out report.json]
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

EXPECTED_CSV_SHA256 = "8d6a5ed73b6a9c002f1d8ef5b086a949fd232b11dfd09695a1c43c2858b8428a"

# Geometry constants from the chart code (fractions of the 1920x1080 figure).
AX_LEFT, AX_BOTTOM, AX_WIDTH, AX_HEIGHT = 0.085, 0.165, 0.875, 0.507
XLIM_LEFT, XLIM_RIGHT = -0.6, 7.4
FIG_W, FIG_H = 1920, 1080
BLUE = (88, 196, 221)    # #58C4DD
YELLOW = (244, 211, 69)  # #F4D345


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ffprobe_json(path: Path) -> dict:
    cmd = [
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", "-count_frames", str(path),
    ]
    proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError("ffprobe failed: " + proc.stderr.strip())
    return json.loads(proc.stdout)


def extract_last_frame(artifact: Path, frame_index: int, dest: Path) -> None:
    vf = f"select=eq(n\\,{frame_index})"
    cmd = [
        "ffmpeg", "-v", "error", "-y", "-i", str(artifact), "-vf", vf,
        "-fps_mode", "passthrough", "-frames:v", "1", str(dest),
    ]
    proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
    if proc.returncode != 0 or not dest.is_file():
        raise RuntimeError("frame extraction failed: " + proc.stderr.strip())


def measure_bars(artifact: Path, rows: list[dict], peak_label: str,
                 y_axis_max: float, last_frame: int) -> list[dict]:
    """Measure visible coloured bar runs in the final encoded frame."""
    import numpy as np
    from PIL import Image

    with tempfile.TemporaryDirectory(prefix="taskb-frame-") as td:
        png = Path(td) / "last_frame.png"
        extract_last_frame(artifact, last_frame, png)
        rgb = np.asarray(Image.open(png).convert("RGB")).astype(float)

    n = len(rows)
    peak_value = max(float(r["trips_thousands"]) for r in rows)
    nominal_baseline = (1.0 - AX_BOTTOM) * FIG_H
    y_start = int(round(nominal_baseline)) - 4
    out = []
    for i, row in enumerate(rows):
        value = float(row["trips_thousands"])
        x_exact = (AX_LEFT + AX_WIDTH * ((i - XLIM_LEFT) / (XLIM_RIGHT - XLIM_LEFT))) * FIG_W
        xc = int(round(x_exact))
        target = np.array(YELLOW if row["month"] == peak_label else BLUE, dtype=float)
        dist = np.linalg.norm(rgb[:, xc, :] - target, axis=1)
        match = dist < 70.0
        if not bool(match[y_start]):
            raise AssertionError(f"{row['month']}: no bar fill colour at x={xc}, y={y_start} (dist={dist[y_start]:.1f})")
        y = y_start
        while y > 0 and bool(match[y - 1]):
            y -= 1
        top = y
        y = y_start
        while y < FIG_H - 1 and bool(match[y + 1]):
            y += 1
        bottom = y
        nominal_top = (1.0 - (AX_BOTTOM + AX_HEIGHT * (value / y_axis_max))) * FIG_H
        out.append({
            "month": row["month"],
            "value": value,
            "x_px": round(x_exact, 1),
            "top_px": int(top),
            "bottom_px": int(bottom),
            "height_px": int(bottom - top + 1),
            "nominal_top_px": round(nominal_top, 2),
            "nominal_bottom_px": round(nominal_baseline, 2),
            "fill_colour": "yellow" if row["month"] == peak_label else "blue",
            "colour_distance": round(float(dist[y_start]), 2),
        })
    peak_h = max(b["height_px"] for b in out if b["month"] == peak_label)
    for b in out:
        b["value_implied_by_height"] = round(b["height_px"] / peak_h * peak_value, 3)
        b["value_error"] = round(b["value_implied_by_height"] - b["value"], 4)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out-dir", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()
    out_dir = Path(args.out_dir).expanduser().resolve()
    artifact = out_dir / "artifact.mp4"
    csv_path = out_dir / "inputs" / "bike_share_trips.csv"
    trace_path = out_dir / "trace.json"

    results: list[dict] = []

    def check(name: str, ok: bool, detail) -> bool:
        results.append({"check": name, "ok": bool(ok), "detail": detail})
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
        return bool(ok)

    # 1. CSV copy and trace rows -------------------------------------------------
    csv_sha = sha256_file(csv_path)
    check("input CSV unchanged", csv_sha == EXPECTED_CSV_SHA256, csv_sha)
    with csv_path.open(newline="", encoding="utf-8") as fh:
        raw_rows = list(csv.DictReader(fh))
    csv_months = [r["month"].strip() for r in raw_rows]
    csv_dec = [Decimal(r["trips_thousands"].strip()) for r in raw_rows]
    trace = json.loads(trace_path.read_text(encoding="utf-8"))
    check("trace task id", trace.get("task") == "B", trace.get("task"))
    check("trace input path", trace.get("input") == "inputs/bike_share_trips.csv", trace.get("input"))
    trace_months = [r.get("month") for r in trace.get("rows", [])]
    trace_names = [r.get("trips_thousands") for r in trace.get("rows", [])]
    try:
        trace_dec = [Decimal(str(v)) for v in trace_names]
        rows_ok = trace_months == csv_months and trace_dec == csv_dec
    except Exception:
        rows_ok = False
    check("trace rows match CSV", rows_ok, f"{len(trace_months)} rows; {list(zip(trace_months, trace_names))}")
    check("eight months present", csv_months == ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"], csv_months)

    # 2. Sum and peak ------------------------------------------------------------
    total = sum(csv_dec, Decimal("0"))
    trace_total = Decimal(str(trace.get("total_thousands")))
    check("total = sum of rows and trace total", total == Decimal("145.0") and trace_total == total,
          f"sum={total}, trace={trace_total}")
    peak_i = max(range(len(csv_dec)), key=lambda i: csv_dec[i])
    peak = trace.get("peak", {})
    check("peak is July 28.7", csv_months[peak_i] == "Jul" and csv_dec[peak_i] == Decimal("28.7")
          and peak.get("month") == "Jul" and Decimal(str(peak.get("trips_thousands"))) == Decimal("28.7"),
          f"CSV={csv_months[peak_i]} {csv_dec[peak_i]}, trace={peak}")

    # 3. Axis contract and annotations --------------------------------------------
    y_axis = trace.get("y_axis", {})
    ticks = y_axis.get("ticks", [])
    equally_spaced = len(ticks) >= 3 and all(abs((ticks[i + 1] - ticks[i]) - (ticks[1] - ticks[0])) < 1e-9 for i in range(len(ticks) - 1))
    check("y axis starts at 0, linear ticks", y_axis.get("min") == 0 and ticks and ticks[0] == 0 and equally_spaced
          and y_axis.get("max", 0) >= max(csv_dec), f"min={y_axis.get('min')}, max={y_axis.get('max')}, ticks={ticks}")
    check("y axis unit", y_axis.get("unit") == "thousands of trips", y_axis.get("unit"))
    anns = trace.get("annotations", [])
    kinds = [a.get("kind") for a in anns]
    peak_ann = next((a for a in anns if a.get("kind") == "peak_callout"), {})
    total_ann = next((a for a in anns if a.get("kind") == "total_chip"), {})
    dip_ann = next((a for a in anns if a.get("kind") == "dip_note"), {})
    check("July peak annotation", "peak_callout" in kinds and peak_ann.get("target") == "Jul"
          and peak_ann.get("value_thousands") == 28.7 and "28.7" in peak_ann.get("text", "")
          and "July peak" in peak_ann.get("text", ""), peak_ann)
    check("total annotation", "total_chip" in kinds and total_ann.get("value_thousands") == 145.0
          and "145.0" in total_ann.get("text", ""), total_ann)
    drop = csv_dec[6] - csv_dec[7]
    check("August dip annotation true to CSV", "dip_note" in kinds and dip_ann.get("target") == "Aug"
          and dip_ann.get("reference") == "Jul" and Decimal(str(dip_ann.get("drop_thousands"))) == drop
          and "3.6" in dip_ann.get("text", "") and "August" in dip_ann.get("text", "")
          and "July" in dip_ann.get("text", ""), dip_ann)

    # 4. Container / stream checks ------------------------------------------------
    probe = ffprobe_json(artifact)
    streams = probe.get("streams", [])
    video = [s for s in streams if s.get("codec_type") == "video"]
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    fmt = probe.get("format", {})
    v = video[0] if video else {}
    num, den = (v.get("avg_frame_rate") or "0/1").split("/")
    fps = float(num) / float(den) if float(den) else 0.0
    duration = float(fmt.get("duration") or v.get("duration") or 0.0)
    frames = int(v.get("nb_read_frames") or v.get("nb_frames") or 0)
    check("H.264 codec", v.get("codec_name") == "h264", v.get("codec_name"))
    check("MP4 container, single video stream", "mp4" in (fmt.get("format_name") or "") and len(video) == 1,
          f"format={fmt.get('format_name')}, video_streams={len(video)}")
    check("1920x1080, yuv420p", (v.get("width"), v.get("height"), v.get("pix_fmt")) == (1920, 1080, "yuv420p"),
          f"{v.get('width')}x{v.get('height')} {v.get('pix_fmt')}")
    check("30 fps", abs(fps - 30.0) < 1e-6, v.get("avg_frame_rate"))
    check("duration in 15-25 s", 15.0 <= duration <= 25.0, f"{duration:.3f} s")
    check("frame count = round(duration*30)", frames == int(round(duration * 30)), f"{frames} frames")
    check("silent: no audio stream", len(audio) == 0, f"audio_streams={len(audio)}")
    check("non-trivial file size", artifact.stat().st_size > 50000, f"{artifact.stat().st_size} bytes")

    # 5. Pixel-level bar check on the final encoded frame --------------------------
    bars = measure_bars(artifact, raw_rows, "Jul", float(y_axis["max"]), frames - 1)
    report_lines = []
    for b in bars:
        report_lines.append(
            f"{b['month']} v={b['value']} fill[{b['top_px']}..{b['bottom_px']}] "
            f"top-error={b['top_px'] - b['nominal_top_px']:+.1f}px "
            f"value_from_height={b['value_implied_by_height']} err={b['value_error']:+.3f}"
        )
    print("[bars] " + " | ".join(report_lines))
    bottoms = [b["bottom_px"] for b in bars]
    tops = [b["top_px"] for b in bars]
    check("all eight bars visible in final frame", len(bars) == 8 and all(b["height_px"] > 20 for b in bars),
          f"heights_px={[b['height_px'] for b in bars]}")
    check("shared zero baseline", max(bottoms) - min(bottoms) <= 1 and all(abs(b - 901.8) <= 3.5 for b in bottoms),
          f"bottoms_px={bottoms}, nominal_baseline=901.8")
    check("bar top geometry vs zero-based linear axis", all(abs((b["top_px"] - b["nominal_top_px"])) <= 3.5 for b in bars),
          f"max|top_error|={max(abs(b['top_px'] - b['nominal_top_px']) for b in bars):.2f}px")
    check("bar heights proportional to CSV values", all(abs(b["value_error"]) <= 0.25 for b in bars),
          f"max|value_error|={max(abs(b['value_error']) for b in bars):.3f} thousand trips")
    check("bars rise Jan-Jul then dip in Aug", tops[6] == min(tops) and tops[7] > tops[6]
          and all(tops[i] > tops[i + 1] for i in range(6)), f"tops_px={tops}")
    check("peak bar highlighted yellow only", bars[6]["fill_colour"] == "yellow"
          and all(b["fill_colour"] == "blue" for b in bars if b["month"] != "Jul"),
          [b["fill_colour"] for b in bars])

    failed = [r for r in results if not r["ok"]]
    print(f"[summary] {len(results) - len(failed)}/{len(results)} checks passed")
    report = {
        "ok": not failed,
        "passed": len(results) - len(failed),
        "total": len(results),
        "checks": results,
        "bars": bars,
        "ffprobe": {
            "codec": v.get("codec_name"), "profile": v.get("profile"), "pix_fmt": v.get("pix_fmt"),
            "width": v.get("width"), "height": v.get("height"), "fps": fps,
            "duration_s": duration, "frames": frames, "format": fmt.get("format_name"),
            "size_bytes": artifact.stat().st_size,
            "bit_rate": fmt.get("bit_rate"), "audio_streams": len(audio),
        },
    }
    if args.json_out:
        Path(args.json_out).expanduser().write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())

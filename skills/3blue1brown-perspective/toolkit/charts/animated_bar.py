#!/usr/bin/env python3
"""Animate a bar chart from CSV: a ranked bar race or a single grow-in.

Accepted CSV shapes (column names are matched case-insensitively):
  * long:     period,label,value          (one row per label per period)
  * wide:     label,2021,2022,...         (one row per label; periods are columns)
  * snapshot: label,value                 (one period; bars grow in)

Values ease from one period to the next during the first 38% of that
period's time, then hold the exact labelled figure.  The video is silent.

Run with the toolkit's venv Python, or plain python3: the script re-execs
into the toolkit environment when Matplotlib is missing.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

try:
    import matplotlib  # noqa: F401
except ImportError:
    _home = Path(os.environ.get("THREEB1B_TOOLKIT_HOME", "~/.cache/3b1b-toolkit")).expanduser()
    _py = _home / "venv" / "bin" / "python"
    if _py.is_file():
        os.execv(str(_py), [str(_py), __file__, *sys.argv[1:]])
    print(
        "Matplotlib is not available in this Python and the toolkit venv was not found.\n"
        "Run: bash toolkit/setup.sh",
        file=sys.stderr,
    )
    raise SystemExit(2)

from theme import (  # noqa: E402
    AXIS, BACKGROUND, BLUE, DPI, GOLD, GRID, GREEN, HEIGHT, MUTED, PANEL, PURPLE, RED,
    SERIES, TEXT, WIDTH, YELLOW, apply_theme, as_float, fmt_number, read_table,
)

TOOLKIT_DIR = Path(__file__).resolve().parent.parent


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", default="animated_bar.mp4")
    ap.add_argument("--title", required=True)
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--xlabel", default="Value")
    ap.add_argument("--unit", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--duration", type=float, default=12.0)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--width", type=int, default=WIDTH)
    ap.add_argument("--height", type=int, default=HEIGHT)
    ap.add_argument("--keep-frames", action="store_true")
    ap.add_argument("--json-out", help="write a summary of periods/labels/values here")
    return ap.parse_args()


def smoothstep(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def load_race(path: str):
    fields, rows = read_table(path)
    lower = {f.lower(): f for f in fields}
    if {"period", "label", "value"} <= set(lower):
        pcol, lcol, vcol = lower["period"], lower["label"], lower["value"]
        periods: list[str] = []
        labels: list[str] = []
        values: dict[str, dict[str, float]] = {}
        for i, row in enumerate(rows):
            p, l = str(row[pcol]).strip(), str(row[lcol]).strip()
            if p not in periods:
                periods.append(p)
            if l not in labels:
                labels.append(l)
            values.setdefault(p, {})[l] = as_float(row[vcol], vcol, i + 2)
        # A missing pair is a data hole, not a zero.
        for p in periods:
            missing = [l for l in labels if l not in values[p]]
            if missing:
                raise ValueError(f"period {p!r} is missing values for {missing}")
        return periods, labels, values, "long"
    if len(fields) == 2:
        lcol, vcol = fields
        labels = [str(r[lcol]).strip() for r in rows]
        values = {"": {labels[i]: as_float(r[vcol], vcol, i + 2) for i, r in enumerate(rows)}}
        return [""], labels, values, "snapshot"
    lcol, pcols = fields[0], fields[1:]
    labels = [str(r[lcol]).strip() for r in rows]
    periods = [str(c).strip() for c in pcols]
    values = {p: {} for p in periods}
    for i, row in enumerate(rows):
        for p, c in zip(periods, pcols):
            values[p][labels[i]] = as_float(row[c], c, i + 2)
    return periods, labels, values, "wide"


def main() -> int:
    args = parse_args()
    if args.duration < 2:
        print("error: --duration must be at least 2 seconds", file=sys.stderr)
        return 2
    apply_theme()
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    import numpy as np

    periods, labels, values, shape = load_race(args.data)
    n_periods = len(periods)
    all_vals = [v for p in periods for v in values[p].values()]
    xmax = max(all_vals) * 1.17 if max(all_vals) > 0 else 1.0
    top_n = max(1, min(args.top, len(labels)))
    xlabel = args.xlabel if not args.unit or args.unit.lower() in args.xlabel.lower() else f"{args.xlabel} ({args.unit})"
    source = args.source or f"Source: {Path(args.data).name}"
    frames_total = max(2, int(round(args.duration * args.fps)))
    tmp = Path(tempfile.mkdtemp(prefix="3b1b-bar-"))

    W, H = args.width / DPI, args.height / DPI
    fig = plt.figure(figsize=(W, H), dpi=DPI, facecolor=BACKGROUND)

    title_lines = textwrap.wrap(args.title, width=52) or [args.title]
    fig.text(0.065, 0.945, "\n".join(title_lines), fontsize=25, fontweight="bold", color=TEXT, ha="left", va="top", linespacing=1.18)
    y = 0.94 - 0.073 * len(title_lines) - (0.034 if args.subtitle else 0.0)
    if args.subtitle:
        fig.text(0.065, y, args.subtitle, fontsize=14, color=MUTED, ha="left", va="top")
    period_text = fig.text(0.935, 0.935, periods[-1] if periods != [""] else "", fontsize=34, fontweight="bold", color=YELLOW, ha="right", va="top")
    source_text = fig.text(0.065, 0.043, source, fontsize=10.5, color=MUTED, ha="left", va="center")
    if n_periods > 1:
        fig.text(0.935, 0.043, "Bars ease between labelled periods; holds show exact figures.", fontsize=10, color=MUTED, ha="right", va="center")

    max_label = max(len(l) for l in labels)
    left = 0.30 if max_label > 13 else (0.26 if max_label > 9 else 0.21)
    top = 0.80 - 0.085 * (len(title_lines) - 1) - (0.035 if args.subtitle else 0.0)
    ax = fig.add_axes([left, 0.145, 0.925 - left, max(0.25, top - 0.145)])
    palette = SERIES
    color_for = {l: palette[i % len(palette)] for i, l in enumerate(labels)}

    def state_at(frame: int):
        t = frame / max(1, frames_total - 1)
        if n_periods == 1:
            w = smoothstep(min(1.0, t / 0.72))
            vals = {l: values[""][l] * w for l in labels}
            return vals, ""
        pos = t * n_periods
        i = min(int(pos), n_periods - 1)
        local = pos - i
        target = values[periods[i]]
        prev = {l: 0.0 for l in labels} if i == 0 else values[periods[i - 1]]
        w = smoothstep(min(1.0, local / 0.38))
        vals = {l: prev[l] * (1.0 - w) + target[l] * w for l in labels}
        return vals, periods[i]

    for frame in range(frames_total):
        vals, period_label = state_at(frame)
        ranked = sorted(((l, vals[l]) for l in labels), key=lambda kv: -kv[1])[:top_n]
        ax.clear()
        ax.set_facecolor(BACKGROUND)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(AXIS)
        ax.grid(axis="x", color=GRID, linewidth=1.0, zorder=0)
        ax.grid(axis="y", visible=False)
        ax.set_axisbelow(True)
        ax.tick_params(axis="x", colors=MUTED, labelsize=13)
        ax.tick_params(axis="y", length=0, colors=TEXT, labelsize=15 if max_label <= 15 else 13)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _pos: fmt_number(v, 0 if xmax >= 20 else 1)))
        ys = np.arange(len(ranked))
        ax.barh(ys, [max(0.0, v) for _, v in ranked], height=0.66, color=[color_for[l] for l, _ in ranked], zorder=3, edgecolor=BACKGROUND, linewidth=1.0)
        ax.set_yticks(ys)
        ax.set_yticklabels([l for l, _ in ranked])
        ax.set_xlim(0, xmax)
        ax.set_ylim(len(ranked) - 0.42, -0.58)  # rank 1 at the top
        for rank, (l, v) in enumerate(ranked):
            ax.text(v + xmax * 0.012, rank, fmt_number(v), va="center", ha="left", color=TEXT if rank > 0 else YELLOW, fontsize=15 if max_label <= 15 else 13.5, fontweight="bold" if rank == 0 else "medium", zorder=5)
        if n_periods > 1:
            period_text.set_text(period_label)
            period_text.set_color(YELLOW)
        ax.set_xlabel(xlabel, labelpad=11, color=TEXT, fontsize=14.5)
        fig.savefig(tmp / f"frame_{frame:04d}.png", dpi=DPI, facecolor=BACKGROUND, edgecolor=BACKGROUND)
        if frame % 60 == 0:
            print(f"[frames] {frame}/{frames_total}", flush=True)
    plt.close(fig)

    out = Path(args.out).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-v", "error", "-y", "-framerate", str(args.fps), "-i", str(tmp / "frame_%04d.png"),
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(out),
    ]
    proc = subprocess.run(cmd, text=True, capture_output=True)
    if proc.returncode != 0:
        print("[encode] FAILED\n" + proc.stderr[-2000:], file=sys.stderr)
        if not args.keep_frames:
            shutil.rmtree(tmp, ignore_errors=True)
        return 3
    report = out.with_suffix(".verification.json")
    verify = [
        sys.executable, str(TOOLKIT_DIR / "verify_render.py"), str(out),
        "--expect-width", str(args.width), "--expect-height", str(args.height),
        "--expect-fps", str(args.fps), "--json-out", str(report),
        "--contact-sheet", str(out.with_name(out.stem + "-contact-sheet.jpg")),
    ]
    checked = subprocess.run(verify, text=True, capture_output=True)
    if not args.keep_frames:
        shutil.rmtree(tmp, ignore_errors=True)
    if checked.returncode != 0:
        print("[verify] FAILED\n" + checked.stdout + checked.stderr, file=sys.stderr)
        return 5
    info = json.loads(report.read_text())
    if args.json_out:
        Path(args.json_out).expanduser().resolve().write_text(json.dumps({"shape": shape, "periods": periods, "labels": labels, "values": values, "output": str(out)}, indent=2) + "\n")
    print(f"[done] {out} ({out.stat().st_size} bytes)")
    print(f"[done] {info['media']['width']}x{info['media']['height']}  {info['media']['fps']}fps  {info['media']['duration_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())

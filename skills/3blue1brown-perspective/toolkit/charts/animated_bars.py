#!/usr/bin/env python3
"""Animated vertical bar chart from a two-column CSV.

Bars grow in input order from a zero baseline, then the complete chart holds.
Designed for monthly/quarterly snapshots where the order of the x categories
is meaningful.  Use animated_bar.py for ranked bar races.

Example (the North Pier example in the craft validation):
    python3 charts/animated_bars.py \
      --data inputs/bike_share_trips.csv --x month --y trips_thousands \
      --title "Bike-share trips climbed to a July peak, then dipped" \
      --subtitle "Hypothetical data for a fictional bike-share system" \
      --xlabel Month --ylabel Trips --unit thousands \
      --highlight Jul --note "July peak" \
      --show-total --total-unit "thousand trips" \
      --duration 16 --out out/artifact.mp4

Silent H.264 MP4, 1920x1080 at 30 fps by default.  Runs automatically in the
toolkit venv when plain python3 is used.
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
    AXIS, BACKGROUND, BLUE, DPI, GRID, HEIGHT, MUTED, PANEL, TEXT, WIDTH, YELLOW,
    apply_theme, as_float, fmt_number, read_table,
)

TOOLKIT_DIR = Path(__file__).resolve().parent.parent


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", default="animated_bars.mp4")
    ap.add_argument("--title", required=True)
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--x", help="category column (default first column)")
    ap.add_argument("--y", help="numeric value column (default second column)")
    ap.add_argument("--xlabel")
    ap.add_argument("--ylabel")
    ap.add_argument("--unit", default="")
    ap.add_argument("--highlight", default="", help="comma-separated x categories to colour and annotate")
    ap.add_argument("--note", default="", help="callout text for the first highlighted bar, e.g. 'July peak'")
    ap.add_argument("--show-total", action="store_true", help="show the sum of the y values as a summary chip")
    ap.add_argument("--total-unit", default="", help="unit phrase after the total, e.g. 'thousand trips'")
    ap.add_argument("--source", default="")
    ap.add_argument("--duration", type=float, default=15.0)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--width", type=int, default=WIDTH)
    ap.add_argument("--height", type=int, default=HEIGHT)
    ap.add_argument("--keep-frames", action="store_true")
    ap.add_argument("--json-out", help="write rows, total, peak and annotations here")
    return ap.parse_args()


def smoothstep(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def decimal_places(raw: str) -> int:
    s = str(raw).strip().replace(",", "")
    return len(s.split(".")[1]) if "." in s else 0


def format_fixed(value: float, decimals: int) -> str:
    return f"{value:,.{decimals}f}"


def main() -> int:
    args = parse_args()
    if args.duration < 4:
        print("error: --duration must be at least 4 seconds", file=sys.stderr)
        return 2
    apply_theme()
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter, MaxNLocator
    import numpy as np

    fields, rows = read_table(args.data)
    if len(fields) < 2:
        print("error: animated_bars.py needs two columns (category, value)", file=sys.stderr)
        return 2
    xcol = args.x or fields[0]
    ycol = args.y or fields[1]
    for c in (xcol, ycol):
        if c not in fields:
            print(f"error: column {c!r} not in {fields}", file=sys.stderr)
            return 2
    labels = [str(r[xcol]).strip() for r in rows]
    raw_y = [str(r[ycol]).strip() for r in rows]
    ys = [as_float(v, ycol, i + 2) for i, v in enumerate(raw_y)]
    if not all(np.isfinite(v) for v in ys):
        print("error: non-finite value in data", file=sys.stderr)
        return 2
    if any(v < 0 for v in ys):
        print("error: animated_bars.py currently expects non-negative values (zero baseline)", file=sys.stderr)
        return 2
    if len(set(labels)) != len(labels):
        print("error: category labels must be unique", file=sys.stderr)
        return 2
    decimals = max(decimal_places(v) for v in raw_y)
    total = float(sum(ys))
    peak_i = max(range(len(ys)), key=lambda i: ys[i])
    highlights = [h.strip() for h in args.highlight.split(",") if h.strip()]
    for h in highlights:
        if h not in labels:
            print(f"error: --highlight {h!r} is not an x label; available: {labels}", file=sys.stderr)
            return 2
    ylabel = args.ylabel or ycol
    if args.unit and args.unit.lower() not in ylabel.lower():
        ylabel = f"{ylabel} ({args.unit})"
    xlabel = args.xlabel or xcol
    source = args.source or f"Source: {Path(args.data).name}"
    n = len(labels)
    ymax = max(ys) if max(ys) > 0 else 1.0
    frames_total = max(2, int(round(args.duration * args.fps)))
    hold_frames = int(round(min(4.0, max(2.5, args.duration * 0.24)) * args.fps))
    grow_frames = frames_total - hold_frames
    reveal_span = max(0.8, (grow_frames / args.fps) * 0.90)
    per_bar = 0.60
    step = max(0.0, (reveal_span - per_bar) / max(1, n - 1)) if n > 1 else 0.0
    tmp = Path(tempfile.mkdtemp(prefix="3b1b-bars-"))

    W, H = args.width / DPI, args.height / DPI
    fig = plt.figure(figsize=(W, H), dpi=DPI, facecolor=BACKGROUND)
    # The total chip lives at the top right; keep the title out of its column.
    title_lines = textwrap.wrap(args.title, width=34 if args.show_total else 48) or [args.title]
    fig.text(0.065, 0.945, "\n".join(title_lines), fontsize=25, fontweight="bold", color=TEXT, ha="left", va="top", linespacing=1.18)
    sub_y = 0.94 - 0.073 * len(title_lines) - (0.023 if args.subtitle else 0.0)
    if args.subtitle:
        fig.text(0.065, sub_y, args.subtitle, fontsize=14, color=MUTED, ha="left", va="top")
    top = 0.79 - 0.078 * (len(title_lines) - 1) - (0.04 if args.subtitle else 0.0)
    ax = fig.add_axes([0.085, 0.165, 0.875, max(0.28, top - 0.165)])
    fig.text(0.065, 0.043, source, fontsize=10.5, color=MUTED, ha="left", va="center")
    fig.text(0.935, 0.043, "Bars grow in input order; the final frame holds the exact values.", fontsize=10, color=MUTED, ha="right", va="center")
    total_text = None
    if args.show_total:
        unit = f" {args.total_unit}" if args.total_unit else ""
        total_text = fig.text(
            0.935, 0.94, f"Total: {format_fixed(total, decimals)}{unit}", fontsize=15, color=TEXT,
            ha="right", va="top", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.55", facecolor=PANEL, edgecolor=GRID, linewidth=1.2),
        )
        total_text.set_alpha(0.0)
        total_text.set_visible(False)

    colors = [YELLOW if l in highlights else BLUE for l in labels]
    x = np.arange(n)
    ann_action = ""

    for frame in range(frames_total):
        t = frame / args.fps
        ax.clear()
        ax.set_facecolor(BACKGROUND)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(AXIS)
        ax.grid(axis="y", color=GRID, linewidth=1.0, zorder=0)
        ax.grid(axis="x", visible=False)
        ax.set_axisbelow(True)
        ax.tick_params(axis="x", colors=MUTED, labelsize=13.5, length=4)
        ax.tick_params(axis="y", colors=MUTED, labelsize=13, length=0)
        ax.set_xlabel(xlabel, labelpad=11, color=TEXT, fontsize=15)
        ax.set_ylabel(ylabel, labelpad=12, color=TEXT, fontsize=15)
        progress = [smoothstep((t - i * step) / per_bar) for i in range(n)]
        heights = [ys[i] * progress[i] for i in range(n)]
        bars = ax.bar(x, heights, width=min(0.68, 7.5 / max(n, 1)), color=colors, zorder=3, edgecolor=BACKGROUND, linewidth=1.2)
        ax.set_xticks(x)
        ax.set_xticklabels(labels, rotation=0 if n <= 10 else 28, ha="center" if n <= 10 else "right")
        ax.set_ylim(0, ymax * 1.30)
        ax.set_xlim(-0.6, n - 0.4)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=6, integer=False))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _pos: fmt_number(v)))
        for i in range(n):
            if progress[i] >= 0.999:
                ax.annotate(format_fixed(ys[i], decimal_places(raw_y[i])), (x[i], ys[i]), xytext=(0, 7), textcoords="offset points", ha="center", va="bottom", color=YELLOW if labels[i] in highlights else TEXT, fontsize=12.5, fontweight="bold", zorder=6)
        # Peak callout: only after the full chart is visible, on the first highlighted bar.
        if highlights and args.note and all(p >= 0.999 for p in progress):
            hi = labels.index(highlights[0])
            ax.annotate(
                args.note, xy=(x[hi], ys[hi]), xytext=(0, 50), textcoords="offset points",
                ha="center", va="bottom", color=TEXT, fontsize=13.5, fontweight="medium",
                bbox=dict(boxstyle="round,pad=0.5", facecolor=PANEL, edgecolor=YELLOW, linewidth=1.4),
                arrowprops=dict(arrowstyle="-|>", color=YELLOW, linewidth=1.7, shrinkA=3, shrinkB=22),
                zorder=9,
            )
            ann_action = f"callout on {labels[hi]}: {args.note}"
        if total_text is not None:
            start = reveal_span + per_bar * 0.6
            if t >= start:
                total_text.set_visible(True)
                total_text.set_alpha(smoothstep((t - start) / 0.5))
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
        "--expect-fps", str(args.fps), "--min-duration", "4",
        "--json-out", str(report),
        "--contact-sheet", str(out.with_name(out.stem + "-contact-sheet.jpg")),
    ]
    checked = subprocess.run(verify, text=True, capture_output=True)
    if not args.keep_frames:
        shutil.rmtree(tmp, ignore_errors=True)
    if checked.returncode != 0:
        print("[verify] FAILED\n" + checked.stdout + checked.stderr, file=sys.stderr)
        return 5
    info = json.loads(report.read_text())
    trace = {
        "kind": "animated_vertical_bars",
        "input": str(args.data),
        "rows": [{"x": labels[i], "y": ys[i]} for i in range(n)],
        "total": total,
        "peak": {"x": labels[peak_i], "y": ys[peak_i]},
        "y_axis": {"min": 0, "unit": args.unit},
        "annotations": [a for a in [ann_action, (f"total = {format_fixed(total, decimals)}" if args.show_total else "")] if a],
        "duration_s": args.duration,
    }
    if args.json_out:
        Path(args.json_out).expanduser().resolve().write_text(json.dumps(trace, indent=2) + "\n")
    print(f"[done] {out} ({out.stat().st_size} bytes)")
    print(f"[done] {info['media']['width']}x{info['media']['height']}  {info['media']['fps']}fps  {info['media']['duration_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())

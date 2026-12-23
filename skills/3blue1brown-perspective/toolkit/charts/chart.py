#!/usr/bin/env python3
"""Render a labelled static chart from real CSV data.

Kinds: line, bar, scatter, histogram, annotated.
The title and axis labels are required (directly or via --spec); a chart
without them is rejected rather than quietly produced.

Examples:
    python charts/chart.py --kind line --data charts/data/sample_monthly_sales.csv \
      --x month --y revenue --title "Monthly revenue more than doubled after June" \
      --subtitle "Illustrative FY2026 data; not a real company" \
      --xlabel Month --ylabel Revenue --unit "USD thousands" \
      --highlight Jun --note "June launch" --out out/line.png
"""

from __future__ import annotations

import argparse
import json
import os
import sys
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

from theme import (
    AXIS, BACKGROUND, BLUE, DPI, GOLD, GREEN, GRID, HEIGHT, MUTED, PANEL, RED, SERIES,
    TEXT, WIDTH, YELLOW, apply_theme, as_float, fmt_number, read_table,
)


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--spec", help="JSON file with any of these options (CLI overrides it)")
    ap.add_argument("--kind", choices=["line", "bar", "scatter", "histogram", "annotated"])
    ap.add_argument("--data", help="CSV file")
    ap.add_argument("--out", default="chart.png")
    ap.add_argument("--title")
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--x", help="x / category column")
    ap.add_argument("--y", help="y / value column")
    ap.add_argument("--xlabel")
    ap.add_argument("--ylabel")
    ap.add_argument("--unit", default="", help="unit shown in the y-axis label, e.g. 'USD thousands'")
    ap.add_argument("--highlight", default="", help="comma-separated x values to emphasise")
    ap.add_argument("--note", default="", help="short annotation attached to the first highlighted point")
    ap.add_argument("--source", default="", help="source note printed at the bottom; defaults to the data filename")
    ap.add_argument("--bins", type=int, default=12, help="histogram bins")
    ap.add_argument("--sort", choices=["none", "asc", "desc"], default="none", help="sort bar categories by value")
    ap.add_argument("--width", type=int, default=WIDTH)
    ap.add_argument("--height", type=int, default=HEIGHT)
    ap.add_argument("--json-out", help="write a small summary of the plotted data here")
    raw = ap.parse_args()
    if raw.spec:
        spec = json.loads(Path(raw.spec).expanduser().read_text())
        for key, value in spec.items():
            if key in vars(raw) and getattr(raw, key) in (None, "", "chart.png", "none", 12, WIDTH, HEIGHT) and key != "spec":
                setattr(raw, key, value)
        # --out default may have been changed by spec; command line wins when explicitly different.
        if raw.out == "chart.png" and spec.get("out"):
            raw.out = spec["out"]
    return raw


def clean_label(label: str, unit: str) -> str:
    if unit and unit.lower() not in label.lower():
        return f"{label} ({unit})"
    return label


def main() -> int:
    args = parse_args()
    if not args.kind:
        print("error: --kind is required", file=sys.stderr)
        return 2
    if not args.data:
        print("error: --data is required", file=sys.stderr)
        return 2
    if not args.title:
        print("error: --title is required: a chart needs a sentence that says what it shows", file=sys.stderr)
        return 2
    apply_theme()
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    import numpy as np

    fields, rows = read_table(args.data)
    if len(fields) < 1:
        print("error: CSV needs at least one column", file=sys.stderr)
        return 2
    if args.kind == "histogram":
        xcol = args.x or fields[0]
        if xcol not in fields:
            print(f"error: column {xcol!r} not in {fields}", file=sys.stderr)
            return 2
        values = [as_float(r[xcol], xcol, i + 2) for i, r in enumerate(rows)]
        labels = values
        xlabel = args.xlabel or xcol
        ylabel = args.ylabel or "Count"
    else:
        if len(fields) < 2:
            print("error: this chart needs two columns (x and y)", file=sys.stderr)
            return 2
        xcol = args.x or fields[0]
        ycol = args.y or fields[1]
        for c in (xcol, ycol):
            if c not in fields:
                print(f"error: column {c!r} not in {fields}", file=sys.stderr)
                return 2
        labels = [str(r[xcol]).strip() for r in rows]
        ys = [as_float(r[ycol], ycol, i + 2) for i, r in enumerate(rows)]
        if any(not np.isfinite(v) for v in ys):
            print("error: non-finite value in data", file=sys.stderr)
            return 2
        xlabel = args.xlabel or xcol
        ylabel = args.ylabel or ycol
        if args.kind == "bar" and args.sort != "none":
            order = sorted(range(len(rows)), key=lambda i: ys[i], reverse=args.sort == "desc")
            labels = [labels[i] for i in order]
            ys = [ys[i] for i in order]

    ylabel = clean_label(ylabel, args.unit)
    source = args.source or f"Source: {Path(args.data).name}"
    highlights = [h.strip() for h in args.highlight.split(",") if h.strip()]

    fig = plt.figure(figsize=(args.width / DPI, args.height / DPI), dpi=DPI, facecolor=BACKGROUND)
    title_lines = textwrap.wrap(args.title, width=66) or [args.title]
    title_text = "\n".join(title_lines)
    fig.text(0.072, 0.94, title_text, fontsize=26, fontweight="bold", color=TEXT, ha="left", va="top", linespacing=1.18)
    subtitle_y = 0.94 - 0.068 * len(title_lines) - (0.035 if args.subtitle else 0.0)
    if args.subtitle:
        fig.text(0.072, subtitle_y, args.subtitle, fontsize=14.5, color=MUTED, ha="left", va="top")
    axes_top = 0.80 - 0.085 * (len(title_lines) - 1) - (0.035 if args.subtitle else 0.0)
    ax = fig.add_axes([0.078, 0.135, 0.888, axes_top - 0.135])
    ax.set_facecolor(BACKGROUND)
    ax.grid(axis="y", color=GRID, linewidth=1.0)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(axis="both", colors=MUTED, labelsize=13)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _pos: fmt_number(v)))

    plotted: dict = {"kind": args.kind, "title": args.title, "data": Path(args.data).name, "points": []}
    note_xy = None
    note_text = args.note

    if args.kind == "histogram":
        ax.grid(axis="x", visible=False)
        counts, edges, patches = ax.hist(values, bins=args.bins, color=BLUE, edgecolor=BACKGROUND, linewidth=1.4, alpha=0.92)
        for patch in patches:
            patch.set_zorder(3)
        ax.set_xlabel(xlabel, labelpad=12, color=TEXT)
        ax.set_ylabel(ylabel, labelpad=12, color=TEXT)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _pos: fmt_number(v, 0)))
        plotted["bins"] = len(counts)
        plotted["n"] = len(values)
    elif args.kind in ("line", "annotated"):
        numeric = True
        xs: list[float] = []
        try:
            xs = [float(l) for l in labels]
        except ValueError:
            numeric = False
            xs = list(range(len(labels)))
        # Keep input order for categorical/numeric x; numeric data should already be in x order.
        if any(xs[i] > xs[i + 1] for i in range(len(xs) - 1)) and numeric:
            order = sorted(range(len(xs)), key=lambda i: xs[i])
            xs = [xs[i] for i in order]
            ys = [ys[i] for i in order]
            labels = [labels[i] for i in order]
        ax.grid(axis="x", visible=False)
        ax.plot(xs, ys, color=BLUE, linewidth=3.2, solid_capstyle="round", zorder=3)
        # Soft underlay reads as a gentle glow without inventing data.
        ax.plot(xs, ys, color=BLUE, linewidth=8.5, alpha=0.10, solid_capstyle="round", zorder=2)
        if len(xs) <= 18:
            ax.scatter(xs, ys, s=46, color=BLUE, edgecolor=BACKGROUND, linewidth=1.6, zorder=4)
        ax.set_xticks(xs)
        ax.set_xticklabels(labels, rotation=0 if len(labels) <= 8 else 28, ha="center" if len(labels) <= 8 else "right")
        ax.set_xlabel(xlabel, labelpad=12, color=TEXT)
        ax.set_ylabel(ylabel, labelpad=12, color=TEXT)
        plotted["points"] = [{"x": labels[i], "y": ys[i]} for i in range(len(xs))]
        if highlights:
            for h in highlights:
                if h in labels:
                    i = labels.index(h)
                    ax.scatter([xs[i]], [ys[i]], s=150, color=YELLOW, edgecolor=BACKGROUND, linewidth=2.2, zorder=6)
                    ax.axvline(xs[i], color=YELLOW, linewidth=1.2, linestyle=(0, (4, 5)), alpha=0.65, zorder=1)
                    ax.annotate(fmt_number(ys[i]), (xs[i], ys[i]), xytext=(0, 15), textcoords="offset points", ha="center", color=YELLOW, fontweight="bold", fontsize=13.5, zorder=7)
                    if note_xy is None:
                        note_xy = (xs[i], ys[i])
        # A little headroom above the highest point.
        lo, hi = min(ys), max(ys)
        pad = max((hi - lo) * 0.16, abs(hi) * 0.08, 1e-9)
        ax.set_ylim(min(0, lo - pad * 0.2) if lo >= 0 else lo - pad, hi + pad)
    elif args.kind == "bar":
        ax.grid(axis="x", visible=False)
        xs = np.arange(len(labels))
        colors = [YELLOW if l in highlights else BLUE for l in labels]
        bars = ax.bar(xs, ys, width=min(0.68, 8.0 / max(len(labels), 1)), color=colors, zorder=3, edgecolor=BACKGROUND, linewidth=1.2)
        ax.set_xticks(xs)
        ax.set_xticklabels(labels, rotation=0 if len(labels) <= 8 else 28, ha="center" if len(labels) <= 8 else "right")
        ax.set_xlabel(xlabel, labelpad=12, color=TEXT)
        ax.set_ylabel(ylabel, labelpad=12, color=TEXT)
        ax.set_ylim(0, max(ys) * 1.16 if max(ys) > 0 else 1)
        formatter = FuncFormatter(lambda v, _pos: fmt_number(v))
        ax.yaxis.set_major_formatter(formatter)
        if len(labels) <= 14:
            for b, y, l in zip(bars, ys, labels):
                ax.annotate(fmt_number(y), (b.get_x() + b.get_width() / 2, y), xytext=(0, 7), textcoords="offset points", ha="center", va="bottom", color=YELLOW if l in highlights else TEXT, fontsize=12.5, fontweight="bold", zorder=5)
        plotted["points"] = [{"x": labels[i], "y": ys[i]} for i in range(len(labels))]
    elif args.kind == "scatter":
        ax.grid(axis="x", visible=True, color=GRID, linewidth=0.8)
        xs = [as_float(r[xcol], xcol, i + 2) for i, r in enumerate(rows)]
        ax.scatter(xs, ys, s=82, color=BLUE, alpha=0.88, edgecolor=BACKGROUND, linewidth=1.2, zorder=3)
        ax.set_xlabel(xlabel, labelpad=12, color=TEXT)
        ax.set_ylabel(ylabel, labelpad=12, color=TEXT)
        for h in highlights:
            for i, l in enumerate(labels):
                if l == h:
                    ax.scatter([xs[i]], [ys[i]], s=170, color=YELLOW, edgecolor=BACKGROUND, linewidth=2.2, zorder=5)
                    if note_xy is None:
                        note_xy = (xs[i], ys[i])
        plotted["points"] = [{"x": xs[i], "y": ys[i], "label": labels[i]} for i in range(len(labels))]

    if args.kind in ("annotated", "scatter") and note_text and note_xy is not None:
        x0, y0 = note_xy
        xlim = ax.get_xlim()
        ylim = ax.get_ylim()
        x_frac = (x0 - xlim[0]) / (xlim[1] - xlim[0]) if xlim[1] != xlim[0] else 0.5
        y_frac = (y0 - ylim[0]) / (ylim[1] - ylim[0]) if ylim[1] != ylim[0] else 0.5
        # Keep the callout inside the axes: flip it left near the right edge and
        # push it below the point when the point sits close to the top.
        on_right = x_frac > 0.66
        on_top = y_frac > 0.72
        dx = -28 if on_right else 28
        dy = -44 if on_top else 44
        ax.annotate(
            note_text,
            xy=(x0, y0),
            xytext=(dx, dy),
            textcoords="offset points",
            ha="right" if on_right else "left",
            va="top" if on_top else "bottom",
            color=TEXT,
            fontsize=14,
            fontweight="medium",
            bbox=dict(boxstyle="round,pad=0.55", facecolor=PANEL, edgecolor=GRID, linewidth=1.2),
            arrowprops=dict(arrowstyle="-|>", color=YELLOW, linewidth=1.8, shrinkA=4, shrinkB=6, connectionstyle=("arc3,rad=-0.12" if not on_top else "arc3,rad=0.12")),
            zorder=9,
        )
    elif args.kind == "annotated" and note_text and note_xy is None:
        print("warning: --note was ignored because no --highlight matched a point", file=sys.stderr)

    fig.text(0.072, 0.045, source, fontsize=10.5, color=MUTED, ha="left", va="center")
    if args.kind == "annotated":
        fig.text(0.955, 0.045, "solid line = data; yellow = annotated point", fontsize=10.5, color=MUTED, ha="right", va="center")

    out = Path(args.out).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() == ".svg":
        fig.savefig(out, format="svg", facecolor=BACKGROUND)
    else:
        fig.savefig(out, dpi=DPI, facecolor=BACKGROUND, edgecolor=BACKGROUND)
    plt.close(fig)
    if args.json_out:
        Path(args.json_out).expanduser().resolve().write_text(json.dumps(plotted, indent=2) + "\n")
    print(f"[done] {out} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

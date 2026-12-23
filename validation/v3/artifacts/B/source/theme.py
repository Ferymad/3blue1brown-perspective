"""Dark-background chart theme shared by the static and animated charts."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

TOOLKIT_DIR = Path(__file__).resolve().parent.parent
if str(TOOLKIT_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLKIT_DIR))

from lib.palette import (  # noqa: E402
    AXIS,
    BACKGROUND,
    BLUE,
    GOLD,
    GREEN,
    GRID,
    MUTED,
    PANEL,
    PURPLE,
    RED,
    SERIES,
    TEXT,
    YELLOW,
)

HEIGHT = 1080
WIDTH = 1920
DPI = 150


def apply_theme() -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update(
        {
            "figure.facecolor": BACKGROUND,
            "axes.facecolor": BACKGROUND,
            "savefig.facecolor": BACKGROUND,
            "savefig.edgecolor": BACKGROUND,
            "font.family": "DejaVu Sans",
            "font.size": 14,
            "text.color": TEXT,
            "axes.edgecolor": AXIS,
            "axes.labelcolor": TEXT,
            "axes.titlecolor": TEXT,
            "axes.labelsize": 15,
            "axes.titlesize": 20,
            "axes.linewidth": 1.0,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "xtick.labelsize": 13,
            "ytick.labelsize": 13,
            "xtick.major.size": 5,
            "ytick.major.size": 0,
            "xtick.major.width": 1.0,
            "grid.color": GRID,
            "grid.linewidth": 1.0,
            "grid.alpha": 0.75,
            "legend.frameon": False,
            "legend.fontsize": 13,
            "legend.labelcolor": TEXT,
            "mathtext.fontset": "cm",
        }
    )


def fmt_number(value: float, decimals: int | None = None) -> str:
    if decimals is None:
        if abs(value - round(value)) < 1e-9:
            decimals = 0
        elif abs(value) < 10:
            decimals = 2
        else:
            decimals = 1
    text = f"{value:,.{decimals}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def read_table(path: str | Path) -> tuple[list[str], list[dict[str, str]]]:
    p = Path(path).expanduser().resolve()
    if not p.is_file():
        raise FileNotFoundError(f"data file not found: {p}")
    with p.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise ValueError(f"{p.name} has no header row")
        rows = [dict(r) for r in reader]
    if not rows:
        raise ValueError(f"{p.name} has no data rows")
    return list(reader.fieldnames), rows


def as_float(raw: str, column: str, row_number: int) -> float:
    try:
        return float(str(raw).replace(",", "").strip())
    except (TypeError, ValueError):
        raise ValueError(f"row {row_number}: column {column!r} is not numeric ({raw!r})") from None


__all__ = [
    "AXIS", "BACKGROUND", "BLUE", "DPI", "GOLD", "GREEN", "GRID", "HEIGHT", "MUTED",
    "PANEL", "PURPLE", "RED", "SERIES", "TEXT", "WIDTH", "YELLOW", "apply_theme",
    "as_float", "fmt_number", "read_table",
]

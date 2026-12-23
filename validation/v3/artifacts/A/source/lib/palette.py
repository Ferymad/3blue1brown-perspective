"""One colour system for Manim scenes and Matplotlib charts.

The accent colours are the classic Manim constants (also used by ManimGL):
BLUE_C #58C4DD, TEAL_C #5CD0B3, GREEN_C #83C167, RED_C #FC6255,
PURPLE_B #B189C6 and YELLOW_D #F4D345.  The background is a near-black
chosen for our house style; Grant's published Manim config uses pure black.

Contrast ratios below are against the background and are approximate
WCAG 2.x values, included so authors can check legibility before relying
on a colour to carry meaning.
"""

from __future__ import annotations

BACKGROUND = "#0B0E13"
PANEL = "#131A23"
GRID = "#26313E"
AXIS = "#66758A"
TEXT = "#F3F1EA"
MUTED = "#9AA7B8"
BLUE = "#58C4DD"
TEAL = "#5CD0B3"
GREEN = "#83C167"
YELLOW = "#F4D345"
GOLD = "#F0AC5F"
RED = "#FC6255"
PURPLE = "#B189C6"

# Ordered semantic roles.  Blue/yellow is the primary contrast pair: it is
# distinguishable for the common forms of red-green colour blindness.
PRIMARY = BLUE
SECONDARY = YELLOW
ACCENT = GOLD
POSITIVE = GREEN
NEGATIVE = RED
NEUTRAL = MUTED

SERIES = [BLUE, YELLOW, GREEN, PURPLE, GOLD, TEAL, RED, "#8FB8FF"]

_HEX = {
    "background": BACKGROUND,
    "panel": PANEL,
    "grid": GRID,
    "axis": AXIS,
    "text": TEXT,
    "muted": MUTED,
    "blue": BLUE,
    "teal": TEAL,
    "green": GREEN,
    "yellow": YELLOW,
    "gold": GOLD,
    "red": RED,
    "purple": PURPLE,
}


def _channel(c: int) -> float:
    s = c / 255.0
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def _luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def contrast(foreground: str, background: str = BACKGROUND) -> float:
    """WCAG contrast ratio for two #RRGGBB colours."""
    a, b = _luminance(foreground), _luminance(background)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


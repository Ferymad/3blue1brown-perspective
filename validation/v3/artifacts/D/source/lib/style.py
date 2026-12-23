"""Small, boring helpers that keep Manim scenes visually consistent."""

from __future__ import annotations

import os

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    VGroup,
    FadeIn,
    Text,
    config,
)

from .palette import (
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
    TEAL,
    TEXT,
    YELLOW,
)

# Pango resolves a missing family through its fallback chain.  Hosts can set
# a different family without editing a scene.
FONT = os.environ.get("THREEB1B_FONT", "Avenir Next")
DISPLAY_FONT = os.environ.get("THREEB1B_DISPLAY_FONT", FONT)

FRAME_WIDTH = config.frame_width
FRAME_HEIGHT = config.frame_height


def set_scene_defaults(scene) -> None:
    """Call at the start of every construct(): background + camera."""
    scene.camera.background_color = BACKGROUND
    # Leave the default frame; keeping the camera still is deliberate.
    return None


def title(text: str, size: float = 42, color: str = TEXT):
    return Text(
        text,
        font=DISPLAY_FONT,
        font_size=size,
        color=color,
        weight="MEDIUM",
        line_spacing=0.95,
    )


def body(text: str, size: float = 28, color: str = MUTED, **kwargs):
    return Text(
        text,
        font=FONT,
        font_size=size,
        color=color,
        line_spacing=0.95,
        **kwargs,
    )


def caption(text: str, size: float = 26, color: str = MUTED):
    return body(text, size=size, color=color)


def kicker(text: str, color: str = YELLOW, size: float = 22):
    """A short uppercase label used sparingly, never as a default header."""
    return Text(
        text.upper(),
        font=FONT,
        font_size=size,
        color=color,
        weight="BOLD",
        letter_spacing=1.5,
    )


def title_block(kicker_text: str | None, heading: str, size: float = 42):
    """Top-left title stack with a quiet kicker, used on charts and scenes."""
    parts = []
    if kicker_text:
        parts.append(kicker(kicker_text))
    parts.append(title(heading, size=size))
    group = VGroup(*parts).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    group.to_corner(UP + LEFT, buff=0.42)
    return group


def fitted_text(text: str, max_width: float, start_size: float = 34, color: str = TEXT):
    """Text that steps down in size until it fits a column."""
    size = start_size
    obj = body(text, size=size, color=color)
    while obj.width > max_width and size > 16:
        size -= 2
        obj = body(text, size=size, color=color)
    return obj


def fade_in(*mobjects, run_time: float = 1.0, lag_ratio: float = 0.12):
    """A consistent entrance: lagged FadeIn with a small upward drift."""
    anims = [FadeIn(m, shift=0.18 * UP) for m in mobjects]
    return anims, run_time, lag_ratio


__all__ = [
    "AXIS",
    "BACKGROUND",
    "BLUE",
    "DISPLAY_FONT",
    "FONT",
    "FRAME_HEIGHT",
    "FRAME_WIDTH",
    "GOLD",
    "GREEN",
    "GRID",
    "MUTED",
    "PANEL",
    "PURPLE",
    "RED",
    "TEAL",
    "TEXT",
    "YELLOW",
    "body",
    "caption",
    "fade_in",
    "fitted_text",
    "kicker",
    "set_scene_defaults",
    "title",
    "title_block",
]

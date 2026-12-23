"""Bubble sort, shown as comparisons and swaps on a bar chart.

Environment:
    THREEB1B_SORT_DATA="5,2,9,1,7,3,8,4"   comma-separated non-negative numbers
"""

from __future__ import annotations

import math
import os

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    FadeIn,
    Line,
    RoundedRectangle,
    Scene,
    ValueTracker,
    VGroup,
    always_redraw,
)

from lib.palette import AXIS, BLUE, GREEN, GRID, MUTED, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title


def parse_data(raw: str | None) -> list[float]:
    text = raw or "5,2,9,1,7,3,8,4"
    parts = [p.strip() for p in text.split(",") if p.strip()]
    if not 3 <= len(parts) <= 12:
        raise ValueError("THREEB1B_SORT_DATA needs 3 to 12 comma-separated numbers")
    try:
        vals = [float(p) for p in parts]
    except ValueError:
        raise ValueError(f"THREEB1B_SORT_DATA contains a non-number: {raw!r}") from None
    if not all(math.isfinite(v) and v >= 0 for v in vals):
        raise ValueError("THREEB1B_SORT_DATA values must be finite and non-negative")
    if max(vals) == 0:
        raise ValueError("THREEB1B_SORT_DATA needs at least one positive value")
    return vals


def fmt(v: float) -> str:
    return f"{v:g}"


class BubbleSort(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        data = parse_data(os.environ.get("THREEB1B_SORT_DATA"))
        n = len(data)
        max_val = max(data)
        spacing = min(0.78, 6.9 / max(n - 1, 1))
        slot = lambda i: (i - (n - 1) / 2) * spacing  # noqa: E731
        base_y = -2.72
        max_h = 3.8
        width = min(0.58, spacing * 0.74)
        comp_tracker = ValueTracker(0)
        swap_tracker = ValueTracker(0)

        heading = title("Sorting, one comparison at a time", size=42)
        heading.to_edge(UP, buff=0.38)
        comp_label = body("comparisons", size=23, color=MUTED).move_to(2.55 * RIGHT + 2.55 * UP)
        comp_value = always_redraw(
            lambda: body(str(int(round(comp_tracker.get_value()))), size=36, color=YELLOW).move_to(4.25 * RIGHT + 2.55 * UP)
        )
        swap_label = body("swaps", size=23, color=MUTED).move_to(5.35 * RIGHT + 2.55 * UP)
        swap_value = always_redraw(
            lambda: body(str(int(round(swap_tracker.get_value()))), size=36, color=GREEN).move_to(6.35 * RIGHT + 2.55 * UP)
        )

        def make_bar(value: float, index: int):
            h = max(0.12, value / max_val * max_h)
            rect = RoundedRectangle(
                width=width, height=h, corner_radius=0.07,
                fill_color=BLUE, fill_opacity=0.92, stroke_width=0,
            )
            rect.move_to(slot(index) * RIGHT + (base_y + h / 2) * UP)
            label = body(fmt(value), size=25, color=TEXT)
            label.move_to(slot(index) * RIGHT + (base_y + h + 0.24) * UP)
            return VGroup(rect, label)

        bars = [make_bar(v, i) for i, v in enumerate(data)]
        baseline = Line(
            (slot(0) - spacing * 0.62) * RIGHT + base_y * UP - 0.0 * DOWN,
            (slot(n - 1) + spacing * 0.62) * RIGHT + base_y * UP,
            color=AXIS, stroke_width=1.6,
        ).set_z_index(-1)
        footer = body("Compare neighbours, swap if they are out of order, repeat.", size=24, color=MUTED)
        footer.to_edge(DOWN, buff=0.27)

        self.play(
            FadeIn(heading, shift=0.1 * UP), FadeIn(comp_label), FadeIn(comp_value),
            FadeIn(swap_label), FadeIn(swap_value), FadeIn(baseline), run_time=1.0,
        )
        self.play(FadeIn(VGroup(*bars), lag_ratio=0.08), run_time=1.1)
        self.wait(0.7)

        arr = list(data)
        sorted_from = n  # nothing settled yet

        for end in range(n - 1, 0, -1):
            for j in range(end):
                comp_tracker.set_value(comp_tracker.get_value() + 1)
                self.play(
                    bars[j][0].animate.set_fill(YELLOW, opacity=1.0),
                    bars[j + 1][0].animate.set_fill(YELLOW, opacity=1.0),
                    run_time=0.26,
                )
                if arr[j] > arr[j + 1]:
                    swap_tracker.set_value(swap_tracker.get_value() + 1)
                    delta = (slot(j + 1) - slot(j)) * RIGHT
                    self.play(
                        bars[j].animate.shift(delta),
                        bars[j + 1].animate.shift(-delta),
                        run_time=0.29,
                    )
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    bars[j], bars[j + 1] = bars[j + 1], bars[j]
                    self.play(
                        bars[j + 1][0].animate.set_fill(BLUE, opacity=0.92),
                        bars[j][0].animate.set_fill(BLUE, opacity=0.92),
                        run_time=0.10,
                    )
                else:
                    self.play(
                        bars[j][0].animate.set_fill(BLUE, opacity=0.92),
                        bars[j + 1][0].animate.set_fill(BLUE, opacity=0.92),
                        run_time=0.12,
                    )
            # The bar that reached the end of the unsorted prefix is settled.
            self.play(bars[end][0].animate.set_fill(GREEN, opacity=1.0), run_time=0.20)
            sorted_from = end
            self.wait(0.10)
        self.play(bars[0][0].animate.set_fill(GREEN, opacity=1.0), run_time=0.20)
        self.play(FadeIn(footer, shift=0.08 * UP), run_time=0.8)
        self.wait(2.0)

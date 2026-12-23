"""Secant slopes close in on the tangent slope of y = x^2 at x = a.

Rendered for the channel's silent "watch the gap close" beat.  The number
beside the slope is computed from the same h that places the moving point,
so the picture and the arithmetic cannot drift apart.

Environment:
    THREEB1B_DERIV_A="1"   point a on y = x^2 (default 1; 2 gives slope 4+h)
"""

from __future__ import annotations

import os

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Axes,
    DecimalNumber,
    Dot,
    FadeIn,
    FadeOut,
    GrowFromCenter,
    Line,
    MathTex,
    Scene,
    ValueTracker,
    VGroup,
    always_redraw,
    smooth,
)

from lib.palette import AXIS, BLUE, GREEN, GRID, MUTED, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title

F = lambda x: x * x  # noqa: E731 - readable in a scene


def fmt(v: float) -> str:
    return f"{v:g}"


class SecantToTangent(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        A = float(os.environ.get("THREEB1B_DERIV_A", "1"))
        if not (0.4 <= A <= 2.2) or not np.isfinite(A):
            raise ValueError("THREEB1B_DERIV_A must be between 0.4 and 2.2")
        H0 = 1.0
        TWO_A = 2.0 * A
        a_str, two_a_str = fmt(A), fmt(TWO_A)

        heading = title("Why the derivative of x² is 2x", size=42)
        heading.to_edge(UP, buff=0.38)
        self.play(FadeIn(heading, shift=0.15 * UP), run_time=1.0)

        ax = Axes(
            x_range=[0, 3.2, 1],
            y_range=[0, 9.6, 2],
            x_length=7.05,
            y_length=5.15,
            axis_config={
                "color": AXIS,
                "stroke_width": 2,
                "include_tip": False,
                "include_ticks": True,
                "tick_size": 0.045,
                "font_size": 22,
            },
            x_axis_config={"numbers_to_include": [1, 2, 3]},
            y_axis_config={"numbers_to_include": [2, 4, 6, 8]},
        ).move_to(LEFT * 2.35 + DOWN * 0.42)
        ax.x_axis.numbers.set_color(MUTED)
        ax.y_axis.numbers.set_color(MUTED)

        curve = ax.plot(F, x_range=[0, 3.08], color=BLUE, stroke_width=5)
        curve_label = MathTex(r"y=x^2", font_size=38, color=BLUE)
        curve_label.move_to(ax.c2p(0.62, 2.15))

        self.play(FadeIn(ax, shift=0.1 * UP), run_time=0.9)
        self.play(FadeIn(curve), FadeIn(curve_label), run_time=1.1)

        h = ValueTracker(H0)

        def point_b_pos():
            xb = A + h.get_value()
            return ax.c2p(xb, F(xb))

        def slope_value():
            return (F(A + h.get_value()) - F(A)) / h.get_value()

        def secant_line():
            m = slope_value()
            # Clip to the visible axes box; a steep secant at a = 2 would
            # otherwise run off the bottom of the frame.
            xl = max(0.12, A - F(A) / m + 0.0 / m)
            xr = min(3.08, A + (9.35 - F(A)) / m)
            return Line(
                ax.c2p(xl, F(A) + m * (xl - A)),
                ax.c2p(xr, F(A) + m * (xr - A)),
                color=YELLOW,
                stroke_width=4,
            )

        secant = always_redraw(secant_line)
        dot_a = Dot(ax.c2p(A, F(A)), color=TEXT, radius=0.075)
        dot_b = always_redraw(lambda: Dot(point_b_pos(), color=YELLOW, radius=0.075))
        tag_a = MathTex(a_str, font_size=30, color=TEXT).next_to(
            ax.c2p(A, F(A)), DOWN + LEFT, buff=0.12
        )
        tag_b = always_redraw(
            lambda: MathTex(a_str + "+h", font_size=30, color=YELLOW).next_to(
                point_b_pos(), DOWN + RIGHT, buff=0.12
            )
        )

        # Right-hand algebra column.  Everything is static except the live
        # numbers, which are fed by the same h tracker as the picture.
        panel_x = 4.0
        line_1 = MathTex(
            r"m_{\mathrm{secant}}",
            r"=",
            r"\frac{(" + a_str + r"+h)^2-" + a_str + r"^2}{h}",
            r"=",
            two_a_str + r"+h",
            font_size=34,
            color=TEXT,
        )
        line_1.move_to(panel_x * RIGHT + 1.45 * UP)
        line_1.set_color_by_tex(two_a_str + "+h", YELLOW)

        h_row = VGroup(
            body("gap", size=26, color=MUTED),
            DecimalNumber(
                H0,
                num_decimal_places=2,
                include_sign=False,
                color=TEXT,
                font_size=38,
            ),
        ).arrange(RIGHT, buff=0.22)
        h_row.move_to(panel_x * RIGHT + DOWN * 0.12)
        h_row[1].add_updater(lambda m: m.set_value(h.get_value()))

        m_row = VGroup(
            body("slope", size=26, color=MUTED),
            DecimalNumber(
                TWO_A + H0,
                num_decimal_places=2,
                include_sign=False,
                color=YELLOW,
                font_size=46,
            ),
        ).arrange(RIGHT, buff=0.22)
        m_row.move_to(panel_x * RIGHT + DOWN * 0.95)
        m_row[1].add_updater(lambda m: m.set_value(slope_value()))

        tangent_formula = MathTex(
            r"f'(" + a_str + r")",
            r"=",
            r"\lim_{h\to 0}\frac{f(" + a_str + r"+h)-f(" + a_str + r")}{h}",
            r"=",
            two_a_str,
            font_size=29,
            color=TEXT,
        )
        tangent_formula.move_to(panel_x * RIGHT + DOWN * 2.02)
        tangent_formula.set_color_by_tex(two_a_str, GREEN)
        general_rule = MathTex(r"\frac{d}{dx}x^2=2x", font_size=40, color=GREEN)
        general_rule.move_to(panel_x * RIGHT + DOWN * 2.82)

        footer = body(f"As the gap closes, the secant slope tends to {two_a_str}.", size=25, color=MUTED)
        footer.to_edge(DOWN, buff=0.28)

        self.play(
            FadeIn(line_1, shift=0.1 * UP),
            run_time=1.0,
        )
        self.play(
            FadeIn(dot_a),
            FadeIn(tag_a),
            GrowFromCenter(dot_a),
            FadeIn(dot_b),
            FadeIn(tag_b),
            run_time=0.7,
        )
        self.play(FadeIn(secant), FadeIn(h_row), FadeIn(m_row), run_time=0.9)
        self.wait(0.8)

        # The gap closes.  ValueTracker drives the geometry and the readouts.
        self.play(h.animate.set_value(0.08), run_time=6.2, rate_func=smooth)

        # The tangent is the line the eye has already found.
        tangent = Line(
            ax.c2p(max(0.12, A - F(A) / TWO_A), F(A) + TWO_A * (max(0.12, A - F(A) / TWO_A) - A)),
            ax.c2p(3.08, F(A) + TWO_A * (3.08 - A)),
            color=GREEN,
            stroke_width=4,
        )
        tangent_label = MathTex(r"\mathrm{tangent}:\,y=" + two_a_str + "x-" + fmt(A * A), font_size=32, color=GREEN)
        tangent_label.move_to(ax.c2p(2.28, 1.75))
        self.play(
            FadeOut(secant),
            FadeIn(tangent),
            FadeIn(tangent_label),
            FadeIn(tangent_formula, shift=0.1 * UP),
            FadeIn(general_rule, shift=0.1 * UP),
            FadeIn(footer),
            run_time=1.4,
        )
        self.wait(2.2)

"""Right Riemann sums for x^2 on [0, 2] approach the area 8/3."""

from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Axes,
    DecimalNumber,
    FadeIn,
    MathTex,
    Rectangle,
    Scene,
    ValueTracker,
    VGroup,
    always_redraw,
    smooth,
)

from lib.palette import AXIS, BLUE, GREEN, MUTED, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title

F = lambda x: x * x  # noqa: E731


def right_sum(n: int) -> float:
    dx = 2.0 / n
    return sum(F((i + 1) * dx) * dx for i in range(n))


class RiemannSum(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        heading = title("Area under x², one rectangle at a time", size=42)
        heading.to_edge(UP, buff=0.38)
        self.play(FadeIn(heading, shift=0.15 * UP), run_time=1.0)

        ax = Axes(
            x_range=[0, 2.2, 0.5],
            y_range=[0, 4.8, 1],
            x_length=7.0,
            y_length=5.1,
            axis_config={
                "color": AXIS, "stroke_width": 2, "include_tip": False,
                "include_ticks": True, "tick_size": 0.045, "font_size": 22,
            },
            x_axis_config={"numbers_to_include": [0.5, 1, 1.5, 2]},
            y_axis_config={"numbers_to_include": [1, 2, 3, 4]},
        ).move_to(LEFT * 2.35 + DOWN * 0.42)
        ax.x_axis.numbers.set_color(MUTED)
        ax.y_axis.numbers.set_color(MUTED)

        curve = ax.plot(F, x_range=[0, 2.02], color=BLUE, stroke_width=5).set_z_index(4)
        area = ax.get_area(curve, x_range=(0, 2.0), color=BLUE, opacity=0.10).set_z_index(1)
        curve_label = MathTex(r"y=x^2", font_size=38, color=BLUE).move_to(ax.c2p(0.62, 3.55))

        n = ValueTracker(4.0)

        def make_rects(count: int):
            count = max(1, count)
            dx = 2.0 / count
            unit_w = ax.c2p(dx, 0)[0] - ax.c2p(0, 0)[0]
            unit_h = ax.c2p(0, 1)[1] - ax.c2p(0, 0)[1]
            group = VGroup()
            for i in range(count):
                x0 = i * dx
                x1 = (i + 1) * dx
                height = F(x1)
                rect = Rectangle(
                    width=unit_w,
                    height=height * unit_h,
                    stroke_color=BLUE,
                    stroke_width=1.2,
                    fill_color=BLUE,
                    fill_opacity=0.25,
                )
                rect.move_to(ax.c2p((x0 + x1) / 2, height / 2))
                rect.set_z_index(2)
                group.add(rect)
            return group

        def current_n() -> int:
            return max(1, int(round(n.get_value())))

        rects = always_redraw(lambda: make_rects(current_n()))

        self.play(FadeIn(ax, shift=0.1 * UP), run_time=0.9)
        self.play(FadeIn(curve), FadeIn(curve_label), FadeIn(area), run_time=1.1)

        panel_x = 4.12
        formula = MathTex(
            r"R_n", r"=", r"\sum_{i=1}^{n} x_i^2\,\Delta x",
            font_size=40, color=TEXT,
        ).move_to(panel_x * RIGHT + 1.6 * UP)
        formula.set_color_by_tex("R_n", YELLOW)
        defs = MathTex(r"\Delta x=\frac{2}{n},\qquad x_i=i\,\Delta x", font_size=30, color=MUTED)
        defs.move_to(panel_x * RIGHT + 0.88 * UP)

        n_label = body("rectangles", size=26, color=MUTED).move_to(3.02 * RIGHT + DOWN * 0.02)
        n_num = always_redraw(
            lambda: body(str(current_n()), size=42, color=TEXT).move_to(5.38 * RIGHT + DOWN * 0.02)
        )
        r_label = body("right sum", size=26, color=MUTED).move_to(3.02 * RIGHT + DOWN * 0.9)
        r_num = always_redraw(
            lambda: DecimalNumber(
                right_sum(current_n()), num_decimal_places=3,
                include_sign=False, color=YELLOW, font_size=48,
            ).move_to(5.38 * RIGHT + DOWN * 0.9)
        )

        limit_1 = MathTex(r"\lim_{n\to\infty} R_n=\int_0^2 x^2\,dx", font_size=37, color=TEXT)
        limit_1.move_to(panel_x * RIGHT + DOWN * 1.8)
        limit_2 = MathTex(r"=\frac{8}{3}\approx 2.667", font_size=38, color=GREEN)
        limit_2.move_to(panel_x * RIGHT + DOWN * 2.45)

        footer = body("More, thinner rectangles: the overshoot shrinks toward the area.", size=24, color=MUTED)
        footer.to_edge(DOWN, buff=0.28)

        self.play(
            FadeIn(formula, shift=0.1 * UP), FadeIn(defs, shift=0.1 * UP),
            FadeIn(n_label), FadeIn(n_num), FadeIn(r_label), FadeIn(r_num),
            run_time=1.0,
        )
        self.play(FadeIn(rects), run_time=1.0)
        self.wait(0.8)
        for target, rt, hold in [(8, 1.3, 0.45), (16, 1.3, 0.45), (32, 1.4, 0.5), (64, 1.4, 0.6)]:
            self.play(n.animate.set_value(float(target)), run_time=rt, rate_func=smooth)
            self.wait(hold)
        self.play(FadeIn(limit_1, shift=0.1 * UP), FadeIn(limit_2, shift=0.1 * UP), FadeIn(footer), run_time=1.2)
        self.wait(2.3)

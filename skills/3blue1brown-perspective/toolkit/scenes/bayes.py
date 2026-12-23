"""Bayes' rule as counting: among 108 positive tests, only 9 are truly sick."""

from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Dot,
    FadeIn,
    LaggedStart,
    MathTex,
    Scene,
    VGroup,
    smooth,
)

from lib.palette import BLUE, GRID, MUTED, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title

NEG_DIM = "#405062"
N = 1000
COLS, ROWS = 50, 20
N_SICK = 10
N_SICK_POS = 9
N_HEALTHY_POS = 99


class BayesCounting(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        heading = title("Bayes' rule is a counting problem", size=42)
        heading.to_edge(UP, buff=0.36)
        subtitle = body(
            "1,000 people. 1% have the condition. The test is 90% sensitive and 90% specific.",
            size=24, color=MUTED,
        ).move_to(UP * 2.72)
        self.play(FadeIn(heading, shift=0.15 * UP), FadeIn(subtitle, shift=0.1 * UP), run_time=1.1)

        # Dots are laid out row-major.  The first ten (top-left) are the sick
        # group; the next 99 are the healthy people who nevertheless test +.
        spacing = 0.145
        x_left = -6.20
        y_top = 1.36
        dots = []
        for i in range(N):
            col, row = i % COLS, i // COLS
            pos = (x_left + col * spacing) * RIGHT + (y_top - row * spacing) * UP
            dots.append(Dot(pos, radius=0.043, color=NEG_DIM))
        grid = VGroup(*dots)
        self.play(FadeIn(grid), run_time=1.1)
        self.wait(0.5)

        panel_x = 4.35

        def count_row(dot_color: str, text: str, y: float, text_color: str = TEXT, dot_opacity: float = 1.0):
            row = VGroup(
                Dot(radius=0.068, color=dot_color).set_opacity(dot_opacity),
                body(text, size=27, color=text_color),
            ).arrange(RIGHT, buff=0.17)
            row.move_to(panel_x * RIGHT + y * UP)
            return row

        row_sick = count_row(YELLOW, "10 sick  (1%)", 1.23)
        row_sick_pos = count_row(YELLOW, "9 sick, test positive", 0.56)
        row_false_pos = count_row(BLUE, "99 healthy, test positive", -0.11)
        row_neg = count_row("#6E7A8A", "891 healthy, test negative", -0.78, text_color=MUTED, dot_opacity=0.9)

        # Beat 1: name the ten sick people.
        sick_anims = [dots[i].animate.set_color(YELLOW) for i in range(N_SICK)]
        self.play(LaggedStart(*sick_anims, lag_ratio=0.08), FadeIn(row_sick, shift=0.08 * UP), run_time=1.4)
        self.wait(0.9)

        # Beat 2: 90% sensitivity -> nine of the ten test positive.
        self.play(
            dots[N_SICK - 1].animate.set_color(NEG_DIM),
            FadeIn(row_sick_pos, shift=0.08 * UP),
            run_time=0.9,
        )
        self.wait(0.5)

        # Beat 3: 10% of the 990 healthy people also test positive.
        false_pos_anims = [dots[i].animate.set_color(BLUE) for i in range(N_SICK, N_SICK + N_HEALTHY_POS)]
        self.play(
            LaggedStart(*false_pos_anims, lag_ratio=0.008),
            FadeIn(row_false_pos, shift=0.08 * UP),
            FadeIn(row_neg, shift=0.08 * UP),
            run_time=1.8,
        )
        self.wait(1.2)

        formula_1 = MathTex(r"P(\text{sick}\mid +)=\frac{9}{9+99}", font_size=38, color=TEXT)
        formula_1.move_to(panel_x * RIGHT + DOWN * 1.62)
        formula_2 = MathTex(r"=\frac{1}{12}\approx 8.3\%", font_size=40, color=YELLOW)
        formula_2.move_to(panel_x * RIGHT + DOWN * 2.30)
        self.play(FadeIn(formula_1, shift=0.1 * UP), FadeIn(formula_2, shift=0.1 * UP), run_time=1.2)

        takeaway = body("Most positive tests come from the large healthy group.", size=27, color=TEXT)
        takeaway.to_edge(DOWN, buff=0.32)
        self.play(FadeIn(takeaway, shift=0.1 * UP), run_time=1.1)
        self.wait(2.6)

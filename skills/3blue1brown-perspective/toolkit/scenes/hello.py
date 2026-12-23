"""A tiny no-LaTeX smoke test and title card.

Uses only Text and basic shapes, so it renders even when TeX is absent.
This is the scene CI renders to prove the wrapper and verifier work.
"""

from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    Create,
    Dot,
    FadeIn,
    GrowFromCenter,
    Line,
    Scene,
    VGroup,
    Write,
    smooth,
)

from lib.palette import BLUE, MUTED, TEAL, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title


class HelloVisual(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        heading = title("Make the picture carry the argument", size=48)
        sub = body("A toolkit for explanations you can see.", size=28, color=MUTED)
        VGroup(heading, sub).arrange(DOWN, buff=0.28).move_to(UP * 2.05)
        self.play(FadeIn(heading, shift=0.15 * UP), run_time=1.0)
        self.play(FadeIn(sub, shift=0.1 * UP), run_time=0.8)

        x_axis = Line(LEFT * 5.0 + DOWN * 0.9, RIGHT * 5.0 + DOWN * 0.9, color=MUTED, stroke_width=2)
        y_axis = Line(LEFT * 1.4 + DOWN * 2.2, LEFT * 1.4 + UP * 0.4, color=MUTED, stroke_width=2)
        self.play(Create(x_axis), Create(y_axis), run_time=1.0)

        dot = Dot(LEFT * 1.4 + DOWN * 0.9, color=YELLOW, radius=0.08)
        base = Circle(radius=1.05, color=BLUE, stroke_width=4).move_to(LEFT * 1.4 + DOWN * 0.9)
        pulse = Circle(radius=1.05, color=TEAL, stroke_width=2).move_to(LEFT * 1.4 + DOWN * 0.9)
        self.play(GrowFromCenter(base), FadeIn(dot), run_time=0.9)
        self.play(pulse.animate.scale(1.55).set_stroke(opacity=0), run_time=1.3, rate_func=smooth)
        self.play(FadeIn(dot), run_time=0.2)
        self.play(dot.animate.shift(RIGHT * 3.0 + UP * 1.2), run_time=1.6, rate_func=smooth)
        self.wait(0.7)


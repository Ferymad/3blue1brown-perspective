"""Five odd harmonics rotate as epicycles and trace Gibbs-ringing square wave."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    DashedLine,
    DashedVMobject,
    Dot,
    FadeIn,
    Line,
    MathTex,
    Scene,
    ValueTracker,
    VGroup,
    VMobject,
    always_redraw,
    linear,
)

from lib.palette import BLUE, GOLD, GREEN, GRID, MUTED, TEAL, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title

HARMONICS = [1, 3, 5, 7, 9]
RADII = [4.0 / (np.pi * n) for n in HARMONICS]
COLORS = [BLUE, TEAL, GREEN, GOLD, YELLOW]
BASE = np.array([-4.45, 0.0, 0.0])
X0, WAVE_W, Y_SCALE = -0.55, 6.15, 1.72


def chain(theta: float):
    center = BASE.copy()
    centers = [center.copy()]
    tips = []
    for n, radius in zip(HARMONICS, RADII):
        tip = center + np.array([radius * np.cos(n * theta), radius * np.sin(n * theta), 0.0])
        tips.append(tip)
        centers.append(tip)
        center = tip
    return centers, tips


def wave_value(theta: float) -> float:
    return float(sum(radius * np.sin(n * theta) for n, radius in zip(HARMONICS, RADII)))


def wave_point(theta: float):
    return np.array([X0 + WAVE_W * theta / (2 * np.pi), Y_SCALE * wave_value(theta), 0.0])


class SquareWaveEpicycles(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        heading = title("A square wave, built from odd harmonics", size=42)
        heading.to_edge(UP, buff=0.38)
        self.play(FadeIn(heading, shift=0.15 * UP), run_time=1.0)

        theta = ValueTracker(0.0)

        def epicycles():
            centers, tips = chain(theta.get_value())
            group = VGroup()
            for i, (n, radius) in enumerate(zip(HARMONICS, RADII)):
                c = centers[i]
                group.add(Circle(radius=radius, color=COLORS[i], stroke_width=1.8, stroke_opacity=0.55).move_to(c))
                group.add(Line(c, tips[i], color=COLORS[i], stroke_width=3.0))
                group.add(Dot(c, radius=0.05, color=COLORS[i]))
            group.add(Dot(tips[-1], radius=0.07, color=TEXT))
            return group.set_z_index(4)

        epi = always_redraw(epicycles)

        baseline = Line(
            np.array([X0 - 0.12, 0.0, 0.0]), np.array([X0 + WAVE_W + 0.12, 0.0, 0.0]),
            color=GRID, stroke_width=1.6,
        ).set_z_index(0)

        # Ideal square wave at the same time scale; dashed and quiet so the
        # finite partial sum in front can be compared with the target.
        ideal = VMobject().set_points_as_corners(
            [
                np.array([X0, Y_SCALE, 0.0]),
                np.array([X0 + WAVE_W / 2, Y_SCALE, 0.0]),
                np.array([X0 + WAVE_W / 2, -Y_SCALE, 0.0]),
                np.array([X0 + WAVE_W, -Y_SCALE, 0.0]),
            ]
        ).set_stroke(MUTED, width=2.2)
        target = DashedVMobject(ideal, num_dashes=26, dashed_ratio=0.46).set_z_index(2)

        left_header = MathTex(
            r"k=1,3,5,7,9\qquad r_k=\frac{4}{k\pi}",
            font_size=27, color=MUTED,
        ).move_to(LEFT * 3.55 + UP * 2.60)
        trace_label = VGroup(
            Line(LEFT * 0.32, RIGHT * 0.32, color=BLUE, stroke_width=4.0),
            body("partial sum (5 terms)", size=23, color=MUTED),
        ).arrange(RIGHT, buff=0.16).move_to(RIGHT * 0.20 + UP * 2.58)
        legend = VGroup(
            DashedLine(LEFT * 0.48, RIGHT * 0.48, color=MUTED, dash_length=0.11, stroke_width=2.0),
            body("target square wave", size=23, color=MUTED),
        ).arrange(RIGHT, buff=0.18).move_to(RIGHT * 3.55 + UP * 2.61)

        plus_one = body("+1", size=23, color=MUTED).move_to(RIGHT * 6.02 + UP * (Y_SCALE - 0.02))
        minus_one = body("\u22121", size=23, color=MUTED).move_to(RIGHT * 6.02 + DOWN * (Y_SCALE + 0.02))
        theta_label = MathTex(r"\theta", font_size=32, color=MUTED).move_to(RIGHT * 6.02 + DOWN * 0.36)

        def trace():
            t = float(theta.get_value())
            if t <= 1e-6:
                return VGroup()
            count = max(2, int(180 * t / (2 * np.pi)) + 2)
            pts = [wave_point(float(s)) for s in np.linspace(0.0, t, count)]
            bright = VMobject().set_points_as_corners(pts).set_stroke(BLUE, width=4.2)
            glow = VMobject().set_points_as_corners(pts).set_stroke(BLUE, width=11.0, opacity=0.13)
            return VGroup(glow, bright).set_z_index(5)

        curve = always_redraw(trace)

        formula = MathTex(
            r"S_5(\theta)=\frac{4}{\pi}\sum_{k\in\{1,3,5,7,9\}}\frac{\sin(k\theta)}{k}",
            font_size=33,
            color=TEXT,
        ).move_to(DOWN * 3.36)
        formula.set_color_by_tex("S_5(\\theta)", YELLOW)

        self.play(
            FadeIn(epi), FadeIn(baseline), FadeIn(target), FadeIn(legend),
            FadeIn(left_header), FadeIn(trace_label),
            FadeIn(plus_one), FadeIn(minus_one), FadeIn(theta_label),
            FadeIn(curve), FadeIn(formula, shift=0.1 * UP),
            run_time=1.4,
        )
        self.wait(1.0)
        self.play(theta.animate.set_value(2 * np.pi), run_time=12.0, rate_func=linear)
        self.wait(4.8)

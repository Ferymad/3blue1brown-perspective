"""A toy attention diagram: one query, four keys, softmax weights, blended values.

The displayed weights are the actual softmax of the toy scaled scores
[1.0, 3.0, 2.0, 0.5], rounded to two decimals; they sum to 1.00.  This is
an illustration, not a trained model.
"""

from __future__ import annotations

import math

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Dot,
    FadeIn,
    GrowFromEdge,
    Line,
    MathTex,
    RoundedRectangle,
    Scene,
    Transform,
    VGroup,
)

from lib.palette import AXIS, BACKGROUND, BLUE, GOLD, GREEN, GRID, MUTED, PANEL, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title

TOKENS = ["The", "cat", "sat", "down"]
SCORES = [1.0, 3.0, 2.0, 0.5]
COLORS = [BLUE, GREEN, GOLD]
TAG_NAMES = ["Q", "K", "V"]
TAG_LEGEND = ["query", "key", "value"]


def softmax(xs: list[float]) -> list[float]:
    m = max(xs)
    ex = [math.exp(x - m) for x in xs]
    total = sum(ex)
    return [v / total for v in ex]


class AttentionBlock(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        weights = softmax(SCORES)
        rounded = [round(w, 2) for w in weights]
        assert abs(sum(rounded) - 1.0) < 1e-9, rounded

        heading = title("Attention: a weighted blend of values", size=42)
        heading.to_edge(UP, buff=0.38)
        beat = body("Every token offers a query, a key, and a value.", size=25, color=MUTED).move_to(UP * 2.82)
        self.play(FadeIn(heading, shift=0.12 * UP), FadeIn(beat), run_time=1.0)

        xs = [-3.9, -1.3, 1.3, 3.9]
        cards = []
        for i, (word, x) in enumerate(zip(TOKENS, xs)):
            card = RoundedRectangle(
                width=1.85, height=0.78, corner_radius=0.14,
                fill_color=PANEL, fill_opacity=1.0, stroke_color=GRID, stroke_width=2.0,
            ).move_to(x * RIGHT + 2.12 * UP)
            label = body(word, size=32, color=TEXT).move_to(card)
            cards.append(VGroup(card, label))
        self.play(FadeIn(VGroup(*cards), lag_ratio=0.12), run_time=1.0)
        self.wait(0.5)

        # Q/K/V tags under every token.
        tags = []
        for i, x in enumerate(xs):
            row = VGroup()
            for j, (name, color) in enumerate(zip(TAG_NAMES, COLORS)):
                pill = RoundedRectangle(
                    width=0.44, height=0.34, corner_radius=0.08,
                    fill_color=color, fill_opacity=0.95, stroke_width=0,
                )
                letter = body(name, size=21, color=BACKGROUND, weight="BOLD")
                row.add(VGroup(pill, letter.move_to(pill)))
            row.arrange(RIGHT, buff=0.09).move_to(x * RIGHT + 1.43 * UP)
            tags.append(row)
        self.play(FadeIn(VGroup(*tags), lag_ratio=0.025), run_time=1.2)
        self.wait(0.7)

        # The query token is "sat"; its Q tag gets a yellow ring.
        cards[2][0].set_stroke(YELLOW, width=3.0)
        tags[2][0][0].set_stroke(YELLOW, width=3.0)
        new_beat = body("The query from \u201csat\u201d scores each key.", size=25, color=MUTED).move_to(UP * 2.82)
        self.play(Transform(beat, new_beat), run_time=0.6)

        score_label = MathTex(r"q\cdot k/\sqrt{d}", font_size=30, color=MUTED).move_to(6.05 * LEFT + 0.96 * UP)
        scores = []
        for x, s in zip(xs, SCORES):
            sc = body(f"{s:.1f}", size=29, color=TEXT).move_to(x * RIGHT + 0.96 * UP)
            scores.append(sc)
        self.play(FadeIn(score_label), FadeIn(VGroup(*scores), lag_ratio=0.12), run_time=0.9)
        self.wait(1.1)

        # Softmax weights as bars on a common baseline.
        base_y = -0.92
        bar_max_h = 1.35
        weight_label = body("weights", size=24, color=MUTED).move_to(5.98 * LEFT + DOWN * 0.80)
        weight_base = Line(
            (xs[0] - 0.68) * RIGHT + base_y * UP, (xs[-1] + 0.68) * RIGHT + base_y * UP,
            color=AXIS, stroke_width=1.6,
        ).set_z_index(0)
        bars, w_labels = [], []
        top_i = max(range(len(weights)), key=lambda i: weights[i])
        for i, (x, w) in enumerate(zip(xs, weights)):
            h = max(0.06, w * bar_max_h)
            color = YELLOW if i == top_i else BLUE
            bar = RoundedRectangle(
                width=1.05, height=h, corner_radius=0.06,
                fill_color=color, fill_opacity=0.92, stroke_width=0,
            ).move_to(x * RIGHT + (base_y + h / 2) * UP)
            bar.set_z_index(2)
            bars.append(bar)
            w_labels.append(body(f"{w:.2f}", size=26, color=color).move_to(x * RIGHT + (base_y + h + 0.20) * UP))

        new_beat = body("Softmax turns the scores into weights that sum to 1.00.", size=25, color=MUTED).move_to(UP * 2.82)
        self.play(Transform(beat, new_beat), run_time=0.6)
        self.play(
            FadeIn(weight_label), FadeIn(weight_base),
            *[GrowFromEdge(b, DOWN) for b in bars],
            FadeIn(VGroup(*w_labels)),
            run_time=1.4,
        )
        self.wait(1.5)

        # Output: the same weights applied to the value vectors.
        new_beat = body("The output is a weighted blend of the value vectors.", size=25, color=MUTED).move_to(UP * 2.82)
        self.play(Transform(beat, new_beat), run_time=0.6)

        panel = RoundedRectangle(
            width=10.9, height=1.32, corner_radius=0.16,
            fill_color=PANEL, fill_opacity=1.0, stroke_color=GRID, stroke_width=1.8,
        ).move_to(DOWN * 1.98)
        out_math = MathTex(
            rf"\text{{new sat}} \;=\; {rounded[0]:.2f}\,v_{{\text{{The}}}} \;+\; {rounded[1]:.2f}\,v_{{\text{{cat}}}} \;+\; {rounded[2]:.2f}\,v_{{\text{{sat}}}} \;+\; {rounded[3]:.2f}\,v_{{\text{{down}}}}",
            font_size=34, color=TEXT,
        ).move_to(DOWN * 1.76)
        out_math.set_color_by_tex("0.63", YELLOW)
        out_math.set_color_by_tex("0.23", YELLOW)
        out_note = body("mostly \u201ccat\u201d, with some \u201csat\u201d and \u201cdown\u201d", size=24, color=MUTED).move_to(DOWN * 2.34)
        self.play(FadeIn(panel, shift=0.08 * UP), FadeIn(out_math), FadeIn(out_note), run_time=1.2)

        footnote = body(
            "Toy example, d = 4: weights are the softmax of [1.0, 3.0, 2.0, 0.5], rounded.",
            size=22, color=MUTED,
        ).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(footnote), run_time=0.8)
        self.wait(2.8)

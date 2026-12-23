"""A 2x2 matrix moves the grid, the basis vectors and the unit square.

Environment:
    THREEB1B_MATRIX="1,1,0,1"   row-major entries a,b,c,d of [[a,b],[c,d]]
"""

from __future__ import annotations

import os

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    ApplyMatrix,
    Arrow,
    FadeIn,
    MathTex,
    NumberPlane,
    Polygon,
    Scene,
    VGroup,
    smooth,
)

from lib.palette import AXIS, BLUE, GREEN, GRID, MUTED, TEAL, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title


def parse_matrix(raw: str | None) -> np.ndarray:
    text = raw or "1,1,0,1"
    parts = [p for p in text.replace(";", ",").split(",") if p.strip() != ""]
    if len(parts) != 4:
        raise ValueError('THREEB1B_MATRIX must have four comma-separated numbers, e.g. "1,1,0,1"')
    try:
        vals = [float(p) for p in parts]
    except ValueError:
        raise ValueError(f"THREEB1B_MATRIX contains a non-number: {raw!r}") from None
    if not all(np.isfinite(v) for v in vals):
        raise ValueError("THREEB1B_MATRIX entries must be finite")
    return np.array(vals).reshape(2, 2)


def fmt(v: float) -> str:
    return f"{v:g}"


class MatrixTransform(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        A = parse_matrix(os.environ.get("THREEB1B_MATRIX"))
        (a, b), (c, d) = A
        det = float(a * d - b * c)
        area_scale = abs(det)

        heading = title("A matrix moves the whole grid", size=42)
        heading.to_edge(UP, buff=0.38)
        self.play(FadeIn(heading, shift=0.15 * UP), run_time=1.0)

        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            x_length=7.0,
            y_length=5.1,
            background_line_style={"stroke_color": GRID, "stroke_width": 1.4, "stroke_opacity": 0.9},
            axis_config={"color": AXIS, "stroke_width": 2.2, "include_tip": False, "include_ticks": False},
        ).move_to(LEFT * 2.35 + DOWN * 0.42)
        plane.set_z_index(0)
        origin = plane.c2p(0, 0)

        square = Polygon(
            plane.c2p(0, 0), plane.c2p(1, 0), plane.c2p(1, 1), plane.c2p(0, 1),
            stroke_color=TEXT, stroke_width=2.4, fill_color=BLUE, fill_opacity=0.20,
        ).set_z_index(2)
        i_vec = Arrow(origin, plane.c2p(1, 0), buff=0, color=BLUE, stroke_width=5.5, tip_length=0.2).set_z_index(4)
        j_vec = Arrow(origin, plane.c2p(0, 1), buff=0, color=YELLOW, stroke_width=5.5, tip_length=0.2).set_z_index(4)
        i_lab = MathTex(r"\hat{\imath}", font_size=40, color=BLUE).next_to(i_vec.get_end(), DOWN + RIGHT, buff=0.06).set_z_index(5)
        j_lab = MathTex(r"\hat{\jmath}", font_size=40, color=YELLOW).next_to(j_vec.get_end(), UP + RIGHT, buff=0.06).set_z_index(5)

        self.play(FadeIn(plane, shift=0.1 * UP), run_time=1.0)
        self.play(FadeIn(square), FadeIn(i_vec), FadeIn(j_vec), FadeIn(i_lab), FadeIn(j_lab), run_time=0.9)
        self.wait(0.5)

        panel_x = 4.15
        matrix = MathTex(
            r"A=", r"\begin{bmatrix}" + fmt(a) + r" & " + fmt(b) + r" \\ " + fmt(c) + r" & " + fmt(d) + r"\end{bmatrix}",
            font_size=56, color=TEXT,
        ).move_to(panel_x * RIGHT + 1.58 * UP)

        explain = body("Columns = new basis vectors", size=26, color=MUTED)
        explain.move_to(panel_x * RIGHT + 0.55 * UP)

        i_dest = MathTex(r"\hat{\imath}\mapsto (" + fmt(a) + r"," + fmt(c) + r")", font_size=38, color=BLUE)
        i_dest.move_to(panel_x * RIGHT + DOWN * 0.12)
        j_dest = MathTex(r"\hat{\jmath}\mapsto (" + fmt(b) + r"," + fmt(d) + r")", font_size=38, color=YELLOW)
        j_dest.move_to(panel_x * RIGHT + DOWN * 0.82)

        det_line = MathTex(r"\det A=" + fmt(det), font_size=38, color=GREEN)
        det_line.move_to(panel_x * RIGHT + DOWN * 1.62)
        area_line = body(f"unit square area: 1 \u2192 {fmt(area_scale)}", size=27, color=TEXT)
        area_line.move_to(panel_x * RIGHT + DOWN * 2.28)

        footer = body("The columns tell you where the basis vectors go.", size=24, color=MUTED)
        footer.to_edge(DOWN, buff=0.28)

        self.play(FadeIn(matrix, shift=0.1 * UP), FadeIn(explain, shift=0.1 * UP), run_time=1.0)
        self.play(FadeIn(i_dest), FadeIn(j_dest), run_time=0.8)
        self.wait(0.8)

        # Move the basis arrows first; their labels slide to the new tips while
        # the matrix transforms every point of the grid and unit square.
        self.play(
            ApplyMatrix(A, VGroup(plane, square, i_vec, j_vec), about_point=origin),
            i_lab.animate.move_to(plane.c2p(a, c) + DOWN * 0.27 + RIGHT * 0.16),
            j_lab.animate.move_to(plane.c2p(b, d) + UP * 0.27 + RIGHT * 0.16),
            run_time=2.8,
            rate_func=smooth,
        )
        self.play(FadeIn(det_line, shift=0.1 * UP), FadeIn(area_line, shift=0.1 * UP), FadeIn(footer), run_time=1.1)
        self.wait(2.7)

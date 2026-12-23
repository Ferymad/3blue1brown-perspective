"""Task C - a 2x2 matrix acting on the standard grid and the unit square.

M = [[a, b], [c, d]] is read from THREEB1B_MATRIX (row-major, default "3,1,2,2").
Every arrow, square, parallelogram and readout below is computed from that
matrix: columns (a, c) and (b, d) are the images of e1 = (1, 0) and e2 = (0, 1),
and the image of a point p is M p.  The rendered scene is one silent 1080p30
clip; see build.sh for the exact command.

Geometry is drawn in a fixed camera on the standard plane, so the origin stays
at the same screen point throughout: a position (x, y) in the plane maps to
P(x, y) = PLANE_CENTER + (x, y) - (1.5, 1.65).  One unit of x or y is one scene
unit on screen (equal aspect), which is what makes the area comparison honest.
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
    GrowArrow,
    Line,
    MathTex,
    Polygon,
    Rectangle,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    VMobject,
    smooth,
)

from lib.palette import (
    BACKGROUND,
    BLUE,
    GOLD,
    GREEN,
    MUTED,
    PANEL,
    TEXT,
    YELLOW,
)
from lib.style import body, set_scene_defaults, title

# --------------------------------------------------------------------------
# Geometry / layout constants (scene units; frame is 14.222 x 8.0)
# --------------------------------------------------------------------------
X_MIN, X_MAX = -2.0, 5.0  # visible original x-grid: integer lines -2..5
Y_MIN, Y_MAX = -1.5, 4.8  # visible original y-grid: integer lines -1..4
PLANE_CENTER = np.array([-3.0, -0.22, 0.0])

# Styling
GRID_ORIGINAL = "#3E586E"  # opening grid; the same lines then move with M
AXIS_ORIGINAL = "#9DB2C5"
GHOST_GRID = "#35475A"  # original grid kept behind as a quiet reference
GHOST_AXIS = "#65768A"
GHOST_FILL = BLUE
GHOST_STROKE = "#8FD4E6"
CARD_STROKE = "#22303F"
DIVIDER = "#3A4C5F"
ARROW_ORIG_W = 6.0
ARROW_IMAGE_W = 6.5


def parse_matrix(raw: str | None) -> np.ndarray:
    """Row-major a,b,c,d -> [[a, b], [c, d]], with the same checks as the toolkit."""
    text = raw or "3,1,2,2"
    parts = [p for p in text.replace(";", ",").split(",") if p.strip() != ""]
    if len(parts) != 4:
        raise ValueError('THREEB1B_MATRIX must have four comma-separated numbers, e.g. "3,1,2,2"')
    try:
        vals = [float(p) for p in parts]
    except ValueError:
        raise ValueError(f"THREEB1B_MATRIX contains a non-number: {raw!r}") from None
    if not all(np.isfinite(v) for v in vals):
        raise ValueError("THREEB1B_MATRIX entries must be finite")
    return np.array(vals, dtype=float).reshape(2, 2)


def fmt(v: float) -> str:
    return f"{v:g}"


def P(x: float, y: float) -> np.ndarray:
    """Plane coordinates -> scene coordinates (equal x/y scale, origin fixed)."""
    return PLANE_CENTER + np.array([x - (X_MIN + X_MAX) / 2.0, y - (Y_MIN + Y_MAX) / 2.0, 0.0])


def backed(mob, pad_x: float = 0.14, pad_y: float = 0.08, opacity: float = 0.86, z: float = 5.0) -> VGroup:
    """Put a canvas-coloured, borderless card behind a label so it stays readable over the grid."""
    rect = RoundedRectangle(
        corner_radius=0.08,
        width=mob.width + 2 * pad_x,
        height=mob.height + 2 * pad_y,
        stroke_width=0,
    )
    rect.set_fill(BACKGROUND, opacity=opacity).move_to(mob.get_center()).set_z_index(z)
    mob.set_z_index(z + 0.1)
    return VGroup(rect, mob)


def grid_lines(color: str, width: float, opacity: float) -> VGroup:
    """Original integer grid: vertical x = k and horizontal y = k, drawn in the fixed camera."""
    lines = []
    for k in range(int(np.ceil(X_MIN)), int(np.floor(X_MAX)) + 1):
        lines.append(Line(P(k, Y_MIN), P(k, Y_MAX), stroke_color=color, stroke_width=width, stroke_opacity=opacity))
    for k in range(int(np.ceil(Y_MIN)), int(np.floor(Y_MAX)) + 1):
        lines.append(Line(P(X_MIN, k), P(X_MAX, k), stroke_color=color, stroke_width=width, stroke_opacity=opacity))
    return VGroup(*lines)


def axis_lines(color: str, width: float, opacity: float) -> VGroup:
    x_axis = Line(P(X_MIN, 0), P(X_MAX, 0), stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    y_axis = Line(P(0, Y_MIN), P(0, Y_MAX), stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    return VGroup(x_axis, y_axis)


def bracket(x: float, y: float, side: int, half_h: float = 0.57, tick: float = 0.15) -> VMobject:
    """A clean square bracket (vertical stroke + two short shoulders) for the matrix."""
    pts = [
        np.array([x + tick * side, y + half_h, 0.0]),
        np.array([x, y + half_h, 0.0]),
        np.array([x, y - half_h, 0.0]),
        np.array([x + tick * side, y - half_h, 0.0]),
    ]
    b = VMobject(stroke_color=TEXT, stroke_width=3.2, stroke_opacity=1.0)
    b.set_points_as_corners(pts)
    return b


class MatrixGridScene(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        A = parse_matrix(os.environ.get("THREEB1B_MATRIX"))
        (a, b), (c, d) = A
        det = float(a * d - b * c)
        area_scale = abs(det)
        origin = P(0, 0)

        # ---------------------------------------------------------------
        # Fixed reference layer: the original integer grid and axes.
        # It sits under the moving copy, so it is invisible at first and is
        # revealed as a quiet grey ghost once the moving grid leaves.
        # ---------------------------------------------------------------
        ref_grid = grid_lines(GHOST_GRID, 1.7, 0.84).set_z_index(0.0)
        ref_axes = axis_lines(GHOST_AXIS, 2.2, 0.62).set_z_index(0.2)

        # Moving copy: at t=0 exactly the original grid; ApplyMatrix moves it.
        mov_lines = grid_lines(GRID_ORIGINAL, 1.8, 0.95).set_z_index(0.8)
        mov_axes = axis_lines(AXIS_ORIGINAL, 2.4, 1.0).set_z_index(0.9)

        # Original unit square, kept at its starting position as a blue ghost.
        unit_square = [P(0, 0), P(1, 0), P(1, 1), P(0, 1)]
        ghost_sq = Polygon(
            *unit_square,
            stroke_color=GHOST_STROKE,
            stroke_width=2.2,
            stroke_opacity=0.85,
            fill_color=GHOST_FILL,
            fill_opacity=0.07,
        ).set_z_index(2.5)

        # The square that moves: starts as the original unit square, ends as M(unit square).
        image_sq = Polygon(
            *unit_square,
            stroke_color="#C6EEF7",
            stroke_width=2.8,
            fill_color=BLUE,
            fill_opacity=0.24,
        ).set_z_index(2.2)

        # Original basis vectors (drawn from the fixed origin).
        i_vec = Arrow(
            origin, P(1, 0), buff=0, color=BLUE, stroke_width=ARROW_ORIG_W, tip_length=0.21
        ).set_z_index(3.5)
        j_vec = Arrow(
            origin, P(0, 1), buff=0, color=YELLOW, stroke_width=ARROW_ORIG_W, tip_length=0.21
        ).set_z_index(3.6)

        # Image basis vectors: columns of M.  They are grown after the grid has moved,
        # so their arrowheads are never sheared by the matrix.
        m_e1 = A @ np.array([1.0, 0.0])
        m_e2 = A @ np.array([0.0, 1.0])
        img_i = Arrow(
            origin, P(*m_e1), buff=0, color=GREEN, stroke_width=ARROW_IMAGE_W, tip_length=0.274
        ).set_z_index(4.5)
        img_j = Arrow(
            origin, P(*m_e2), buff=0, color=GOLD, stroke_width=ARROW_IMAGE_W, tip_length=0.274
        ).set_z_index(4.6)

        # Clip the plotting region: four background-coloured masks cover any grid line
        # that would otherwise spill past the original grid's rectangle (scene x in
        # [-6.5, 0.5], y in [-3.37, 2.93]).  The frame, title, footer and readout card
        # sit above the masks; nothing else is drawn in those bands.
        clip_z = 1.4
        masks = VGroup(
            Rectangle(width=14.6, height=1.16, stroke_width=0).set_fill(BACKGROUND, opacity=1.0).move_to([0.0, 3.52, 0.0]),
            Rectangle(width=14.6, height=0.68, stroke_width=0).set_fill(BACKGROUND, opacity=1.0).move_to([0.0, -3.72, 0.0]),
            Rectangle(width=0.70, height=8.2, stroke_width=0).set_fill(BACKGROUND, opacity=1.0).move_to([-6.86, 0.0, 0.0]),
            Rectangle(width=6.80, height=8.2, stroke_width=0).set_fill(BACKGROUND, opacity=1.0).move_to([3.91, 0.0, 0.0]),
        ).set_z_index(clip_z)

        # ---------------------------------------------------------------
        # Figure labels (all positions on the fixed camera plane)
        # ---------------------------------------------------------------
        # Original unit-square label: stays up throughout, to the left of the ghost square.
        orig_lab = VGroup(
            body("unit square", size=28, color=BLUE),
            body("area = 1", size=28, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.07)
        orig_lab.move_to([-5.69, -1.30, 0.0])
        orig_lab_g = backed(orig_lab, pad_x=0.13, pad_y=0.08, opacity=0.82, z=5.0)

        # Original basis labels, next to their arrows and kept fixed.
        i_lab = MathTex(r"\hat{\imath} = (1,0)", font_size=36, color=BLUE).move_to(P(1.0, -0.44))
        j_lab = MathTex(r"\hat{\jmath} = (0,1)", font_size=36, color=YELLOW).move_to([-5.60, -0.55, 0.0])
        i_lab_g = backed(i_lab, pad_x=0.13, pad_y=0.075, opacity=0.84, z=5.0)
        j_lab_g = backed(j_lab, pad_x=0.13, pad_y=0.075, opacity=0.84, z=5.0)

        # Image basis labels, revealed with the image arrows.
        img_i_lab = MathTex(
            r"M\hat{\imath} = (" + fmt(m_e1[0]) + "," + fmt(m_e1[1]) + r")", font_size=36, color=GREEN
        )
        img_i_lab.move_to([-1.15 + img_i_lab.width / 2.0, -0.36, 0.0])
        img_j_lab = MathTex(
            r"M\hat{\jmath} = (" + fmt(m_e2[0]) + "," + fmt(m_e2[1]) + r")", font_size=36, color=GOLD
        )
        img_j_lab.move_to([-3.74 - img_j_lab.width / 2.0, 0.70, 0.0])
        img_i_lab_g = backed(img_i_lab, pad_x=0.13, pad_y=0.075, opacity=0.86, z=5.0)
        img_j_lab_g = backed(img_j_lab, pad_x=0.13, pad_y=0.075, opacity=0.86, z=5.0)

        # Area of the image parallelogram, set inside it (upper-middle, where the
        # slanted parallelogram is wide enough for the label to clear both edges).
        inside_area = body(f"area = {fmt(area_scale)}", size=30, color=GREEN).move_to([-2.35, 0.28, 0.0])
        inside_area.set_z_index(2.9)

        # Name of the image parallelogram, in the open area below its shallow lower edge.
        name_img = body("image of unit square", size=28, color=GOLD).move_to([-1.0, -1.50, 0.0])
        name_img_g = backed(name_img, pad_x=0.13, pad_y=0.075, opacity=0.84, z=5.0)

        # ---------------------------------------------------------------
        # Right-hand readout card
        # ---------------------------------------------------------------
        card = RoundedRectangle(
            corner_radius=0.16,
            width=5.65,
            height=6.10,
            fill_color=PANEL,
            fill_opacity=0.94,
            stroke_color=CARD_STROKE,
            stroke_width=1.5,
        ).move_to([4.125, -0.10, 0.0])
        card.set_z_index(clip_z + 0.15)

        # Matrix, typeset from the entries; columns coloured like the image basis arrows.
        MAT_Y = 2.08
        m_eq = MathTex(r"M =", font_size=62, color=TEXT).move_to([3.08, MAT_Y, 0.0])
        e_a = MathTex(fmt(a), font_size=58, color=GREEN).move_to([4.58, MAT_Y + 0.33, 0.0])
        e_b = MathTex(fmt(b), font_size=58, color=GOLD).move_to([5.40, MAT_Y + 0.33, 0.0])
        e_c = MathTex(fmt(c), font_size=58, color=GREEN).move_to([4.58, MAT_Y - 0.33, 0.0])
        e_d = MathTex(fmt(d), font_size=58, color=GOLD).move_to([5.40, MAT_Y - 0.33, 0.0])
        lb = bracket(4.16, MAT_Y, +1)
        rb = bracket(5.82, MAT_Y, -1)
        col_i = MathTex(r"M\hat{\imath}", font_size=32, color=GREEN).move_to([4.58, 1.20, 0.0])
        col_j = MathTex(r"M\hat{\jmath}", font_size=32, color=GOLD).move_to([5.40, 1.20, 0.0])
        matrix_group = VGroup(m_eq, lb, rb, e_a, e_b, e_c, e_d)
        col_labels = VGroup(col_i, col_j)

        # Where the original basis vectors land: original (blue / yellow) -> image (green / gold).
        row_i = VGroup(
            MathTex(r"\hat{\imath} = (1,0)", font_size=36, color=BLUE),
            MathTex(r"\mapsto", font_size=36, color=MUTED),
            MathTex(r"M\hat{\imath} = (" + fmt(m_e1[0]) + "," + fmt(m_e1[1]) + r")", font_size=36, color=GREEN),
        ).arrange(RIGHT, buff=0.32)
        row_i.move_to([4.125, 0.55, 0.0])
        row_j = VGroup(
            MathTex(r"\hat{\jmath} = (0,1)", font_size=36, color=YELLOW),
            MathTex(r"\mapsto", font_size=36, color=MUTED),
            MathTex(r"M\hat{\jmath} = (" + fmt(m_e2[0]) + "," + fmt(m_e2[1]) + r")", font_size=36, color=GOLD),
        ).arrange(RIGHT, buff=0.32)
        row_j.move_to([4.125, -0.11, 0.0])
        rows = VGroup(row_i, row_j)

        divider = Line([1.75, -0.66, 0.0], [6.50, -0.66, 0.0], stroke_color=DIVIDER, stroke_width=2.0)

        det_line = MathTex(
            r"\det M = " + fmt(a) + r"\cdot " + fmt(d) + r" - " + fmt(b) + r"\cdot " + fmt(c) + r" = " + fmt(det),
            font_size=38,
            color=GREEN,
        ).move_to([4.125, -1.06, 0.0])

        def swatch(fill: str, stroke: str) -> RoundedRectangle:
            return RoundedRectangle(
                corner_radius=0.05, width=0.25, height=0.25, fill_color=fill, fill_opacity=0.38,
                stroke_color=stroke, stroke_width=2.0,
            )

        def area_text(name: str, value: str) -> VGroup:
            return VGroup(body(name, size=29, color=TEXT), body(value, size=29, color=GREEN)).arrange(RIGHT, buff=0.17)

        area_rows = VGroup(
            VGroup(swatch(BLUE, BLUE), area_text("unit square:", f"area {fmt(1.0)}")).arrange(RIGHT, buff=0.17),
            VGroup(swatch(GOLD, GREEN), area_text("image:", f"area {fmt(area_scale)}")).arrange(RIGHT, buff=0.17),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        area_rows.move_to([4.125, -1.88, 0.0])

        takeaway = body(f"area scale = {fmt(area_scale)}", size=34, color=GREEN, weight="MEDIUM")
        takeaway_pill = RoundedRectangle(
            corner_radius=0.14,
            width=takeaway.width + 0.58,
            height=0.64,
            fill_color=GREEN,
            fill_opacity=0.11,
            stroke_color=GREEN,
            stroke_opacity=0.6,
            stroke_width=1.6,
        ).move_to([4.125, -2.69, 0.0])
        takeaway.move_to(takeaway_pill.get_center())
        takeaway_g = VGroup(takeaway_pill, takeaway)

        heading = title("A matrix moves the whole grid", size=42)
        heading.to_edge(UP, buff=0.36)

        footer = body("The columns tell you where the basis vectors go.", size=24, color=MUTED).move_to([0.0, -3.66, 0.0])
        heading.set_z_index(6.0)
        footer.set_z_index(6.0)
        # Panel contents stay above the card and the clipping masks.
        for m in (matrix_group, col_labels, rows, divider, det_line, area_rows, takeaway_g):
            m.set_z_index(clip_z + 0.6)

        # ---------------------------------------------------------------
        # Beats
        # ---------------------------------------------------------------
        # 0. Title.
        self.play(FadeIn(heading, shift=0.14 * UP), run_time=0.75)

        # 1. Card + the original standard grid and axes appear.
        self.play(
            FadeIn(card, shift=0.08 * UP),
            FadeIn(VGroup(ref_grid, ref_axes, mov_lines, mov_axes)),
            FadeIn(masks),
            run_time=0.85,
        )
        self.wait(0.30)

        # 2. The unit square and the original basis vectors, with their labels.
        self.play(
            FadeIn(ghost_sq),
            FadeIn(image_sq),
            FadeIn(i_vec),
            FadeIn(j_vec),
            FadeIn(orig_lab_g),
            FadeIn(j_lab_g),
            FadeIn(i_lab_g),
            run_time=0.90,
        )
        self.wait(0.45)

        # 3. The matrix and its column labels; then the basis-vector table.
        self.play(FadeIn(matrix_group, shift=0.08 * UP), FadeIn(col_labels, shift=0.05 * UP), run_time=0.80)
        self.play(FadeIn(rows, shift=0.06 * UP), run_time=0.80)
        self.wait(1.05)

        # 4. Apply M: the moving grid, the moving axes and the unit square follow the
        #    matrix linearly; the origin is the fixed point of the action.  The original
        #    basis arrows stay at the origin and dim to a ghost, while their labels stay.
        self.play(
            ApplyMatrix(A, VGroup(mov_lines, mov_axes, image_sq), about_point=origin),
            i_vec.animate.set_opacity(0.84),
            j_vec.animate.set_opacity(0.84),
            run_time=2.90,
            rate_func=smooth,
        )
        self.wait(0.55)

        # 5. Grow the image basis vectors (columns of M), recolour the landed square as
        #    the image parallelogram, and reveal its name and area.
        self.play(
            GrowArrow(img_i),
            GrowArrow(img_j),
            image_sq.animate.set_fill(GOLD, opacity=0.20).set_stroke(GREEN, width=3.2, opacity=1.0),
            FadeIn(img_i_lab_g, shift=0.06 * UP),
            FadeIn(img_j_lab_g, shift=0.06 * UP),
            FadeIn(inside_area, shift=0.05 * UP),
            FadeIn(name_img_g, shift=0.05 * UP),
            run_time=1.35,
        )

        # 6. Determinant, the area comparison, the area-scale badge and the closing line.
        self.play(
            FadeIn(det_line, shift=0.08 * UP),
            FadeIn(area_rows, shift=0.08 * UP),
            FadeIn(takeaway_g, shift=0.08 * UP),
            FadeIn(footer, shift=0.05 * UP),
            run_time=0.95,
        )

        # 7. Final hold: everything stays readable on one frame.
        self.wait(5.5)

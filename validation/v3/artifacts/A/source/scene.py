"""Task A — Why the derivative of x^2 is 2x: a secant becomes the tangent.

A fixed point P = (2, 4) and a moving point Q = (2+h, (2+h)^2) on y = x^2
define a secant line.  The gap h is held at the positive checkpoints

    2.00, 1.00, 0.50, 0.25, 0.10, 0.01

and between pauses it shrinks smoothly.  Both on-screen readouts (the live
"h = ... / slope = ..." row and the checklist of held pairs) are computed
from the SAME ValueTracker that places Q and draws the secant, so geometry
and arithmetic cannot drift apart.  At the smallest gap the yellow secant is
within a pixel of the dashed green tangent; the final beat replaces the
finite secant with the exact tangent y = 4x - 4 and states d/dx x^2 = 2x.

Built on the frozen toolkit's Manim CE 0.19.0 environment and house palette.
"""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Axes,
    Create,
    DashedLine,
    DecimalNumber,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    RoundedRectangle,
    Scene,
    Text,
    ValueTracker,
    VGroup,
    smooth,
)

import truth
from lib.palette import AXIS, BACKGROUND, BLUE, GOLD, GREEN, MUTED, TEXT, YELLOW
from lib.style import FONT, body, set_scene_defaults, title

# ----------------------------------------------------------------------------
# Layout (Manim frame units: x in [-7.11, 7.11], y in [-4, 4])
# ----------------------------------------------------------------------------
OX, OY = -6.60, -2.95          # pixel-space position of the graph origin
XLEN, YLEN = 6.35, 5.30        # physical size of the graph box
XMAX, YMAX = 4.25, 17.7        # data range drawn
YB = 1.0                       # data height of the h-bracket under the curve
PANEL_X = 3.55                 # centre of the right-hand algebra column
TITLE_BASELINE_BUFF = 0.36
RULE_BOX_FILL = "#12261D"

A = truth.A
F = truth.f
H0 = truth.H_VALUES[0]
SLOPES = [truth.secant_slope(A, h) for h in truth.H_VALUES]


def main_title() -> Text:
    return title("Why the derivative of x² is 2x", size=42).to_edge(UP, buff=TITLE_BASELINE_BUFF)


class SecantToTangent(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)

        # ------------------------------------------------------------------
        # Title
        # ------------------------------------------------------------------
        heading = main_title()

        # ------------------------------------------------------------------
        # Axes, curve, curve label
        # ------------------------------------------------------------------
        ax = Axes(
            x_range=[0, XMAX, 1],
            y_range=[0, YMAX, 4],
            x_length=XLEN,
            y_length=YLEN,
            axis_config={
                "color": AXIS,
                "stroke_width": 2,
                "include_tip": False,
                "include_ticks": True,
                "tick_size": 0.045,
                "font_size": 25,
            },
            x_axis_config={"numbers_to_include": [1, 2, 3, 4]},
            y_axis_config={"numbers_to_include": [4, 8, 12, 16]},
        ).move_to([OX + XLEN / 2, OY + YLEN / 2, 0])
        ax.x_axis.numbers.set_color(MUTED)
        ax.y_axis.numbers.set_color(MUTED)

        x_label = MathTex("x", font_size=34, color=MUTED).move_to(ax.c2p(XMAX + 0.22, 0.72))
        y_label = MathTex("y", font_size=34, color=MUTED).move_to(ax.c2p(0, YMAX + 0.86))

        curve = ax.plot(F, x_range=[0, 4.2], color=BLUE, stroke_width=6)
        curve_label = MathTex(r"y=x^2", font_size=40, color=BLUE).move_to(ax.c2p(0.82, 7.15))

        # ------------------------------------------------------------------
        # Geometry driven by one ValueTracker
        # ------------------------------------------------------------------
        tracker = ValueTracker(H0)

        def q_data():
            h = tracker.get_value()
            return A + h, F(A + h)

        def q_pos():
            xb, yb = q_data()
            return ax.c2p(xb, yb)

        def slope_value() -> float:
            # Read from the two plotted points; equals 4 + h.
            return truth.secant_slope(A, tracker.get_value())

        def secant_ends():
            h = tracker.get_value()
            m = truth.secant_slope(A, h)
            b = F(A) - m * A
            # Clip the infinite line to the visible graph box.
            xl = 0.0
            if b < 0:
                xl = max(xl, -b / m)
            xr = min(XMAX, (YMAX - b) / m)
            return ax.c2p(xl, m * xl + b), ax.c2p(xr, m * xr + b)

        p0, p1 = secant_ends()
        secant = Line(p0, p1, color=YELLOW, stroke_width=5).set_z_index(5)

        def update_secant(m):
            s, e = secant_ends()
            m.put_start_and_end_on(s, e)

        secant.add_updater(update_secant)

        # Fixed point P and moving point Q (P stays underneath, so at tiny h
        # the yellow Q sits inside the white P ring).
        dot_p = Dot(ax.c2p(A, F(A)), color=TEXT, radius=0.100).set_z_index(10)
        tag_p = (
            MathTex("P", font_size=32, color=TEXT)
            .next_to(dot_p, LEFT, buff=0.17)
            .shift(UP * 0.05)
            .set_z_index(12)
        )

        dot_q = Dot(q_pos(), color=YELLOW, radius=0.075).set_z_index(11)

        def update_dot_q(m):
            m.move_to(q_pos())

        dot_q.add_updater(update_dot_q)
        tag_q = MathTex("Q", font_size=32, color=YELLOW).set_z_index(12)

        def update_tag_q(m):
            m.move_to(q_pos() + UP * (0.075 + 0.11 + m.height / 2))

        update_tag_q(tag_q)
        tag_q.add_updater(update_tag_q)

        # Horizontal gap bracket labelled h, below the curve.
        tick_half = 0.080
        brace_main = Line(ax.c2p(A, YB), ax.c2p(A + H0, YB), color=YELLOW, stroke_width=4).set_z_index(6)
        brace_l = Line(DOWN * tick_half, UP * tick_half, color=YELLOW, stroke_width=4).set_z_index(6)
        brace_r = Line(DOWN * tick_half, UP * tick_half, color=YELLOW, stroke_width=4).set_z_index(6)

        def update_brace(m):
            xl = ax.c2p(A, YB)
            xr = ax.c2p(A + tracker.get_value(), YB)
            m.put_start_and_end_on(xl, xr)

        def update_brace_l(m):
            xl = ax.c2p(A, YB)
            m.put_start_and_end_on(xl + DOWN * tick_half, xl + UP * tick_half)

        def update_brace_r(m):
            xr = ax.c2p(A + tracker.get_value(), YB)
            m.put_start_and_end_on(xr + DOWN * tick_half, xr + UP * tick_half)

        for mob, fn in ((brace_main, update_brace), (brace_l, update_brace_l), (brace_r, update_brace_r)):
            fn(mob)
            mob.add_updater(fn)

        h_label = MathTex("h", font_size=38, color=YELLOW).set_z_index(12)

        def update_h_label(m):
            mid = ax.c2p(A + tracker.get_value() / 2, YB)
            m.move_to(mid + UP * 0.235)

        update_h_label(h_label)
        h_label.add_updater(update_h_label)

        # Dashed green tangent: the target the secant is heading for.
        m_tan = truth.tangent_slope(A)
        b_tan = truth.tangent_intercept(A)
        tan_xl = -b_tan / m_tan                      # y = 0 crossing: x = 1
        tan_xr = min(XMAX, (YMAX - b_tan) / m_tan)   # right edge of graph box
        tan_start = ax.c2p(tan_xl, m_tan * tan_xl + b_tan)
        tan_end = ax.c2p(tan_xr, m_tan * tan_xr + b_tan)
        ghost = DashedLine(
            tan_start, tan_end, dash_length=0.13, dashed_ratio=0.58, color=GREEN, stroke_width=3.2
        ).set_z_index(6)
        tan_label = MathTex(r"\mathrm{tangent:}\;\; y=4x-4", font_size=34, color=GREEN).move_to(
            ax.c2p(3.34, 3.52)
        ).set_z_index(13)

        # ------------------------------------------------------------------
        # Right column — secant phase
        # ------------------------------------------------------------------
        dot_lp = Dot(radius=0.050, color=TEXT)
        leg_p = VGroup(dot_lp, MathTex(r"P=(2,\,4)", font_size=30, color=TEXT)).arrange(RIGHT, buff=0.13)
        dot_lq = Dot(radius=0.050, color=YELLOW)
        leg_q = VGroup(dot_lq, MathTex(r"Q=(2+h,\,(2+h)^2)", font_size=30, color=YELLOW)).arrange(RIGHT, buff=0.13)
        legend = VGroup(leg_p, leg_q).arrange(RIGHT, buff=0.55).move_to([PANEL_X, 2.72, 0])

        formula = MathTex(
            r"m_{\text{secant}}", "=", r"\frac{(2+h)^2 - 4}{h}", "=", "4+h", font_size=40, color=TEXT
        ).move_to([PANEL_X, 1.93, 0])
        formula[0].set_color(YELLOW)   # names the yellow secant
        formula[4].set_color(YELLOW)   # the simplified slope 4 + h

        h_num = DecimalNumber(H0, num_decimal_places=2, include_sign=False, color=YELLOW, font_size=50)
        h_num.add_updater(lambda m: m.set_value(tracker.get_value()))
        h_read = VGroup(MathTex("h", font_size=42, color=YELLOW), MathTex("=", font_size=42, color=TEXT), h_num).arrange(
            RIGHT, buff=0.16
        )

        m_num = DecimalNumber(SLOPES[0], num_decimal_places=2, include_sign=False, color=YELLOW, font_size=50)
        m_num.add_updater(lambda m: m.set_value(slope_value()))
        m_read = VGroup(
            MathTex(r"\text{slope}", font_size=38, color=MUTED), MathTex("=", font_size=42, color=TEXT), m_num
        ).arrange(RIGHT, buff=0.16)
        readout = VGroup(h_read, m_read).arrange(RIGHT, buff=0.74).move_to([PANEL_X, 1.04, 0])

        divider = Line([0.82, 0.56, 0], [6.28, 0.56, 0], color=AXIS, stroke_width=1.5).set_opacity(0.55)

        # Checklist of the exact held checkpoints (two aligned columns).
        x_h_right, x_m_right = 2.18, 4.98
        head_h = MathTex("h", font_size=30, color=MUTED)
        head_h.move_to([x_h_right - head_h.width / 2, 0.27, 0])
        head_m = MathTex(r"\text{slope}=4+h", font_size=30, color=MUTED)
        head_m.move_to([x_m_right - head_m.width / 2, 0.27, 0])
        ledger_header = VGroup(head_h, head_m)

        row_y0, row_dy = -0.13, 0.37
        rows = []
        for i, (hv, mv) in enumerate(zip(truth.H_VALUES, SLOPES)):
            y = row_y0 - i * row_dy
            ch = MathTex(truth.fmt(hv), font_size=36, color=YELLOW)
            cm = MathTex(truth.fmt(mv), font_size=36, color=YELLOW)
            ch.move_to([x_h_right - ch.width / 2, y, 0])
            cm.move_to([x_m_right - cm.width / 2, y, 0])
            rows.append(VGroup(ch, cm))
        ledger_rows = VGroup(rows[0])

        note = body("As h → 0, the slope 4 + h heads to 4.", size=26, color=MUTED).move_to([PANEL_X, -2.78, 0])

        panel_group = VGroup(legend, formula, readout, divider, ledger_header, ledger_rows, note)

        footer = body("The tangent is the limit of the secants.", size=26, color=MUTED).move_to([PANEL_X, -3.32, 0])

        moving_parts = VGroup(secant, brace_main, brace_l, brace_r, h_label, dot_q, tag_q)

        # ------------------------------------------------------------------
        # Right column — final summary
        # ------------------------------------------------------------------
        kicker_f = Text("THE LIMIT", font=FONT, font_size=21, color=GOLD, weight="BOLD")
        kicker_f.move_to([PANEL_X, 2.72, 0])

        lim_line = MathTex(
            r"\text{slope}", "=", "4", "+", "h", r"\;\longrightarrow\;", "4", font_size=46, color=TEXT
        ).move_to([PANEL_X, 2.13, 0])
        lim_line[0].set_color(MUTED)
        for idx in (2, 3, 4):
            lim_line[idx].set_color(YELLOW)
        lim_line[5].set_color(MUTED)
        lim_line[6].set_color(GREEN)

        tan_eq = MathTex(r"\text{tangent at }(2,4)\text{:}\quad y=4x-4", font_size=42, color=GREEN).move_to(
            [PANEL_X, 1.38, 0]
        )

        sep_line = Line([1.05, 0.98, 0], [6.05, 0.98, 0], color=GREEN, stroke_width=1.6).set_opacity(0.45)

        rule_box = RoundedRectangle(
            width=4.85,
            height=1.70,
            corner_radius=0.16,
            fill_color=RULE_BOX_FILL,
            fill_opacity=1.0,
            stroke_color=GREEN,
            stroke_width=2.0,
        ).move_to([PANEL_X, -0.02, 0])
        rule = MathTex(r"\frac{d}{dx}\,x^2=2x", font_size=62, color=GREEN).move_to([PANEL_X, -0.02, 0]).set_z_index(2)

        at2_line = MathTex(
            r"\text{at }x=2\text{:}\quad ", "2x", "=", r"2\cdot2", "=", "4", font_size=42, color=TEXT
        ).move_to([PANEL_X, -1.33, 0])
        at2_line[1].set_color(GREEN)
        at2_line[5].set_color(GREEN)

        caption = body("The 4 is 2x evaluated at x = 2.", size=30, color=MUTED).move_to([PANEL_X, -2.08, 0])

        tangent_solid = Line(tan_start, tan_end, color=GREEN, stroke_width=6).set_z_index(7)

        # ------------------------------------------------------------------
        # Beat 0 — title and the graph
        # ------------------------------------------------------------------
        self.play(FadeIn(heading, shift=0.10 * UP), run_time=0.60)
        self.play(FadeIn(ax), FadeIn(x_label), FadeIn(y_label), run_time=0.60)
        self.play(Create(curve), FadeIn(curve_label, shift=0.08 * UP), run_time=0.75)

        # ------------------------------------------------------------------
        # Beat 1 — first secant: h = 2.00, slope = 6.00
        # ------------------------------------------------------------------
        self.play(
            FadeIn(dot_p),
            FadeIn(tag_p),
            FadeIn(dot_q),
            FadeIn(tag_q),
            FadeIn(secant),
            FadeIn(brace_main),
            FadeIn(brace_l),
            FadeIn(brace_r),
            FadeIn(h_label),
            FadeIn(ghost),
            FadeIn(tan_label),
            run_time=0.75,
        )
        self.play(
            FadeIn(legend, shift=0.07 * UP),
            FadeIn(formula, shift=0.07 * UP),
            FadeIn(readout, shift=0.07 * UP),
            FadeIn(divider),
            FadeIn(ledger_header),
            FadeIn(rows[0], shift=0.07 * UP),
            FadeIn(note, shift=0.07 * UP),
            FadeIn(footer, shift=0.07 * UP),
            run_time=0.75,
        )
        self.wait(1.15)

        # ------------------------------------------------------------------
        # Beat 2 — h shrinks through held checkpoints.  Each pause logs the
        # exact pair (h, 4+h) into the checklist; live readouts stay tied to
        # the tracker throughout every transition.
        # ------------------------------------------------------------------
        plan = [
            # (index of checkpoint, run_time for the slide, pause after the row)
            (1, 0.85, 1.05),
            (2, 0.70, 0.95),
            (3, 0.62, 0.88),
            (4, 0.62, 0.88),
            (5, 1.00, 1.95),
        ]
        for idx, slide_time, pause in plan:
            target_h = truth.H_VALUES[idx]
            self.play(tracker.animate.set_value(target_h), run_time=slide_time, rate_func=smooth)
            ledger_rows.add(rows[idx])
            self.play(FadeIn(rows[idx], shift=0.08 * RIGHT), run_time=0.25)
            self.wait(pause)

        # ------------------------------------------------------------------
        # Beat 3 — the finite secant gives way to the exact tangent
        # ------------------------------------------------------------------
        self.play(
            FadeOut(moving_parts),
            FadeOut(ghost),
            FadeOut(panel_group),
            FadeIn(tangent_solid),
            run_time=0.62,
        )
        self.play(
            FadeIn(kicker_f, shift=0.06 * UP),
            FadeIn(lim_line, shift=0.08 * UP),
            FadeIn(tan_eq, shift=0.08 * UP),
            FadeIn(sep_line),
            run_time=0.62,
        )
        self.play(FadeIn(rule_box), FadeIn(rule, shift=0.05 * UP), run_time=0.62)
        self.play(FadeIn(at2_line, shift=0.07 * UP), FadeIn(caption, shift=0.07 * UP), run_time=0.45)

        # Final hold: long enough to read the rule, tangent and 2x = 4.
        self.wait(4.20)

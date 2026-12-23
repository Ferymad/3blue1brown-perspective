"""Fourier epicycles building a square wave -- Task D.

Five odd harmonics k = 1, 3, 5, 7, 9 rotate as a chain of vectors.
Vector k has length r_k = 4/(k*pi), angle k*theta and vertical component
r_k sin(k*theta); the tip's height above the baseline is therefore the
partial sum S_N(theta).  The blue trace plots that height against theta.
The dashed curve is the ideal square wave (+1 on (0, pi), -1 on (pi, 2pi)).
Each pass adds one harmonic; earlier partial sums stay as faint ghosts.

Everything on screen is computed from the series; nothing is pre-rendered.
"""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    PI,
    Circle,
    DashedLine,
    DashedVMobject,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    Rectangle,
    Scene,
    ValueTracker,
    VGroup,
    VMobject,
    always_redraw,
    linear,
)

from lib.palette import AXIS, BACKGROUND, BLUE, GOLD, GREEN, GRID, MUTED, PURPLE, TEAL, TEXT, YELLOW
from lib.style import body, set_scene_defaults, title

# ----------------------------------------------------------------------------
# Mathematics: the only place the harmonics are defined.
# ----------------------------------------------------------------------------
HARMONICS = [1, 3, 5, 7, 9]                       # odd k only
RADII = [4.0 / (np.pi * k) for k in HARMONICS]    # r_k = 4/(k pi)
COLORS = [YELLOW, TEAL, GREEN, PURPLE, GOLD]      # one colour per harmonic
GHOST = "#6B8198"
TARGET = "#DCE3EC"

# ----------------------------------------------------------------------------
# Layout (Manim units; frame is 14.222 x 8, origin at centre).
# ----------------------------------------------------------------------------
Y0 = 0.30                 # shared baseline: chain base and wave zero
YS = 1.0                  # vertical units per unit of S_N; shared by both
BASE_X = -4.10            # epicycle chain base
X0, W = 0.35, 6.0         # wave plot: theta=0 at X0, theta=2pi at X0+W
CX = 3.45                 # centre of the insight / formula column
RADIUS_ONE = 4.0 / np.pi
PEAK5 = 1.182328          # first local maximum of S_5 at theta = pi/10


def partial_sum(theta: float, n: int) -> float:
    """S_n(theta) = (4/pi) * sum_{j=0}^{n-1} sin(k_j theta)/k_j."""
    return float(sum(RADII[j] * np.sin(HARMONICS[j] * theta) for j in range(n)))


def wave_point(theta: float, n: int):
    return np.array([X0 + W * theta / (2.0 * np.pi), Y0 + YS * partial_sum(theta, n), 0.0])


def chain(theta: float, n: int):
    """Centres and tips of the first n rotating vectors at angle theta."""
    center = np.array([BASE_X, Y0, 0.0])
    centers = [center.copy()]
    tips = []
    for j in range(n):
        k, r = HARMONICS[j], RADII[j]
        tip = center + np.array([YS * r * np.cos(k * theta), YS * r * np.sin(k * theta), 0.0])
        tips.append(tip)
        centers.append(tip)
        center = tip
    return centers, tips


class FourierSquareWave(Scene):
    def construct(self) -> None:
        set_scene_defaults(self)
        state = {"n": 1}
        theta = ValueTracker(0.0)
        new_fade = ValueTracker(1.0)

        # ---------------- static furniture: title, formula -----------------
        heading = title("A square wave, built from odd harmonics", size=34)
        heading.move_to([-6.55 + heading.width / 2, 3.40, 0.0])

        formula = MathTex(
            r"S_N(\theta)=\frac{4}{\pi}\sum_{\substack{k\ \mathrm{odd}\\ k\le N}}\frac{\sin(k\theta)}{k}",
            font_size=34,
            color=TEXT,
        )
        try:
            formula.set_color_by_tex("S_N(\\theta)", YELLOW)
        except Exception:
            pass
        formula.move_to([6.68 - formula.width / 2, 3.02, 0.0])

        # ---------------- axes, ticks, target ------------------------------
        x_axis = Line([X0 - 0.10, Y0, 0.0], [X0 + W + 0.17, Y0, 0.0], color=AXIS, stroke_width=2.0)
        y_axis = Line([X0, -0.92, 0.0], [X0, 1.66, 0.0], color=AXIS, stroke_width=2.0)
        ticks = VGroup()
        for frac in [0.0, 0.25, 0.5, 0.75, 1.0]:
            x = X0 + W * frac
            ticks.add(Line([x, Y0 - 0.06, 0.0], [x, Y0 + 0.06, 0.0], color=AXIS, stroke_width=2.0))
        for yv in [1.30, -0.70]:
            ticks.add(Line([X0 - 0.06, yv, 0.0], [X0 + 0.06, yv, 0.0], color=AXIS, stroke_width=2.0))

        tick_labels = VGroup()
        for frac, tex in [(0.0, "0"), (0.25, r"\pi/2"), (0.5, r"\pi"), (0.75, r"3\pi/2"), (1.0, r"2\pi")]:
            lab = MathTex(tex, font_size=28, color=MUTED)
            # background-coloured pill keeps the tick label readable where the
            # trace crosses the axis at the jumps (theta = pi, 2pi)
            pill = Rectangle(width=lab.width + 0.16, height=lab.height + 0.10,
                             fill_color=BACKGROUND, fill_opacity=1.0, stroke_width=0.0)
            tick_labels.add(VGroup(pill, lab).move_to([X0 + W * frac, -0.05, 0.0]).set_z_index(9))
        tick_labels.add(MathTex("+1", font_size=28, color=MUTED).move_to([0.12, 1.30, 0.0]))
        tick_labels.add(MathTex("0", font_size=28, color=MUTED).move_to([0.14, Y0, 0.0]))
        tick_labels.add(MathTex("-1", font_size=28, color=MUTED).move_to([0.12, -0.70, 0.0]))
        y_label = MathTex(r"S_N(\theta)", font_size=30, color=MUTED).rotate(PI / 2).move_to([-0.30, 0.62, 0.0])
        theta_label = MathTex(r"\theta", font_size=32, color=MUTED).move_to([6.16, 0.72, 0.0])
        axes = VGroup(x_axis, y_axis, ticks, tick_labels, y_label, theta_label).set_z_index(1)

        ideal = VMobject().set_points_as_corners(
            [
                np.array([X0, Y0 + 1.0, 0.0]),
                np.array([X0 + W / 2, Y0 + 1.0, 0.0]),
                np.array([X0 + W / 2, Y0 - 1.0, 0.0]),
                np.array([X0 + W, Y0 - 1.0, 0.0]),
            ]
        )
        target = DashedVMobject(ideal, num_dashes=28, dashed_ratio=0.5).set_stroke(TARGET, width=2.6, opacity=0.86)
        target.set_z_index(2)

        # ---------------- legend -------------------------------------------
        legend_blue = VGroup(
            Line(LEFT * 0.25, RIGHT * 0.25, color=BLUE, stroke_width=4.2),
            body("partial sum S_N(θ)", size=24, color=TEXT),
        ).arrange(RIGHT, buff=0.14)
        legend_blue.move_to([6.68 - legend_blue.width / 2, 2.13, 0.0])

        legend_dash = VGroup(
            DashedLine(LEFT * 0.25, RIGHT * 0.25, color=TARGET, dash_length=0.10, stroke_width=2.6),
            body("target square wave", size=24, color=TEXT),
        ).arrange(RIGHT, buff=0.14)
        legend_dash.move_to([6.68 - legend_dash.width / 2, 1.83, 0.0])
        legend = VGroup(legend_blue, legend_dash)

        # ---------------- readout: current number of terms -----------------
        def make_readout(n: int):
            label = f"N = {n} term" + ("s" if n > 1 else "")
            obj = body(label, size=34, color=YELLOW, weight="BOLD")
            obj.move_to([X0 + obj.width / 2, 2.46, 0.0])
            return obj

        def make_kline(n: int):
            parts = [body("k = ", size=25, color=MUTED)]
            for j in range(n):
                parts.append(body(str(HARMONICS[j]), size=25, color=COLORS[j], weight="BOLD"))
                if j < n - 1:
                    parts.append(body(",", size=25, color=MUTED))
            grp = VGroup(*parts).arrange(RIGHT, buff=0.075)
            grp.move_to([X0 + grp.width / 2, 2.03, 0.0])
            return grp

        readout = make_readout(1)
        kline = make_kline(1)

        # ---------------- epicycles, trace, cursor -------------------------
        def epicycles():
            n = state["n"]
            t = theta.get_value()
            fade = new_fade.get_value() if n > 1 else 1.0
            centers, tips = chain(t, n)
            grp = VGroup()
            for j in range(n):
                k, r = HARMONICS[j], RADII[j]
                c, tip = centers[j], tips[j]
                f = fade if j == n - 1 else 1.0
                grp.add(Circle(radius=YS * r, color=COLORS[j], stroke_width=2.0, stroke_opacity=0.58 * f).move_to(c))
                grp.add(Line(c, tip, color=COLORS[j], stroke_width=3.4, stroke_opacity=f))
                grp.add(Dot(c, radius=0.05, color=COLORS[j]).set_opacity(f))
            if n == 1:
                tip_dot = tips[-1]
            else:
                # the bright tip sits at the end of the fully drawn vectors and
                # slides out as the newest vector fades in
                tip_dot = tips[-2] + fade * (tips[-1] - tips[-2])
            grp.add(Dot(tip_dot, radius=0.075, color=TEXT))
            return grp.set_z_index(6)

        def trace():
            n = state["n"]
            t = float(theta.get_value())
            if t <= 1e-4:
                return VGroup()
            count = max(2, int(900 * t / (2.0 * np.pi)) + 2)
            pts = [wave_point(float(s), n) for s in np.linspace(0.0, t, count)]
            bright = VMobject().set_points_as_corners(pts).set_stroke(BLUE, width=4.2)
            glow = VMobject().set_points_as_corners(pts).set_stroke(BLUE, width=11.0, opacity=0.13)
            return VGroup(glow, bright).set_z_index(5)

        def cursor():
            """Horizontal guide from the chain tip to the trace head + head dot."""
            n = state["n"]
            t = float(theta.get_value())
            if t <= 1e-3:
                return VGroup()
            _, tips = chain(t, n)
            tip = tips[-1]
            head = wave_point(t, n)
            guide = Line([tip[0], tip[1], 0.0], [head[0], head[1], 0.0], color=MUTED, stroke_width=1.4, stroke_opacity=0.42)
            guide.set_z_index(0.5)      # behind axes labels and the trace
            head_dot = Dot(head, radius=0.062, color=TEXT).set_z_index(7)
            return VGroup(guide, head_dot)

        epi = always_redraw(epicycles)
        curve = always_redraw(trace)
        cur = always_redraw(cursor)

        def make_ghost(n: int):
            ts = np.linspace(0.0, 2.0 * np.pi, 900)
            pts = [wave_point(float(s), n) for s in ts]
            g = VMobject().set_points_as_corners(pts).set_stroke(GHOST, width=2.0, opacity=0.85)
            return g.set_z_index(3)

        # ---------------- harmonic table (bottom right) --------------------
        def make_entry(j: int):
            k = HARMONICS[j]
            if k == 1:
                frac = "4/π"
            else:
                frac = f"4/({k}π)"
            val = f"{RADII[j]:.3f}"
            dot = Dot(radius=0.055, color=COLORS[j])
            kt = body(f"k={k}:", size=22, color=COLORS[j], weight="BOLD")
            rt = body(f" r={frac}≈{val}", size=22, color=TEXT)
            return VGroup(dot, kt, rt).arrange(RIGHT, buff=0.08)

        header_a = body("Harmonics (odd k only):", size=23, color=YELLOW, weight="MEDIUM")
        header_a.move_to([0.42 + header_a.width / 2, -2.72, 0.0])
        header_b = body("r_k = 4/(kπ) ∝ 1/k", size=23, color=TEXT)
        header_b.move_to([0.42 + header_a.width + 0.16 + header_b.width / 2, -2.72, 0.0])
        table_header = VGroup(header_a, header_b)

        # stage order: k=1 (col1 row1), k=3 (col1 row2), k=5 (col1 row3),
        #              k=7 (col2 row1), k=9 (col2 row2)
        row_pos = [(0.42, -3.06), (0.42, -3.33), (0.42, -3.60), (3.64, -3.06), (3.64, -3.33)]
        rows = []
        for j in range(5):
            e = make_entry(j)
            x, y = row_pos[j]
            e.move_to([x + e.width / 2, y, 0.0])
            rows.append(e)

        # ---------------- chain captions (bottom left) ---------------------
        cap_a = body("Each vector k: length r_k, angle kθ", size=23, color=MUTED)
        cap_a.move_to([-6.55 + cap_a.width / 2, -2.66, 0.0])
        cap_b = body("Tip height = sum of r_k sin(kθ) = S_N(θ)", size=23, color=MUTED)
        cap_b.move_to([-6.55 + cap_b.width / 2, -3.04, 0.0])
        cap_c = body("Blue trace: tip height vs θ (vertical projection).", size=23, color=BLUE)
        cap_c.move_to([-6.55 + cap_c.width / 2, -3.44, 0.0])
        captions = VGroup(cap_a, cap_b, cap_c)

        # ---------------- dynamic insight lines ----------------------------
        def line(txt: str, size: float, color: str = MUTED, weight: str = "NORMAL"):
            return body(txt, size=size, color=color, weight=weight)

        def placed(items, ys):
            grp = VGroup()
            for it, y in zip(items, ys):
                it.move_to([CX, y, 0.0])
                grp.add(it)
            return grp

        insights = []
        # stage 1: why only odd harmonics
        insights.append(placed([
            line("Only odd harmonics appear.", 27, TEXT, "MEDIUM"),
            line("s(θ+π) = −s(θ) cancels every even k.", 24),
            line("s(−θ) = −s(θ): only sine terms survive.", 24),
        ], [-1.22, -1.66, -2.08]))
        # stage 2: why amplitudes shrink like 1/k
        b_formula = MathTex(
            r"b_k=\frac{2}{\pi}\int_0^\pi \sin(k\theta)\,d\theta=\frac{4}{k\pi}\quad(k\ \mathrm{odd})",
            font_size=28,
            color=TEXT,
        )
        insights.append(placed([
            line("Amplitudes shrink like 1/k.", 27, TEXT, "MEDIUM"),
            b_formula,
            line("Integrating sin(kθ) gives 1/k; radius r_k = b_k.", 22),
        ], [-1.19, -1.75, -2.27]))
        # stage 3
        insights.append(placed([
            line("More terms: flatter tops, steeper jumps.", 25, TEXT, "MEDIUM"),
            line("But the first peak still overshoots +1.", 24),
            line("At N = 3: peak ≈ 1.188 (+0.188 above +1).", 23),
        ], [-1.22, -1.66, -2.08]))
        # stage 4
        insights.append(placed([
            line("More terms: flatter tops, steeper jumps.", 25, TEXT, "MEDIUM"),
            line("Overshoot persists: it does not shrink to 0.", 23),
            line("At N = 4: peak ≈ 1.184 (+0.184 above +1).", 23),
        ], [-1.22, -1.66, -2.08]))
        # stage 5: honesty about finite N, Gibbs, jumps and the 2D path
        insights.append(placed([
            line("Finite N: close, but not the square wave.", 25, TEXT, "MEDIUM"),
            line("Gibbs overshoot persists: +0.182 above +1.", 23),
            line("At jumps S_N → 0 (the midpoint), never ±1.", 23),
            line("Not the 2D tip path: only the projection converges.", 21),
        ], [-1.18, -1.56, -1.93, -2.29]))

        # ---------------- Gibbs peak annotation (final state) --------------
        peak_dot = Dot([X0 + W / 20.0, Y0 + YS * PEAK5, 0.0], radius=0.065, color=YELLOW).set_z_index(8)
        peak_text = body("peak ≈ 1.182", size=23, color=YELLOW, weight="MEDIUM")
        peak_pill = Rectangle(width=peak_text.width + 0.20, height=peak_text.height + 0.08,
                              fill_color=BACKGROUND, fill_opacity=1.0, stroke_width=0.0)
        peak_label = VGroup(peak_pill, peak_text)
        peak_label.move_to([0.97 + peak_text.width / 2, 1.63, 0.0]).set_z_index(9)

        # ---------------- intro --------------------------------------------
        cur_ins = insights[0]
        self.play(
            FadeIn(heading, shift=0.12 * UP),
            FadeIn(formula, shift=0.08 * UP),
            FadeIn(readout, shift=0.08 * UP),
            FadeIn(kline, shift=0.08 * UP),
            FadeIn(legend, shift=0.08 * UP),
            FadeIn(axes),
            FadeIn(target),
            FadeIn(epi),
            FadeIn(curve),
            FadeIn(cur),
            FadeIn(table_header, shift=0.06 * UP),
            FadeIn(rows[0], shift=0.06 * UP),
            FadeIn(captions, shift=0.06 * UP),
            FadeIn(cur_ins, shift=0.08 * UP),
            run_time=1.1,
        )
        self.wait(0.3)

        # ---------------- five passes: N = 1 .. 5 --------------------------
        for stage in range(5):
            n = stage + 1
            dur = 3.3 if n < 5 else 3.5
            self.play(theta.animate.set_value(2.0 * np.pi), run_time=dur, rate_func=linear)
            if n < 5:
                ghost = make_ghost(n)
                self.add(ghost)          # sits under the bright trace, same shape
                state["n"] = n + 1
                theta.set_value(0.0)     # chain at 2pi == chain at 0
                new_fade.set_value(0.0)
                new_readout = make_readout(n + 1)
                new_kline = make_kline(n + 1)
                nxt = insights[n]
                self.play(
                    new_fade.animate.set_value(1.0),
                    FadeIn(rows[n], shift=0.06 * DOWN),
                    FadeOut(readout, shift=0.04 * DOWN),
                    FadeIn(new_readout, shift=0.04 * UP),
                    FadeOut(kline, shift=0.04 * DOWN),
                    FadeIn(new_kline, shift=0.04 * UP),
                    FadeOut(cur_ins, shift=0.04 * DOWN),
                    FadeIn(nxt, shift=0.04 * UP),
                    run_time=0.6,
                )
                readout, kline, cur_ins = new_readout, new_kline, nxt
            else:
                self.play(FadeIn(peak_dot, scale=0.6), FadeIn(peak_label, shift=0.05 * UP), run_time=0.5)
                self.wait(5.3)

#!/usr/bin/env python3
"""Machine-readable truth record for Task D (computed from the series, not copied)."""
from __future__ import annotations
import json, math, sys
from pathlib import Path

HARMONICS = [1, 3, 5, 7, 9]
N_HARMONICS = len(HARMONICS)
TARGET_AMPLITUDE = 1.0
PERIOD = 2.0 * math.pi


def radius(k: int) -> float:
    return 4.0 / (k * math.pi)


def partial_sum(theta: float, n: int) -> float:
    return sum(radius(HARMONICS[j]) * math.sin(HARMONICS[j] * theta) for j in range(n))


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("trace.json")
    harmonics = []
    for j, k in enumerate(HARMONICS):
        harmonics.append({
            "k": k,
            "radius": radius(k),
            "speed": k,
            "coefficient": radius(k),
            "phase_deg": 0.0,
            "amplitude": radius(k),
            "angular_frequency": k,
            "vertical_component": f"r_{k} * sin({k}*theta)",
            "colour": ["#F4D345", "#5CD0B3", "#83C167", "#B189C6", "#F0AC5F"][j],
            "radius_approx": round(radius(k), 3),
            "fraction": "4/pi" if k == 1 else f"4/({k}*pi)",
        })
    # First local maximum of S_N sits at theta = pi/(2N); S_N is odd and
    # anti-periodic, so this is also the largest overshoot above +1.
    stages = []
    for n in range(1, N_HARMONICS + 1):
        theta_peak = math.pi / (2.0 * n)
        peak = partial_sum(theta_peak, n)
        stages.append({
            "n_terms": n,
            "harmonics": HARMONICS[:n],
            "first_peak_theta_rad": theta_peak,
            "first_peak_value": peak,
            "overshoot_above_plus_one": peak - 1.0,
            "overshoot_percent_of_jump": (peak - 1.0) / 2.0 * 100.0,
            "jump_value_theta_0": partial_sum(0.0, n),
            "jump_value_theta_pi": partial_sum(math.pi, n),
        })
    gibbs_peak = 1.0 + 0.08948987223608363 * 2.0  # 1 + (2/pi) * Si(pi) - 1 ... = 1.178979744...
    trace = {
        "task": "D",
        "title": "A square wave, built from odd harmonics",
        "target": {
            "amplitude": TARGET_AMPLITUDE,
            "period": PERIOD,
            "period_symbol": "2*pi",
            "duty": 0.5,
            "definition": "+1 on (0, pi), -1 on (pi, 2*pi), midpoint 0 at the jumps theta = 0, pi, 2*pi",
            "drawn_as": "white dashed ideal square wave; vertical drop at theta = pi; no jump segment at theta = 0 or 2*pi",
        },
        "harmonics": harmonics,
        "n_harmonics": N_HARMONICS,
        "partial_sum": "(4/pi)*sum_{k odd <= N} sin(k*theta)/k",
        "plot_mode": "vertical_projection_vs_theta",
        "trace_definition": "blue curve = (theta, S_N(theta)) for theta in [0, 2*pi]; S_N(theta) equals the vertical height of the epicycle-chain tip above the shared baseline (tip_y - baseline = r_1 sin(theta) + ... + r_N sin(N theta))",
        "chain_2d_tip_path_drawn": False,
        "chain_2d_tip_path_note": "The chain's raw 2D tip path is NOT drawn or labelled as the square wave. Only the tip's height (vertical projection) is plotted against theta. A thin horizontal guide connects the tip to the trace head at equal height.",
        "stages_drawn": stages,
        "final_stage": stages[-1],
        "gibbs": {
            "observed_peak_at_N5": stages[-1]["first_peak_value"],
            "observed_overshoot_above_plus_one_at_N5": stages[-1]["overshoot_above_plus_one"],
            "overshoot_percent_of_2unit_jump_at_N5": stages[-1]["overshoot_percent_of_jump"],
            "limit_peak": gibbs_peak,
            "limit_overshoot_above_plus_one": gibbs_peak - 1.0,
            "limit_overshoot_percent_of_jump": (gibbs_peak - 1.0) / 2.0 * 100.0,
            "note": "Overshoot above +1 shrinks from 0.273 (N=1) to 0.182 (N=5) but tends to about 0.179, not 0; ripples on the flat top shrink and move toward the jumps.",
        },
        "honesty_notes": [
            "Every drawn curve is a finite partial sum S_N with N in {1,2,3,4,5}; none is the infinite series.",
            "Earlier partial sums S_1..S_4 stay visible as grey ghost curves; the bright blue curve is the current S_N.",
            "At each jump the series converges to the midpoint 0, not +1 or -1.",
            "Only odd k appear: the square wave is odd, so only sines survive; s(theta+pi) = -s(theta) forces even-k coefficients to vanish.",
            "Amplitudes shrink like 1/k: b_k = (2/pi) * integral_0^pi sin(k*theta) dtheta = 4/(k*pi) for odd k; each vector's length equals its coefficient.",
        ],
        "render": {"width": 1920, "height": 1080, "fps": 30, "duration_s": 26.3, "audio": False, "codec": "h264", "pix_fmt": "yuv420p"},
    }
    out.write_text(json.dumps(trace, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[trace] wrote {out} ({N_HARMONICS} harmonics; N=5 peak {stages[-1]['first_peak_value']:.6f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

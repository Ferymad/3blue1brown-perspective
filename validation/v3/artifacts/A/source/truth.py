"""Single source of truth for the mathematics and the held on-screen values.

Both the Manim scene and the truth record (trace.json) import this module, so
every number shown on screen is computed from the same parameters.
"""

from __future__ import annotations

import math

TASK = "A"
TITLE = "Derivative of x^2: a secant becomes the tangent at x = 2"

# Fixed point P = (A, f(A)) and the positive gaps h that are held on screen.
A = 2.0

# Positive, strictly decreasing.  These are the deliberate pauses in the
# animation; between pauses the same formulas are evaluated continuously.
H_VALUES = [2.0, 1.0, 0.5, 0.25, 0.1, 0.01]

# The small-h value held just before the tangent is revealed.
H_SMALL = H_VALUES[-1]


def f(x: float) -> float:
    """The curve y = x^2."""
    return x * x


def slope_from_geometry(a: float, h: float) -> float:
    """Rise over run between P = (a, a^2) and Q = (a+h, (a+h)^2)."""
    return (f(a + h) - f(a)) / h


def slope_from_algebra(a: float, h: float) -> float:
    """The simplified secant slope: 2a + h."""
    return 2.0 * a + h


def secant_slope(a: float, h: float) -> float:
    """Secant slope, computed from the two plotted points (not hard-coded)."""
    return slope_from_geometry(a, h)


def tangent_slope(a: float) -> float:
    """Derivative of x^2 at x = a: 2a."""
    return 2.0 * a


def tangent_intercept(a: float) -> float:
    """Tangent line y = f'(a) x + b through (a, a^2): b = -a^2."""
    return f(a) - tangent_slope(a) * a


def fmt(v: float, places: int = 2) -> str:
    return f"{v:.{places}f}"


def truth_record() -> dict:
    slopes = [secant_slope(A, h) for h in H_VALUES]
    for h, m in zip(H_VALUES, slopes):
        assert math.isclose(m, 2.0 * A + h, rel_tol=0, abs_tol=1e-12)
        assert math.isclose(m, slope_from_algebra(A, h), rel_tol=0, abs_tol=1e-12)
    m_tan = tangent_slope(A)
    b_tan = tangent_intercept(A)
    assert math.isclose(b_tan, -4.0, rel_tol=0, abs_tol=1e-12)
    return {
        "task": TASK,
        "a": 2,
        "function": "f(x) = x^2",
        "h_values": [float(fmt(h)) for h in H_VALUES],
        "slope_values": [float(fmt(m)) for m in slopes],
        "tangent": {"a": 2, "slope": float(fmt(m_tan)), "intercept": float(fmt(b_tan))},
        "general_rule": "d/dx x^2 = 2x",
        "general_rule_at_a": {
            "x": 2,
            "2x": float(fmt(2 * A)),
            "tangent_slope": float(fmt(m_tan)),
            "tangent_equation": "y = 4x - 4",
        },
        "identities": {
            "secant_slope": "(f(2+h) - f(2)) / h = ((2+h)^2 - 4) / h = 4 + h",
            "limit": "as h -> 0, slope = 4 + h -> 4",
            "tangent": "y = f(2) + f'(2)(x - 2) = 4 + 4(x - 2) = 4x - 4",
            "general": "f'(x) = 2x, so at x = 2 the slope is 2x = 4",
        },
        "on_screen_format": {
            "h": "two decimal places, e.g. h = 2.00",
            "slope": "two decimal places, e.g. slope = 6.00",
            "note": "Each held pause displays exactly the h and slope pair listed at the same index.",
        },
        "notes": [
            "h_values are the deliberate held checkpoints, positive and strictly decreasing; the readout also passes through intermediate values while h animates smoothly between checkpoints, computed from the same two points.",
            "The final tangent is drawn with slope 4 and intercept -4, exactly, and is not a finite secant.",
        ],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(truth_record(), indent=2))

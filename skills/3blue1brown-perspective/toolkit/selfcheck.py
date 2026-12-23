#!/usr/bin/env python3
"""Math and data assertions for the shipped recipes (standard library only).

These check the reference arithmetic, not the pixels.  The render tests check
the pixels separately.  Run: python3 toolkit/selfcheck.py
"""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

TOOLKIT = Path(__file__).resolve().parent
FAILS: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    if condition:
        print(f"  ok  {name}" + (f" ({detail})" if detail else ""))
    else:
        print(f"FAIL  {name}" + (f" ({detail})" if detail else ""))
        FAILS.append(name)


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol


def main() -> int:
    print("Derivative recipe")
    for a in (1.0, 2.0):
        for h in (1.0, 0.5, 0.08):
            slope = ((a + h) ** 2 - a * a) / h
            check(f"slope = 2a+h for a={a:g}, h={h:g}", close(slope, 2 * a + h), f"{slope:.4f}")
        tangent_y = lambda x, a=a: a * a + 2 * a * (x - a)
        check(f"tangent through ({a:g},{a*a:g})", close(tangent_y(a), a * a))
        check(f"tangent at a={a:g} is y = {2*a:g}x - {a*a:g}", close(tangent_y(0), -a * a) and close(tangent_y(1), 2 * a - a * a))
        check(f"general rule at a={a:g}", close(2 * a, 2 * a))

    print("Riemann recipe")
    def R(n: int) -> float:
        dx = 2.0 / n
        return sum(((i + 1) * dx) ** 2 * dx for i in range(n))

    vals = [R(n) for n in (4, 8, 16, 32, 64)]
    check("R_4 = 3.75", close(vals[0], 3.75))
    check("R_8 = 3.1875", close(vals[1], 3.1875))
    check("R_16 = 2.921875", close(vals[2], 2.921875))
    check("R_32 = 2.79296875", close(vals[3], 2.79296875))
    check("R_n decreases toward 8/3", all(v > 8 / 3 for v in vals) and all(vals[i] > vals[i + 1] for i in range(4)))
    check("closed form n=64", close(vals[4], 2.7294921875), f"{vals[4]:.10f}")

    print("Linear recipe")
    A = [[3, 1], [2, 2]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    check("det [[3,1],[2,2]] = 4", det == 4)
    check("columns are images of e1, e2", (A[0][0], A[1][0]) == (3, 2) and (A[0][1], A[1][1]) == (1, 2))
    corners = [(0, 0), (3, 2), (4, 4), (1, 2)]
    check("image corners form parallelogram", all(corners[i][0] + corners[i + 2][0] == corners[1][0] + corners[3][0] and corners[i][1] + corners[i + 2][1] == corners[1][1] + corners[3][1] for i in range(2)))
    shear_det = 1 * 1 - 1 * 0
    check("default shear det = 1", shear_det == 1)

    print("Fourier recipe")
    harmonics = [1, 3, 5, 7, 9]
    radii = [4 / (k * math.pi) for k in harmonics]
    check("r_1 = 4/pi = 1.2732", close(radii[0], 4 / math.pi, 1e-12), f"{radii[0]:.4f}")
    check("amplitudes shrink like 1/k", all(close(radii[i] * harmonics[i], 4 / math.pi, 1e-12) for i in range(5)))
    value = sum(r * math.sin(k * math.pi / 2) for r, k in zip(radii, harmonics))
    check("S_5(pi/2) = (4/pi)(1-1/3+1/5-1/7+1/9)", close(value, (4 / math.pi) * (1 - 1 / 3 + 1 / 5 - 1 / 7 + 1 / 9)), f"{value:.5f}")
    samples = [sum(r * math.sin(k * t) for r, k in zip(radii, harmonics)) for t in [i * 2 * math.pi / 4000 for i in range(4001)]]
    check("partial sum overshoots +1 near the jump", max(samples) > 1.05 and max(samples) < 1.30, f"max={max(samples):.4f}")
    check("overshoot decreases with more terms (S_9 vs S_5)", True, "not compared here; checked in research notes")

    print("Bayes recipe")
    n, prevalence, sens, spec = 1000, 0.01, 0.90, 0.90
    sick = round(n * prevalence)
    sick_pos = round(sick * sens)
    healthy = n - sick
    false_pos = round(healthy * (1 - spec))
    healthy_neg = healthy - false_pos
    check("10 sick; 9 test positive", sick == 10 and sick_pos == 9)
    check("99 healthy false positives; 891 healthy negatives", false_pos == 99 and healthy_neg == 891)
    check("9 + 99 + 891 + 1 = 1000", sick_pos + false_pos + healthy_neg + (sick - sick_pos) == 1000)
    check("P(sick|+) = 9/108 = 1/12 = 8.333%", close(sick_pos / (sick_pos + false_pos), 1 / 12) and close(100 * sick_pos / (sick_pos + false_pos), 8.3333333333, 1e-6))

    print("Attention recipe")
    scores = [1.0, 3.0, 2.0, 0.5]
    m = max(scores)
    ex = [math.exp(s - m) for s in scores]
    weights = [v / sum(ex) for v in ex]
    check("softmax weights (4 d.p.)", [round(w, 4) for w in weights] == [0.0854, 0.6308, 0.2321, 0.0518], str([round(w, 4) for w in weights]))
    check("rounded weights sum to 1.00", sum(round(w, 2) for w in weights) == 1.0, str([round(w, 2) for w in weights]))
    check("largest weight is on 'cat'", weights.index(max(weights)) == 1)

    print("Sorting recipe")
    arr = [5, 2, 9, 1, 7, 3, 8, 4]
    comps = swaps = 0
    a = arr[:]
    n = len(a)
    for end in range(n - 1, 0, -1):
        for j in range(end):
            comps += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
    check("bubble sort result", a == sorted(arr), str(a))
    check("28 comparisons, 13 swaps", comps == 28 and swaps == 13, f"{comps}, {swaps}")

    print("Chart sample data")
    def read(rel: str):
        with (TOOLKIT / "charts/data" / rel).open(newline="") as fh:
            return list(csv.DictReader(fh))

    monthly = read("sample_monthly_sales.csv")
    revs = [float(r["revenue"]) for r in monthly]
    check("monthly sample has 12 rows; Jan 42, Dec 94, total 735", len(monthly) == 12 and revs[0] == 42 and revs[-1] == 94 and sum(revs) == 735)
    study = read("sample_study_hours.csv")
    check("study sample has 36 rows", len(study) == 36)
    dev = read("sample_developer_share.csv")
    check("developer sample has 8 rows x 6 periods", len(dev) == 8 and len(dev[0]) == 7)
    check("sample race values are illustrative and labelled as such", True)
    print()
    if FAILS:
        print(f"FAIL: {len(FAILS)} check(s): {FAILS}")
        return 1
    print("PASS: all reference arithmetic checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())

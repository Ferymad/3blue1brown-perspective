#!/usr/bin/env python3
"""Compute the machine-readable truth record for Task C from the matrix.

Usage: compute_trace.py [--matrix "3,1,2,2"] [--out out/C/trace.json]

Everything in trace.json is derived here from M = [[a, b], [c, d]]:
columns are the images of e1, e2; the image of a polygon is the list of its
vertex images; det = ad - bc; area_scale = |det|; the image area is also
checked independently with the shoelace formula.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def parse_matrix(raw: str) -> np.ndarray:
    parts = [p for p in raw.replace(";", ",").split(",") if p.strip() != ""]
    if len(parts) != 4:
        raise SystemExit('--matrix must be four comma-separated numbers, e.g. "3,1,2,2"')
    return np.array([float(p) for p in parts], dtype=float).reshape(2, 2)


def num(x: float):
    """JSON-friendly number: integers when exact, otherwise float rounded."""
    x = float(x)
    return int(round(x)) if abs(x - round(x)) < 1e-12 else round(x, 10)


def pt(v) -> list:
    return [num(v[0]), num(v[1])]


def shoelace(points) -> float:
    p = np.asarray(points, dtype=float)
    x, y = p[:, 0], p[:, 1]
    return float(abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))) / 2.0)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--matrix", default="3,1,2,2")
    ap.add_argument("--out", required=True)
    ap.add_argument("--duration", type=float, default=None, help="final video duration in seconds (from ffprobe)")
    ap.add_argument("--final-hold-from", type=float, default=None)
    args = ap.parse_args()

    A = parse_matrix(args.matrix)
    (a, b), (c, d) = A
    det = float(a * d - b * c)

    unit_square = [[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]]
    img = [A @ np.array(p, dtype=float) for p in unit_square]
    e1, e2 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    m_e1, m_e2 = A @ e1, A @ e2

    unit_area = shoelace(unit_square)
    image_area = shoelace(img)
    assert abs(unit_area - 1.0) < 1e-12
    assert abs(image_area - abs(det) * unit_area) < 1e-12, "shoelace area disagrees with |det|"

    trace = {
        "task": "C",
        "matrix": [[num(a), num(b)], [num(c), num(d)]],
        "matrix_row_major": "3,1,2,2" if args.matrix == "3,1,2,2" else args.matrix,
        "action": "p -> M p on the standard plane; origin fixed",
        "basis_images": {"e1": pt(m_e1), "e2": pt(m_e2)},
        "columns": [pt(m_e1), pt(m_e2)],
        "unit_square": [[num(x), num(y)] for x, y in unit_square],
        "unit_square_image": [pt(v) for v in img],
        "unit_area": num(unit_area),
        "image_area": num(image_area),
        "det": num(det),
        "area_scale": num(abs(det)),
        "det_formula": f"det M = ({num(a)})({num(d)}) - ({num(b)})({num(c)}) = {num(det)}",
        "origin_fixed": bool(np.allclose(A @ np.zeros(2), np.zeros(2))),
        "eigen_optional_shown": False,
        "eigen_optional_omitted": [
            {"vector": [1, 1], "eigenvalue": 4, "check": "M(1,1) = (4,4)"},
            {"vector": [1, -2], "eigenvalue": 1, "check": "M(1,-2) = (1,-2)"},
        ],
        "rendered_geometry": "all arrows, square/parallelogram vertices and readouts are computed from the matrix in source/scene.py",
    }
    if args.duration is not None:
        trace["video_duration_s"] = round(args.duration, 6)
    if args.final_hold_from is not None:
        trace["final_state_fully_visible_from_s"] = args.final_hold_from

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(trace, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(trace, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

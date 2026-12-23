#!/usr/bin/env python3
"""Write trace.json (the machine-readable truth record) from truth.py."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import truth


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    record = truth.truth_record()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"[trace] wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

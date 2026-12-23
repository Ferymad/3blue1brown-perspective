#!/usr/bin/env python3
"""Report which parts of the optional visual toolkit are usable here.

Standard library only so that it can diagnose a missing or broken venv.
Exit 0 when the core (venv, Manim CE, Matplotlib, ffmpeg) is usable;
--strict additionally requires LaTeX for MathTex scenes.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

TOOLKIT_DIR = Path(__file__).resolve().parent


def home() -> Path:
    return Path(os.environ.get("THREEB1B_TOOLKIT_HOME", "~/.cache/3b1b-toolkit")).expanduser().resolve()


def venv_python() -> Path:
    override = os.environ.get("THREEB1B_PYTHON")
    return Path(override).expanduser().resolve() if override else home() / "venv" / "bin" / "python"


def tex_dirs() -> list[Path]:
    root = Path(os.environ.get("THREEB1B_TINYTEX_HOME", home() / "TinyTeX")).expanduser()
    found = [p for p in sorted(root.glob("bin/*")) if p.is_dir()]
    return found


def env_with_tex() -> dict[str, str]:
    env = os.environ.copy()
    for d in tex_dirs():
        env["PATH"] = str(d) + os.pathsep + env.get("PATH", "")
    return env


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="fail unless LaTeX is also available")
    args = ap.parse_args()

    checks: list[dict] = []
    env = env_with_tex()

    def add(name: str, ok: bool, detail: str, required: bool = True, group: str = "core") -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail, "required": required, "group": group})

    py = venv_python()
    add("toolkit venv", py.is_file(), str(py), group="core")
    versions: dict[str, str] = {}
    if py.is_file():
        probe = (
            "import importlib.metadata as m, json\n"
            "out={}\n"
            "for p in ['manim','matplotlib','numpy','scipy','pillow','pycairo','manimpango']:\n"
            "    try: out[p]=m.version(p)\n"
            "    except Exception: out[p]=None\n"
            "print(json.dumps(out))\n"
        )
        proc = subprocess.run([str(py), "-c", probe], text=True, capture_output=True, env=env)
        if proc.returncode == 0:
            versions = json.loads(proc.stdout)
        for pkg in ["manim", "matplotlib", "numpy", "scipy", "pillow", "pycairo", "manimpango"]:
            add(pkg, bool(versions.get(pkg)), str(versions.get(pkg) or "not installed"), group="python")
        # Import test catches ABI / shared-library failures that metadata cannot.
        imp = subprocess.run(
            [str(py), "-c", "import manim, matplotlib; print(manim.__version__, matplotlib.__version__)"],
            text=True, capture_output=True, env=env,
        )
        add("import manim + matplotlib", imp.returncode == 0, (imp.stdout or imp.stderr).strip().splitlines()[-1] if (imp.stdout or imp.stderr).strip() else "", group="python")
    else:
        for pkg in ["manim", "matplotlib", "numpy", "scipy", "pillow", "pycairo", "manimpango"]:
            add(pkg, False, "toolkit venv missing", group="python")

    for tool, pkg in [("ffmpeg", "ffmpeg"), ("ffprobe", "ffmpeg")]:
        p = shutil.which(tool, path=env.get("PATH"))
        detail = p or "not on PATH"
        if p:
            ver = subprocess.run([p, "-version"], text=True, capture_output=True)
            if ver.stdout:
                detail = ver.stdout.splitlines()[0] + f" ({p})"
        add(tool, bool(p), detail, group="ffmpeg")

    pdflatex = shutil.which("pdflatex", path=env.get("PATH"))
    dvisvgm = shutil.which("dvisvgm", path=env.get("PATH"))
    add("pdflatex", bool(pdflatex), pdflatex or "not on PATH", required=args.strict, group="latex")
    add("dvisvgm", bool(dvisvgm), dvisvgm or "not on PATH", required=args.strict, group="latex")
    tex_ok = bool(pdflatex and dvisvgm)
    add("MathTex scenes available", tex_ok, "yes" if tex_ok else "no: charts and the hello scene still render; run setup.sh for LaTeX", required=args.strict, group="latex")

    # A quick compile is the only proof that the TeX package set is complete.
    if tex_ok and py.is_file():
        probe = (
            "from manim import MathTex, tempconfig\n"
            "import tempfile\n"
            "with tempconfig({'media_dir': tempfile.mkdtemp(prefix='3b1b-texcheck-')}):\n"
            "    m = MathTex(r'\\frac{1}{2}+\\sqrt{x}')\n"
            "    print('tex_ok', round(m.width, 2))\n"
        )
        proc = subprocess.run([str(py), "-c", probe], text=True, capture_output=True, env=env, cwd=str(TOOLKIT_DIR))
        add("MathTex compile probe", proc.returncode == 0, (proc.stdout.strip() or proc.stderr.strip().splitlines()[-1] if (proc.stdout or proc.stderr).strip() else ""), required=args.strict, group="latex")

    core_ok = all(c["ok"] for c in checks if c["required"])
    result = {"ok": core_ok, "strict": args.strict, "toolkit_home": str(home()), "versions": versions, "checks": checks}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"3b1b visual toolkit doctor  (home: {home()})")
        last_group = None
        for c in checks:
            if c["group"] != last_group:
                print(f"\n[{c['group']}]")
                last_group = c["group"]
            mark = "OK  " if c["ok"] else ("FAIL" if c["required"] else "WARN")
            print(f"  {mark}  {c['name']}: {c['detail']}")
        print("\n" + ("PASS" if core_ok else "FAIL") + (" (strict, including LaTeX)" if args.strict else " (core; LaTeX checked above)"))
        if not core_ok:
            print("Run: bash " + str(TOOLKIT_DIR / "setup.sh"))
    return 0 if core_ok else 1


if __name__ == "__main__":
    sys.exit(main())


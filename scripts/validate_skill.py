#!/usr/bin/env python3
"""Validate the portable 3blue1brown-perspective Agent Skill repository.

Stdlib only. Run from anywhere:

    python scripts/validate_skill.py

Exits non-zero if a required file is missing, frontmatter is invalid, a relative
Markdown link is broken, a required structural count does not match, or public
documentation contains CJK characters or internal paths.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "3blue1brown-perspective"
SKILL = SKILL_DIR / "SKILL.md"
README = ROOT / "README.md"

CJK = re.compile(r"[\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uffef]")
INTERNAL_MARKERS = [
    "/Users/",
    "/home/",
    "file://",
    "internal/",
    "research-runs/",
]
BANNED_TERMS = re.compile(r"\b(?:huashu|nuwa)\b", re.I)
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def parse_frontmatter(text: str):
    m = FRONTMATTER.match(text)
    if not m:
        return None, "missing YAML frontmatter"
    data: dict[str, str] = {}
    stack: list[tuple[int, str]] = []
    for raw in m.group(1).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        line = raw.strip()
        if ":" not in line:
            return None, f"invalid frontmatter line: {line!r}"
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip()
        while stack and indent <= stack[-1][0]:
            stack.pop()
        if indent == 0:
            data[key] = value.strip('"').strip("'")
        elif stack and stack[-1][1] == "metadata":
            data[f"metadata.{key}"] = value.strip('"').strip("'")
        else:
            # Unknown nested block: keep the raw key for informational purposes.
            data[f"nested.{key}"] = value.strip('"').strip("'")
        if value == "" and indent == 0:
            stack.append((indent, key))
        elif stack and indent <= stack[-1][0]:
            pass
    return data, None


def public_text_files() -> list[Path]:
    files: list[Path] = []
    for name in ["README.md", "DEEP_MAP.md", "GRANT_SANDERSON_DEEP_MAP.md", "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "CITATION.cff"]:
        p = ROOT / name
        if p.exists():
            files.append(p)
    for base in ["skills", "validation", ".github", "examples"]:
        d = ROOT / base
        if d.exists():
            for p in sorted(d.rglob("*")):
                if p.is_file() and p.suffix.lower() in {".md", ".yml", ".yaml", ".txt", ".json", ".py", ".sh", ".cff", ".csv"}:
                    files.append(p)
    return files


def check_links(files: list[Path], errors: list[str]) -> int:
    count = 0
    for f in files:
        if f.suffix.lower() != ".md":
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        for m in MD_LINK.finditer(text):
            target = m.group(1).strip().strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target = unquote(target.split("#", 1)[0])
            if not target:
                continue
            count += 1
            resolved = (f.parent / target).resolve()
            if not resolved.exists():
                fail(errors, f"{f.relative_to(ROOT)}: broken relative link -> {target}")
    return count


def main() -> int:
    errors: list[str] = []
    checks: list[str] = []

    # 1. Required layout
    required = [
        README,
        ROOT / "LICENSE",
        ROOT / "CONTRIBUTING.md",
        ROOT / "CHANGELOG.md",
        SKILL,
        SKILL_DIR / "FIDELITY.md",
        SKILL_DIR / "references" / "casebook.md",
        SKILL_DIR / "references" / "voice.md",
        SKILL_DIR / "references" / "catalog.md",
        ROOT / "validation" / "KEY.md",
        ROOT / "validation" / "scores" / "holdout-judge.md",
        ROOT / "validation" / "scores" / "style-judge.md",
        ROOT / "validation" / "scores" / "boundary-judge.md",
        ROOT / "validation" / "scores" / "task-judge.md",
    ]
    for n in ["00-prior.md", "01-writings.md", "02-conversations.md", "03-expression-dna.md", "04-external-views.md", "05-decisions.md", "06-timeline.md", "07-catalog.md", "08-supplement-v1.1.md", "holdout.md"]:
        required.append(SKILL_DIR / "references" / "research" / n)
    for n in ["explain.md", "craft.md", "animation-design.md", "toolkit.md", "teaching-voice.md", "research/09-craft-and-toolkit.md"]:
        required.append(SKILL_DIR / "references" / n)
    required.append(SKILL_DIR / "CRAFT-FIDELITY.md")
    toolkit = SKILL_DIR / "toolkit"
    for n in ["README.md", "setup.sh", "requirements.txt", "doctor.py", "render.py", "verify_render.py", "selfcheck.py", "style/storyboard-template.md"]:
        required.append(toolkit / n)
    for n in ["derivative.py", "riemann.py", "linear_transform.py", "fourier.py", "bayes.py", "attention.py", "sorting.py", "hello.py"]:
        required.append(toolkit / "scenes" / n)
    for n in ["chart.py", "animated_bar.py", "animated_bars.py", "theme.py"]:
        required.append(toolkit / "charts" / n)
    for n in ["sample_monthly_sales.csv", "sample_developer_share.csv", "sample_study_hours.csv"]:
        required.append(toolkit / "charts" / "data" / n)
    required.append(ROOT / "examples" / "README.md")
    required.append(ROOT / "scripts" / "test_toolkit.sh")
    for n in ["README.md", "PROTOCOL.md", "scores.json", "KEY.json"]:
        required.append(ROOT / "validation" / "v3" / n)
    for n in ["A", "B", "C", "D"]:
        required.append(ROOT / "validation" / "v3" / "artifacts" / n / "artifact.mp4")
        required.append(ROOT / "validation" / "v3" / "artifacts" / n / "contact-16.jpg")
    for n in ["explanation-J1-1.md", "explanation-J1-2.md", "explanation-J1-3.md", "explanation-J2-1.md", "explanation-J2-2.md", "explanation-J2-3.md", "visual-J1-1.md", "visual-J1-2.md", "visual-J2-1.md", "visual-J2-2.md"]:
        required.append(ROOT / "validation" / "v3" / "judges" / n)
    for p in required:
        if not p.exists():
            fail(errors, f"missing required file: {p.relative_to(ROOT)}")
    if not errors:
        checks.append(f"required files present ({len(required)})")

    # 2. Frontmatter
    skill_text = SKILL.read_text(encoding="utf-8")
    fm, err = parse_frontmatter(skill_text)
    if err:
        fail(errors, f"SKILL.md: {err}")
    else:
        assert fm is not None
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if name != SKILL_DIR.name:
            fail(errors, f"frontmatter name {name!r} does not match folder {SKILL_DIR.name!r}")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name or ""):
            fail(errors, f"frontmatter name is not lowercase-hyphenated: {name!r}")
        if not desc or len(desc) > 1024:
            fail(errors, f"description must be 1..1024 chars (got {len(desc)})")
        if "license" not in fm and "license" not in " ".join(fm.keys()):
            fail(errors, "frontmatter missing license")
        if fm.get("metadata.version") != "1.2.0":
            fail(errors, f"frontmatter metadata.version must be 1.2.0 (got {fm.get('metadata.version')!r})")
        checks.append(f"frontmatter valid (name={name}, description={len(desc)} chars, license={fm.get('license', '?')})")

    # 3. Size / progressive disclosure
    lines = skill_text.splitlines()
    if len(lines) > 350:
        fail(errors, f"SKILL.md is {len(lines)} lines; keep the entry point at or under 350")
    else:
        checks.append(f"SKILL.md compact ({len(lines)} lines)")

    # 3b. v1.2 craft references and runnable toolkit static checks.
    new_refs = {
        "references/explain.md": ["diagnose", "visual spine", "practice"],
        "references/craft.md": ["visual spine", "How I animate", "Not publicly documented"],
        "references/animation-design.md": ["Storyboard", "Visual honesty", "Silent by default"],
        "references/toolkit.md": ["setup.sh", "verify_render.py", "animated_bars.py"],
        "references/teaching-voice.md": ["scripted", "Unscripted"],
        "references/research/09-craft-and-toolkit.md": ["Documented", "Observed", "Inference"],
        "CRAFT-FIDELITY.md": ["Explanation", "Visual", "82.83"],
    }
    for rel, needles in new_refs.items():
        p = SKILL_DIR / rel
        if p.exists():
            text = p.read_text(encoding="utf-8")
            missing = [n for n in needles if n.lower() not in text.lower()]
            if missing:
                fail(errors, f"{rel}: missing expected content markers {missing}")
    checks.append(f"v1.2 references present ({len(new_refs)})")

    py_files = sorted(toolkit.rglob("*.py"))
    compile_errors = []
    for p in py_files:
        try:
            compile(p.read_text(encoding="utf-8"), str(p), "exec")
        except SyntaxError as exc:
            compile_errors.append(f"{p.relative_to(ROOT)}: {exc}")
    if compile_errors:
        for e in compile_errors:
            fail(errors, f"toolkit syntax error: {e}")
    else:
        checks.append(f"toolkit Python compiles ({len(py_files)} files)")
    req = (toolkit / "requirements.txt").read_text(encoding="utf-8")
    for pin in ["manim==0.19.0", "matplotlib==3.10.8"]:
        if pin not in req:
            fail(errors, f"toolkit requirements missing pin {pin}")
    setup_text = (toolkit / "setup.sh").read_text(encoding="utf-8")
    for marker in ["TinyTeX", "uv venv", "tlmgr install dvisvgm"]:
        if marker not in setup_text:
            fail(errors, f"toolkit setup.sh missing expected step: {marker}")
    checks.append("toolkit pins and setup steps present")

    # 3c. v1.2 craft results must match the public run record.
    import json as _json
    craft_text = (SKILL_DIR / "CRAFT-FIDELITY.md").read_text(encoding="utf-8")
    for needle in ["96.22", "91.19", "93.69", "PARTIAL", "PASS"]:
        if needle not in craft_text:
            fail(errors, f"CRAFT-FIDELITY.md missing result marker {needle!r}")
    scores_path = ROOT / "validation" / "v3" / "scores.json"
    if scores_path.exists():
        scores = _json.loads(scores_path.read_text(encoding="utf-8"))
        exp = scores.get("explanation", {})
        vis = scores.get("visual_craft", {})
        if round(exp.get("candidate_mean", 0), 2) != 96.22 or round(exp.get("bare_mean", 0), 2) != 91.19 or exp.get("verdict") != "PARTIAL":
            fail(errors, "scores.json explanation record does not match CRAFT-FIDELITY (96.22 vs 91.19, PARTIAL)")
        if round(vis.get("overall_mean", 0), 2) != 93.69 or vis.get("verdict") != "PASS":
            fail(errors, "scores.json visual record does not match CRAFT-FIDELITY (93.69, PASS)")
        if scores.get("overall") != "PARTIAL":
            fail(errors, "scores.json overall verdict must be PARTIAL (PASS requires both suites)")
    checks.append("craft results consistent across CRAFT-FIDELITY.md and validation/v3/scores.json")

    # 4. Structure of SKILL.md
    def section(title_fragment: str) -> str:
        m = re.search(r"^## .*" + re.escape(title_fragment) + r".*$", skill_text, re.M)
        if not m:
            return ""
        start = m.end()
        nxt = re.search(r"^## ", skill_text[start:], re.M)
        return skill_text[start : start + nxt.start()] if nxt else skill_text[start:]

    moves = section("How I actually work")
    models = section("How I see the world")
    n_moves = len(re.findall(r"^### \d+\.", moves, re.M))
    n_models = len(re.findall(r"^### ", models, re.M))
    if n_moves != 8:
        fail(errors, f"expected 8 moves, found {n_moves}")
    if n_models != 7:
        fail(errors, f"expected 7 mental models, found {n_models}")
    checks.append(f"structure: {n_moves} moves, {n_models} mental models")

    # 5. Casebook count and index alignment
    casebook = (SKILL_DIR / "references" / "casebook.md").read_text(encoding="utf-8")
    cards = re.findall(r"^## (C\d{2})\b", casebook, re.M)
    idx_block = skill_text[skill_text.find("## Case index") :]
    idx_codes = re.findall(r"^\| (C\d{2}) \|", idx_block, re.M)
    if len(cards) != 39:
        fail(errors, f"expected 39 case cards, found {len(cards)}")
    if cards != idx_codes:
        fail(errors, f"case index mismatch: cardbook={cards[:3]}... index={idx_codes[:3]}... (counts {len(cards)} vs {len(idx_codes)})")
    if not errors:
        checks.append(f"casebook: {len(cards)} cards; index matches")

    # 6. Evidence hygiene on public text files
    files = public_text_files()
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        bad = CJK.findall(text)
        if bad:
            fail(errors, f"{f.relative_to(ROOT)}: contains {len(bad)} CJK/fullwidth characters (first: U+{ord(bad[0]):04X})")
        for marker in INTERNAL_MARKERS:
            if marker in text:
                fail(errors, f"{f.relative_to(ROOT)}: contains internal marker {marker!r}")
        banned = BANNED_TERMS.findall(text)
        if banned:
            fail(errors, f"{f.relative_to(ROOT)}: contains banned legacy term(s): {sorted(set(b.lower() for b in banned))}")
    if not errors:
        checks.append(f"text hygiene: {len(files)} public files have no CJK/fullwidth characters and no internal paths")

    # 7. Relative links
    n_links = check_links(files, errors)
    if not errors:
        checks.append(f"relative links: {n_links} checked, all resolve")

    # 8. Sensible evidence totals
    fidelity = (SKILL_DIR / "FIDELITY.md").read_text(encoding="utf-8")
    m = re.search(r"\*\*Total:\s*(\d+(?:\.\d+)?)/100", fidelity)
    if not m:
        fail(errors, "FIDELITY.md missing a '**Total: X/100' scorecard headline")
    else:
        checks.append(f"fidelity scorecard present ({m.group(1)}/100)")

    if errors:
        print("VALIDATION FAILED")
        for e in errors:
            print("  -", e)
        return 1
    print("VALIDATION PASSED")
    for c in checks:
        print("  -", c)
    return 0


if __name__ == "__main__":
    sys.exit(main())

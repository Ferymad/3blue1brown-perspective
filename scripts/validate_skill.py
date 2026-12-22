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
]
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
    for base in ["skills", "validation", ".github"]:
        d = ROOT / base
        if d.exists():
            for p in sorted(d.rglob("*")):
                if p.is_file() and p.suffix.lower() in {".md", ".yml", ".yaml", ".txt", ".json"}:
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
        checks.append(f"frontmatter valid (name={name}, description={len(desc)} chars, license={fm.get('license', '?')})")

    # 3. Size / progressive disclosure
    lines = skill_text.splitlines()
    if len(lines) > 500:
        fail(errors, f"SKILL.md is {len(lines)} lines; keep the entry point under 500")
    else:
        checks.append(f"SKILL.md compact ({len(lines)} lines)")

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

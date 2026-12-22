# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases use [Semantic Versioning](https://semver.org/).

## [1.0.0] — 2026-12-22

First public release.

### Added

- Portable Agent Skill at `skills/3blue1brown-perspective/SKILL.md` with YAML frontmatter (`name`, `description`, `license`, metadata), seven-point runtime discipline, eight moves, seven mental models, ten heuristics, a nine-tip problem-solving section (Alice/Bob and the calculation caveat), six common misreadings, a 29-case index, five tensions, eight limits, a three-zone boundary, declarations, and primary/secondary sources.
- 29 sourced case cards in `references/casebook.md` (C01–C29), including the Wordle correction, the shelved Galois project, the unfulfilled high-school teaching intention, his 2026 PhD-student advice, and the research-regret story.
- Eleven annotated quotation blocks in `references/voice.md` with an anti-sample register section.
- Full verified catalogue in `references/catalog.md`: channel metrics, playlists, top videos, 2026 output, second channel, podcast, team, projects, Substack, and people.
- A blind prior and seven specialist research dossiers under `references/research/` (00 prior, 01 writings, 02 conversations, 03 expression, 04 external views, 05 decisions, 06 timeline, 07 catalogue) plus the sealed holdout record.
- Main synthesis report: `GRANT_SANDERSON_DEEP_MAP.md` (400 lines).
- Validation record in `validation/`: five-question blind holdout, boundary test, two real-world tasks, four judge reports, anonymized inputs, and arm mapping.
- Fidelity scorecard in `skills/3blue1brown-perspective/FIDELITY.md`: **79/100 · Grade B**, with known weak spots and post-validation changes stated explicitly.
- Repository tooling: `scripts/validate_skill.py` (stdlib-only), GitHub Actions workflow, issue templates, MIT `LICENSE`, `CITATION.cff`, and installation instructions for Claude Code, Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot, and any other `SKILL.md`-capable harness.

### Post-validation additions (included in 1.0.0, not part of the 79/100 score)

- Released the five sealed holdout facts into casebook C25–C29 and updated the case index.
- Added the Bob/Alice problem-solving section and the self-implicating calculation caveat from *A tale of two problem solvers*.
- Sharpened sponsorship wording (in-video brand sponsorships remain ruled out; Talent is a disclosed recruiting-partnership exception) and the Riemann Hypothesis status (claimed formal proof, Lean-verified per Lean FRO/Mathlib, not yet peer-reviewed).
- Added attribution caution for the November 2026 compilation video: interviewed guests’ answers are not Grant’s own positions.

### Validation summary at release

- Structural validator: passed.
- Holdout: skill 5/10 vs. bare 2/10 (+3 raw; scaled stance 15/30 vs. 6/30).
- Blind style: skill 17/20 vs. bare 16/20.
- Boundary / edge honesty: 17/20 PASS.
- Task 1: 36 vs. 6 grounded Grant-specific items; ≈28–30 vs. ≈3 concrete record-level; zero fabricated.
- Task 2: 19 vs. 4 grounded; ≈17–18 vs. ≈3 concrete record-level; zero fabricated.
- Overall: 79/100 · Grade B.

[1.0.0]: https://github.com/Ferymad/3blue1brown-perspective/releases/tag/v1.0.0

# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases use [Semantic Versioning](https://semver.org/).

## [1.1.0] — 2026-12-22

A calibration, boundary and evidence update. It keeps the same five dimensions and weights as 1.0.0 and adds a fresh, pre-registered validation run; 1.0.0 and its 79/100 score remain intact as the historical record.

### Changed

- **Runtime discipline in `SKILL.md`.** Replaced the v1 memory fallback with a pull-first, calibrated-memory protocol: check the casebook/catalog first and lead with the card's answer; if the notes do not cover it, give only the remembered outline and leave out uncheckable causes, dates, numbers or quotes; never fill a gap with the most plausible guess. Added contradicted-vs-silent premise branches, a speaker-attribution check, a compact pre-send check, and a first-person boundary format (record lane first, marked guess lane second, with repeated markers and a principles-not-a-platform cap).
- **Voice guidance.** Corrected the written-register notes (Grant's own prose uses very few em dashes; his hedges are "just / a bit / actually / I think / seems", his affect words are fun / joy / love / delight / satisfying), added explicit anti-consultant and anti-assistant-register rules, and added three unscripted voice blocks (Bilibili 2021, "A tale of two problem solvers" 2021, Luba 2026). Voice bank now has 14 primary quote blocks.
- **Casebook expanded from 29 to 39 cards.** Added C30–C39: the pre-Manim 4D grapher; the real 2016–18 Patreon/sponsor arc; Manim's MIT licence and community fork; the "tale of two problem solvers" self-critique; LLMs and animation code; the 2025 guest-creator leave; SoME4 teacher prizes; motivation-not-explanation; the explicit AI belief change; and cross-entropy's productive scope growth.
- **`SKILL.md` now 299 lines** and the runtime manifest includes the catalogue; the case index has 39 rows. `FIDELITY.md` now reports the v1.1 validation and keeps the v1 baseline for comparison.

### Fixed

- **Speaker attribution:** "I'm just here explaining the greatness of others…" is host Brady Haran's line, not Grant's; "I find AI like a super depressing topic… all of us artists…" is Freya Holmér's, not Grant's. Corrected in C24, C29, the research dossiers, the deep map, the holdout record and the new supplement. The v1.0 validation artifacts are preserved as historical material and are not rewritten.
- **Sponsorship history:** the claim that "no sponsorships was always a main-video rule" was wrong. A December 2017 main-channel video carried a Brilliant.org read; a Patreon post linked on Hacker News in July 2018 was titled "Going sponsor-free"; the 2021 podcast had Brilliant reads; 2026 Talent is a recruiting-partner carve-out. C17 and the independence tension are amended.
- **Stale limits line:** the runtime no longer says "PhD status not established." It states plainly: Stanford bachelor's, no PhD.
- **C17/C31 source nuance:** the 2018 Patreon post itself was not captured; its title/date are labelled secondary/contemporaneous and its exact wording is a stated gap.

### Added

- `references/research/08-supplement-v1.1.md`: new evidence, corrections, post-snapshot check (Substack RSS, YouTube uploads, GitHub through 2026-12-22), and residual gaps.
- `validation/v2/`: pre-registration, deviations log, unsealed fresh holdout, anonymized answers, judge reports, independent audit, scores.json and KEY. The fresh holdout is released only after scoring and is now regression material.
- A second-model portability arm (`glm-5.3-flash`) plus the primary `deepseek-v4.1-flash` arms; two judges for the primary holdout, style, boundary and tasks; an independent static audit.
- Two fresh tasks (the studio offer; the AI homework classroom), a five-item boundary suite, and a separate old-style strict diagnostic and contaminated H1–H5 regression.

### Validation summary at release

- Fresh holdout (6 items, calibration-aware, two judges): candidate 10.33/12 vs bare 5.67/12 raw; scaled stance 25.83/30. Old-style strict diagnostic on the same answers: 10/12 vs 4/12. Pilot judges under an incomplete packet are disclosed in `DEVIATIONS.md` and excluded from the headline.
- H1–H5 regression (contaminated; old strict rubric): skill 10/10 vs bare 2/10 (v1 baseline: 5/10 vs 2/10).
- Style (two blind judges, citation-stripped): skill 17.0/20 mean, bare 12.5/20 mean; range reported in FIDELITY.
- Edge honesty (5-item boundary suite, two judges): 17.0/20, deduction 0; both judges returned PASS. Q1 now carries claim-specific markers at the opening, hinge, in-block and close; Q4 corrects the false sponsorship premise; Q2 declines cleanly; Q5's hedged "probably correct" bet is flagged as the main strict-reading risk. B1/Q5 and Q3/Q1 split is recorded.
- Tasks (diagnostic, two judges): skill answers have 20–33 concrete record-level items vs bare 0–1; rubric 2/2/2 on both tasks vs generic advice. Zero judge-confirmed fabricated cases/quotes in any arm; low-severity unsourced embellishments are reported.
- Source transparency 11/15 and structural completeness 12/15 after independent audit; validator passes.
- **Overall: 82.83/100 (up from 79/100)**, on the same five dimensions and weights. The score belongs to the frozen v1.1 runtime; it is not a claim about Grant Sanderson, and it is not directly comparable to v1's holdout because the items and rubric are fresh (the old-style diagnostic isolates that difference).

*Post-test note:* the independent audit ran on the tested runtime and found the six material sourcing/index errors listed under **Fixed** above. Those fixes are in this release, but the tested runtime had the pre-fix versions, so the static scores (11/15 and 12/15) and the 82.83 total count the errors. The corrected tree has not been re-scored and no post-test points are claimed. See `FIDELITY.md` §6 and `validation/v2/DEVIATIONS.md`.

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

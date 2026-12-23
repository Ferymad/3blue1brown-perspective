# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases use [Semantic Versioning](https://semver.org/).

## [1.2.0] — 2026-12-23

The explanation-and-craft release. It adds a teaching workflow, production research and a runnable visual toolkit on top of the v1.1 perspective skill. The old five-dimension 82.83/100 score is kept unchanged as history for the frozen v1.1 runtime; v1.2 has a separate Explanation & Visual Craft validation and does not combine the two.

### Added — explanation and craft

- **`references/explain.md`**: a working explanation method — diagnose the learner and goal, choose a concrete entry point, find one visual spine, build in beats, do and check the mathematics, make the learner predict and solve a transfer problem, calibrate proof vs. motivation, decide whether an artifact earns its place, and finish with a self-check. Includes a length contract (60-second, default, deep, retry), handling for false premises, misleading visuals, level mismatch, protocol-dependent puzzles and "I don't get it", plus three fully worked outlines (circle area, binary search, confidence intervals).
- **`references/craft.md`** and **`references/research/09-craft-and-toolkit.md`**: a source-grounded account of Grant's pipeline — ambient research and mulling, learning beyond the video, the visual spine before the script, writing as bottleneck, the Sublime + Terminus + `checkpoint_paste()` live coding loop, ManimGL vs. Manim CE and the 2026 wgpu rewrite, LaTeX/MathText, 4K/30 config, Final Cut, music and team credits, public corrections, and the precise boundaries of AI use. Documented, observed, inferred and unknown are separated; claims carry URLs, dates, timestamps and confidence.
- **`references/teaching-voice.md`**: a separate teaching register with verified scripted passages (openings, definitions mid-stream, "maybe you noticed" bridges, predictions, admitted simplifications, self-implicating qualifications, endings) and unscripted teaching advice; `voice.md` now points to it. The 14 existing quote blocks remain.
- **`references/animation-design.md`**: storyboard-first design, visual-honesty checklist, house style and palette roles, typography/margins, motion/camera/pacing rules, silent-by-default policy, chart rules, accessibility and the render → verify → inspect → report loop. The style is labelled as our evidence-informed house style, not a recovered private guide.
- **`references/toolkit.md`** and **`toolkit/README.md`**: documented stack vs. our equivalent, install, commands, recipe index, chart formats, verification, fallbacks and limits.
- **`toolkit/`**: isolated `setup.sh` (uv Python 3.12 venv + pinned TinyTeX v2026.12.04 with dvisvgm, no sudo), `doctor.py` (with a real MathTex compile probe), `render.py` (explicit 30 fps, MP4 copy, verification, contact sheet), `verify_render.py`, `selfcheck.py`, shared palette/style, storyboard template, and:
  - eight Manim CE scenes: `derivative` (parameter `THREEB1B_DERIV_A`), `riemann`, `linear` (`THREEB1B_MATRIX`), `fourier`, `bayes`, `attention`, `sorting` (`THREEB1B_SORT_DATA`), `hello` (no-LaTeX smoke test);
  - five static chart kinds in `charts/chart.py`: line, annotated, bar, scatter, histogram;
  - `charts/animated_bar.py` (ranked race / snapshot grow-in) and `charts/animated_bars.py` (ordered vertical bars with zero baseline, value labels, highlight/callout, total chip);
  - sample illustrative CSVs, and `scripts/test_toolkit.sh` for the local smoke path.
- **`examples/`**: 7 math/CS clips, 2 animated data clips and 4 static charts rendered at 1920×1080, with contact sheets, ffprobe verification files and `examples/regenerate.sh`. All videos are silent H.264/yuv420p at 30 fps.
- **`CRAFT-FIDELITY.md`** and **`validation/v3/`**: the separate Explanation & Visual Craft validation — design, amendments, prompts, anonymized packets, fresh candidate/bare answers, judge reports, artifacts, dense frame sheets, key and public record.

### Changed

- **`SKILL.md` now 316 lines, version 1.2.0.** Added a first-screen route table (explain / visual / record-advice-boundary / craft-stack), teaching-mode rules, the no-artifact-no-claim rule, and primary sources for craft. The record-first rules, boundary format, 8 moves, 7 models, heuristics, 39-card index, tensions and limits are preserved.
- Description updated so the skill is discoverable for "explain a hard concept in Grant/3Blue1Brown teaching style" and for 3Blue1Brown-style animations, charts and visual explanations, in addition to the original perspective/voice triggers.
- `voice.md` now points to the separate teaching register; the length rule defers to `explain.md` in teaching mode.
- Tooling: `scripts/validate_skill.py` now checks v1.2 references, toolkit layout, Python compilation, version and pins, renders/examples, and stricter public hygiene; `CITATION.cff` updated to 1.2.0.

### Fixed (post-v1.1 research corrections; old 82.83 record not re-scored)

- **"Souped-up version of Google" attribution.** The phrase is the Dwarkesh host's line in the captured 2026 transcript, not Grant's; the earlier trade-press attribution in casebook C34 and `research/02-conversations.md` was wrong. C34 now uses Grant's actual first-person wording from Numberphile 2026 ("Basically treat it as a better version of Google") and separates research/infrastructure uses from hand-coded animation. The correction is disclosed here and in `CRAFT-FIDELITY.md`.
- **ManimGL renderer status.** Current 3b1b/manim master (pinned `fafa083`, 2026-09-09) uses a wgpu renderer; PyPI `manimgl 1.7.2` is the older moderngl/PyOpenGL release. `craft.md` and `research/09` now carry the version qualifier. Grant's 2024 "OpenGL" remarks are kept as dated evidence, and the 2026 backend refactor is described as moving away from OpenGL, not as an OpenGL implementation.
- **Public hygiene:** removed broken/stray paths and ensured no CJK, internal paths or private legacy terms appear in the public tree.

### Validation summary at release

**Results.** Explanation (7 prompts; candidate vs bare; two blind judges, deepseek-v4.1-flash and glm-5.3-flash): candidate **96.22/100** vs bare **91.19**, gap **+5.03**, candidate won **5/7** items, **0 material gates** in 32 score rows → **PARTIAL** under the pre-registered rule (mean ≥80, gates 0 and wins ≥5 met; the +6.0 margin was missed by 0.97). Visual Craft (four rendered artifacts, two blind judges): **93.69/100**, all four valid, zero truth gates, lowest artifact 89.0 → **PASS**. Overall: **PARTIAL**; no combined numeric score. Candidate strengths: concrete entry, correcting the false premise and misleading heatmap, calibration, active learning (E2, E3, E5, E6, E7). Failures/weak spots: E4 candidate made a real minor arithmetic slip in an invented aside (≈(66.5, 0.245) vs (66.59, 0.335); C=18/25 from both judges, gate none) and lost to bare on E4; E1 was essentially a tie slightly favouring bare; V-D was dense/low-contrast and had a `k ≤ N` vs "N terms" notation slip; V-C lacked numeric tick labels. One adjudication trigger (bare E2 raw difference 10.0) was not adjudicated in the compressed run; it does not change the candidate mean or verdict. Full protocol, amendments, answers, packets, judge reports, artifacts, frames, key and limits: `validation/v3/`, `CRAFT-FIDELITY.md`.

The v1.1 record above/below is unchanged. The v1.2 run is not a multi-model generalisation study, not a learning-gain experiment, and not an independent lab; its limitations and amendments are stated in `CRAFT-FIDELITY.md` and `validation/v3/`.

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

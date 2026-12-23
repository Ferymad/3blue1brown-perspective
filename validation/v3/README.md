# v1.2 Explanation & Visual Craft validation — public record

This folder is the public evidence for the separate craft validation of `3blue1brown-perspective` v1.2. The full scorecard and interpretation are in [`CRAFT-FIDELITY.md`](../../skills/3blue1brown-perspective/CRAFT-FIDELITY.md). The old perspective scorecard ([`FIDELITY.md`](../../skills/3blue1brown-perspective/FIDELITY.md), 82.83/100) and `validation/v2/` are unchanged; no number here is combined with 82.83.

## Results at a glance

| Suite | Candidate | Comparison | Verdict |
|---|---:|---|---|
| Explanation (7 prompts; E7 two turns) | **96.22 / 100** (J1 97.06, J2 95.38) | Bare model **91.19** (J1 92.50, J2 89.88); gap **+5.03**; candidate won 5/7 items; 0 material gates in 32 scores | **PARTIAL** — cleared M≥80, G=0 and wins≥5; missed pre-registered +6 gap by 0.97 |
| Visual Craft (4 artifacts) | **93.69 / 100** (J1: 96.5, 96.0, 95.0, 91.0; J2: 96.0, 97.0, 91.0, 87.0) | No bare arm; all four valid, 0 truth gates; lowest artifact 89.0 | **PASS** — V≥80, all ≥75, min≥65, clean math audit |
| Overall (pre-registered) | — | PASS requires both suites | **PARTIAL**; no combined numeric score |

Per-item explanation means (candidate vs bare): E1 93.50 vs 93.75 (bare); E2 99.50 vs 90.00 (candidate); E3 98.75 vs 90.25 (candidate); E4 91.25 vs 95.50 (bare); E5 99.00 vs 88.00 (candidate); E6 95.50 vs 88.00 (candidate); E7 96.13 vs 92.00 (candidate). Full scores, judge means and item table are in [`scores.json`](scores.json).

Visual means: V-A derivative 96.25; V-B bike-share bars 96.50; V-C matrix 93.00; V-D Fourier 89.00.

## Read in this order

- [`PROTOCOL.md`](PROTOCOL.md) — the pre-registered design, rubric weights, PASS/PARTIAL/FAIL rules and the pre-run amendments (four tasks instead of five; compressed run; builder is experimenter; prompt-level isolation; no third adjudicator).
- [`scores.json`](scores.json) — machine-readable results; [`scores-explanation.json`](scores-explanation.json) and [`scores-visual.json`](scores-visual.json) have the per-judge details.
- [`KEY.json`](KEY.json) — after-unblinding mapping from anonymous IDs (X01–X14) to arm and item.
- [`answers/`](answers/) — the 14 original explanation answers (candidate and bare; E7 has Turn 1 and Turn 2 in one file).
- [`packets/`](packets/) — anonymized explanation packets sent to judges and the visual packets (task briefs + image paths in this archive).
- [`judges/`](judges/) — six explanation reports (J1-1..3 deepseek; J2-1..3 GLM) and four visual reports (J1-1..2 deepseek; J2-1..2 GLM). Each has per-dimension scores and evidence notes.
- [`artifacts/`](artifacts/) — A–D: final `artifact.mp4`, builder README, trace, clean verification JSON, evaluator 16-frame contact sheet, four full-resolution key frames, source code, and root `math-audit.json`.
- [`evidence/craft-claims-report.md`](evidence/craft-claims-report.md) — the public claim report from the sealed local craft research run (24 snapshots, 27 active supported claims; raw captures not redistributed).

## What the run did

- **Frozen before answers:** 2026-12-23T00:22:19Z, 84 files under the runtime/prompt scope; frozen `SKILL.md` SHA-256 `fe335336f12a5a5c2cc74e527c615a21201193b13aa87d51a91e172206cd770b`. Answerers read only the frozen copy (candidate) or only the prompt (bare).
- **Explanation:** 7 prompts × 2 arms, fresh subagents, same model (deepseek-v4.1-flash), no tools/web. Answers randomized and split into three packets; each scored independently by J1 (deepseek) and J2 (GLM) against the pre-registered 100-point rubric with the hard correctness gate. 0 material gates. E7 turns scored separately.
- **Visual:** fresh candidate-only builders for A–D; root ran independent ffprobe/verification and truth audits; two blind visual judges (deepseek and GLM) scored 16-frame sheets plus four full-resolution key frames using the 100-point visual rubric. 0 truth gates; 4/4 valid.
- **Checks:** all four videos H.264/yuv420p, 1920×1080, 30 fps, silent, correct durations: A 22.000 s / 660 frames; B 18.000 s / 540; C 17.167 s / 515; D 26.300 s / 789. Root math audit clean. Gallery regeneration (`examples/regenerate.sh`) and toolkit smoke test (`scripts/test_toolkit.sh`) passed.

## Key findings and failures

- **Candidate strengths:** concrete entry points, correcting the false eigenvector premise, qualifying the attention heatmap, active-learning prompts and transfer problems (largest gains on E2, E5, E6, E7), strong calibration.
- **Candidate failures/weak spots:** E4 candidate contained a real minor arithmetic slip in an invented aside — reported ≈(66.5, 0.245) for a weighted sum whose exact value is (66.59, 0.335) — both judges docked correctness to 18/25, gate none. Bare E4 was stronger (95.50 vs 91.25). E1 was effectively a tie and slightly favoured bare (93.75 vs 93.50); neither gave the learner a real task. Candidate E3/E4 were long and dense. The +6 gap was missed by 0.97, so the pre-registered explanation verdict is **PARTIAL**, not PASS.
- **One adjudication trigger unresolved:** bare E2 (X03) raw scores differed by exactly 10 (J1 95, J2 85; J2 flagged the aside "900 out of 1,000 right / 90% accuracy" with C=17, gate none). No third adjudicator was run in the compressed session. It does not affect the candidate mean, and even the lowest non-gated raw (83) leaves the gap below 6; the verdict is robust unless a material gate were declared, which neither judge did. Disclosed as a deviation.
- **Visual weaknesses:** V-D was correct and unusually honest but dense, with dim ghost traces/small captions and a notation slip (`k odd, k ≤ N` while N is the number of terms; explicit k-lists and drawn terms are correct). V-C missed numeric tick labels on the grid axes and had a dense right card. V-B's annotations arrive late after the bars; V-A's right panel is dense. None was a truth failure.
- **No material gates** in 32 explanation score rows or four artifacts. Non-material errors existed and are reported.

## Amendments, deviations and honest limits

Read [`PROTOCOL.md`](PROTOCOL.md) §2–4 and `CRAFT-FIDELITY.md` §7 in full. In brief:

1. The original pre-registered design was a 4–6 hour, 28–32 session independent-lab run with five visual tasks. The actual run was compressed into one session; Task E (BFS) was omitted pre-answer; no optional arms, no v1.1 diagnostic, no clean-machine benchmark, no third adjudicator.
2. Root was both builder and experimenter, saw the briefs while building, and the toolkit covers the animation domains. The visual suite tests skill-guided adaptation and reliable rendering, not invention on a held-out domain.
3. Isolation was prompt-level only (shared filesystem/catalog); no leakage was observed.
4. Visual judges did not play the videos in real time; pacing/motion were inferred from 16-frame ordered sheets and key frames.
5. Only one answering/builder model (deepseek-v4.1-flash) was run; judges included GLM. Not a multi-model generalisation or learning-gain study.
6. After answers finished, root added toolkit `selfcheck.py`, `scripts/test_toolkit.sh`, gallery/docs and this record. These are tests/documentation; the frozen runtime was unchanged. `diff -rq` shows only `selfcheck.py` (plus Python caches) between frozen and current skill.
7. v1.1 82.83 is untouched and not comparable; v1.2 also corrects a v1.1 sourcing attribution ("souped-up version of Google" is the Dwarkesh host's line, not Grant's) and ManimGL renderer details; these corrections are disclosed, not folded into the old score.

Raw captures, the full original 865-line pre-registration, the frozen runtime copy and local working logs remain in the local working archive and are not redistributed. This folder is the sanitized public record.

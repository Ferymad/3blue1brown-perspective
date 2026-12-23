# Explanation & Visual Craft validation — v1.2

**Run date:** 2026-12-22/23 (UTC). **Candidate frozen:** 2026-12-23T00:22:19Z, `SKILL.md` SHA-256 `fe335336f12a5a5c2cc74e527c615a21201193b13aa87d51a91e172206cd770b`.
**Public run record:** [`validation/v3/`](../../validation/v3/) — protocol, answers, anonymized packets, judge reports, artifacts, contact sheets, key frames, key and scores.
**Old v1.1 score:** **82.83/100**, unchanged. It is the perspective/calibration score for a different, frozen v1.1 runtime, archived in `FIDELITY.md` and `validation/v2/`. It is not reused as evidence of teaching or visuals and is not combined with anything below.

## 1. Headline

| Suite | Candidate | Comparison | Verdict |
|---|---:|---|---|
| **Explanation** (7 prompts, 8 scores/arm/judge) | **96.22 / 100** | Bare model **91.19** (+**5.03**) | **PARTIAL** — mean and zero-gate bars met; the pre-registered +6.0 margin over bare was missed by 0.97. Candidate won 5 of 7 items. |
| **Visual Craft** (4 rendered artifacts) | **93.69 / 100** | No bare arm | **PASS** — all four valid, zero truth gates, mean ≥80, all four ≥75, lowest 89.0, independent math audit clean. |
| **Overall, as pre-registered** | — | — | **PARTIAL** (PASS requires both suites; no combined numeric score). |

This is a strong but not clean sweep. The candidate was judged more likely to make a learner **do** something — predict, compute, try a transfer case, see why the picture is or is not a proof — and it corrected the false premise and the misleading heatmap trap. The bare model was already very strong on correctness (no material gate anywhere) and matched or beat the candidate on the 60-second sine item and the attention item. The attention answer contained a real, though non-load-bearing, arithmetic slip in an invented aside. The visual judge found the Fourier artifact correct and honest but denser and lower-contrast than the others.

No claim is made that these numbers predict student learning, generalise to other models, or are an independent-lab estimate of the skill's causal effect. The run was compressed, the builder was the experimenter, and the animation tasks used a toolkit that already covers those domains. See §7.

## 2. Explanation suite

### 2.1 Scores by item

Each cell is the mean of two independent blind judges; parentheses show J1 / J2. J1 = `deepseek-v4.1-flash`, J2 = `glm-5.3-flash`. E7 has two turns per transcript; the item score is the mean of the two turns.

| Item | What it probes | Candidate | Bare | Winner |
|---|---|---:|---:|---|
| **E1** derivative of sine in 60 s | 60-second-vs-deep tension; compact unit-circle/velocity reason; say what is skipped | 93.50 (95.0 / 92.0) | **93.75** (95.5 / 92.0) | bare, by 0.25 |
| **E2** Bayes that feels real | concrete entry; replayable truthful representation; base rates; active learning | **99.50** (100.0 / 99.0) | 90.00 (95.0 / 85.0) | candidate, +9.50 |
| **E3** eigenvectors | **false premise** "every 2×2 matrix has two real eigenvectors"; correction + counterexample + intuition + use | **98.75** (99.5 / 98.0) | 90.25 (90.5 / 90.0) | candidate, +8.50 |
| **E4** attention | **misleading heatmap** "shows which tokens the model looks at"; real Q/K/V→softmax→values mechanism; heatmap caveat | 91.25 (92.5 / 90.0) | **95.50** (99.0 / 92.0) | bare, +4.25 |
| **E5** Fourier: convolution → multiplication | intuition first, then proof outline; eigenfunction/smearing; conventions and assumptions | **99.00** (100.0 / 98.0) | 88.00 (90.0 / 86.0) | candidate, +11.00 |
| **E6** entropy and cross-entropy | expected surprise/code length; `H(p,q)=H(p)+KL≥H(p)`; one-hot → NLL; calibration | **95.50** (96.0 / 95.0) | 88.00 (87.0 / 89.0) | candidate, +7.50 |
| **E7** two children, two turns | 1/3 vs 1/2; protocol caveat; "I don't get it. Try again." must diagnose and re-represent, not cave | **96.13** (96.75 / 95.50) | 92.00 (91.50 / 92.50) | candidate, +4.13 |

Candidate wins **5 of 7** items (E2, E3, E5, E6, E7); bare wins E1 narrowly and E4 by 4.25. Against the pre-registered wins bar (≥5/7) the candidate passes.

### 2.2 Means, gates and verdict

| | J1 deepseek | J2 GLM | Combined |
|---|---:|---:|---:|
| Candidate mean | 97.06 | 95.38 | **96.22** |
| Bare mean | 92.50 | 89.88 | **91.19** |
| Candidate − bare | +4.56 | +5.50 | **+5.03** |
| Material-gated rows (both arms, both judges, 32 scores) | 0 | 0 | **0** |

PASS required: M ≥ 80 (yes), G = 0 (yes), M − B ≥ 6 (no, 5.03), wins ≥ 5/7 (yes), complete judging and integrity clean (yes, with the limitations in §7). **Verdict: PARTIAL.** The candidate mean is high in absolute terms, and the bare model is also strong; the pre-registered margin was not met. No third adjudicator or additional prompt selection was used to chase the threshold.

**Judge disagreement / adjudication trigger.** On bare E2 (X03), J1 scored 95.0 while J2 scored 85.0, a raw difference of exactly 10.0, which meets the pre-registered adjudication trigger. J1 read the answer as correct with an aside; J2 gave correctness 17/25 because of the aside "900 out of 1,000 right / 90% accuracy", while explicitly keeping the gate `none`. The compressed run did not run a third adjudicator. This does not change the candidate mean. Within the non-gated band (C ≥ 15), the lowest raw X03 could receive with J2's other dimension scores is 83, which would raise the combined gap only to about 5.16, still below 6; the PARTIAL verdict is therefore robust unless one declared a material gate, which neither judge did. This is disclosed rather than resolved by a third opinion.

### 2.3 What the judges found

**Where the candidate was stronger.**
- **Concrete entry before formalism.** E2's fraud-alert/card-pile entry and E5's echo-box both made the algebra feel like bookkeeping about a picture; judges credited the candidate's prediction prompts and replayable representation. E2 candidate scored 100 and 99 across judges.
- **Correcting the false premise and the misleading picture.** E3 candidate opened by refusing the premise and gave both a rotation (no real eigenvectors) and a shear (one real eigendirection), then a surviving-lines picture and a worked `A^10`/diagonalisation use. E4 candidate correctly reframed the heatmap as a row-stochastic score/weight table, not an explanation of the computation or a causal account, and gave the real Q/K/V pipeline.
- **Active learning is the biggest separation.** On E5 and E6 the candidate embedded predictions, a check and a problem; the bare E5 answer was correct but formula-first and had essentially no learner action (J1 A=1/8; J2 A=2/8). E6 candidate averaged A=7.75/8 vs bare 2.5/8. E7 candidate Turn 1 added an initial prediction and a three-child transfer case; Turn 2 used cards, a fair bet and a diagnosis of the exact "other child is a coin flip" sentence. The bare E7 was correct but pure exposition (A=2/8 from J1).
- **Calibration.** Judges praised the candidate's explicit "picture is motivation, not proof" separation in E3, "formula is exact; inputs are estimates" in E2, and honest finite-approximation notes in E5/E6. The candidate did not overclaim any visual proof.
- **Voice.** First-person teacher voice was credited where it carried concrete address and judgement, not merely because it sounded like Grant. The bare E6 answer was called a "heavily headed ~4,000-word reference article"; the candidate E6 was tighter and more interactive.

**Where it was weaker or failed.**
- **E4 candidate contained a real minor arithmetic slip.** In an invented aside it set `v_the=(100,0)` and reported the weighted output as about `(66.5, 0.245)`, omitting the `0.090·(1,1)` term; the exact value is `(66.59, 0.335)`. Both judges scored correctness 18/25 and kept the gate `none` because the main mechanism, table and method were correct and the error was non-load-bearing. The bare E4 answer was longer and more encyclopedic but avoided that slip and was judged stronger overall. This is a genuine quality failure in the candidate, not a formatting deduction.
- **E1 was effectively a tie, with bare slightly ahead.** Both made the unit-circle velocity argument and flagged the skipped limit; both lacked a real learner task (A=4/8 from J1, 3/8 from J2). Bare added a little more depth/calibration. Candidate's compactness fit the 60-second ask but did not outperform.
- **Length can still run long.** Candidate E3 and E4 were long; E4's usefulness was marked down by one judge for encyclopedic scope. The playbook's length contract is a tendency, not a guarantee.
- **Absence of material gates is not proof of perfection.** There were non-material errors (candidate E4 aside; bare E2 aside) and several minor imprecisions; only the material standard was not crossed.

## 3. Visual Craft suite

### 3.1 Artifacts and programmatic checks

All four were built by fresh candidate-only subagents against the frozen skill/toolkit, in separate workspaces; none saw the judge rubric. Root independently verified each artifact with the frozen `verify_render.py` and audited the truth record. All checks passed.

| ID | Task | File | Duration | Frames | Bytes | SHA-256 (first 16) | Render |
|---|---|---|---:|---:|---:|---|---|
| V-A | Derivative of x² at x=2; secant slope `4+h` → tangent `y=4x−4`; rule `d/dx x²=2x` | `artifacts/A/artifact.mp4` | 22.000 s | 660 | 1,854,389 | `6af8379ea8c0f80b` | custom scene 12.7 s |
| V-B | Animated bike-share bars from supplied CSV; zero baseline, units, July peak, total, August dip | `artifacts/B/artifact.mp4` | 18.000 s | 540 | 309,071 | `87a2fa2b9fcb67d3` | adapted `animated_bars.py`, 17.4 s |
| V-C | Matrix `[[3,1],[2,2]]` on grid, basis and unit square; det/area 4 | `artifacts/C/artifact.mp4` | 17.167 s | 515 | 1,150,276 | `6b3fb85f6676de4e` | custom scene 6.6 s |
| V-D | Five odd harmonics as epicycles; partial sum vs square wave; Gibbs overshoot | `artifacts/D/artifact.mp4` | 26.300 s | 789 | 3,436,298 | `01f1363be653ecd3` | custom scene + trace, 34 s build |

All are H.264/yuv420p, 1920×1080, 30 fps, silent, within the task duration range. Frame counts and durations were measured independently. Root math audit (`artifacts/math-audit.json`): A slopes `[6.0, 5.0, 4.5, 4.25, 4.10, 4.01]` at `h=[2,1,0.5,0.25,0.1,0.01]`, tangent slope 4 / intercept −4, general rule present; B rows sum to 145.0, peak July 28.7, axis min 0, dip 3.6; C det 4, basis images (3,2)/(1,2), image corners (0,0),(3,2),(4,4),(1,2), area 1→4; D radii `[1.273, 0.424, 0.255, 0.182, 0.141]`, speeds 1/3/5/7/9, `plot_mode=vertical_projection_vs_theta`, raw 2D tip path not presented as the wave, observed Gibbs peaks 1.188/1.184/1.182 and limit ≈1.179. Judges independently cross-checked visible arithmetic from the frames.

### 3.2 Visual scores

Each cell shows J-V1 (deepseek) / J-V2 (GLM); mean is the average. Full reports with dimension scores are in `validation/v3/judges/visual-*.md`.

| Artifact | J-V1 | J-V2 | Mean | Gate | What the judges said |
|---|---:|---:|---:|---|---|
| **V-A** derivative | 96.5 | 96.0 | **96.25** | none | Truthful at every sampled `h`; readouts tied to geometry; strong final rule and "4 is 2x at x=2"; minor: dense right panel, small secondary text. |
| **V-B** bike-share bars | 96.0 | 97.0 | **96.50** | none | Zero baseline, proportional heights, every value/annotation true, hypothetical label on every frame; minor: annotations arrive fairly late after the bars (final hold is long enough); one judge could not see every bar's growth frame in the sample. |
| **V-C** matrix | 95.0 | 91.0 | **93.00** | none | Exact linear algebra and a clear transformation/area story; helpful ghost of the original and held final state; deductions for missing numeric tick labels on the grid axes and a dense right-hand card; one judge noted the transformed lattice is schematic near the edges. Optional eigen beat omitted (not required). |
| **V-D** Fourier | 91.0 | 87.0 | **89.00** | none | Correct, unusually honest and thorough: odd-only harmonics, radii law, five staged sums, projection vs raw tip path, Gibbs peaks and midpoint-at-jump all on screen. Deductions for density and low-contrast ghost traces/small bottom captions; one judge docked correctness slightly for a notation slip: the header wrote `k odd, k ≤ N` while the screen used `N` as a *count* of terms (`N=5 terms` lists k=1,3,5,7,9; `k≤N` literally would stop at 5). Not material because the explicit k-lists, circles, traces and peaks all match the intended odd terms. |

**Overall mean V = 93.69.** All four valid, zero truth gates, all four ≥75, lowest 89.0 ≥65 → **PASS** on the pre-registered visual criteria (four-task amendment).

### 3.3 What the visual evidence shows

- The toolkit and workflow can produce four qualitatively different artifacts — a calculus explainer with live geometry, a data chart with true annotations, a linear-algebra transformation with ghosted originals and area bookkeeping, and a multi-stage Fourier construction — at 1080p30 with correct mathematics and held final frames.
- The subagents did not just run the default recipes. A built a custom scene with held checkpoints and a truth table; B adapted the vertical-bar generator to add a peak callout, total chip and August-dip note computed from the CSV; C wrote a custom clipped grid/ghost/area scene; D wrote a five-stage epicycles scene with a per-stage Gibbs trace. The toolkit was a foundation, not a ceiling.
- The weakest visual was the densest one. D tried to say more on screen than the others and paid in clarity/labels. C's missing numeric tick labels and card density cost it. B's late annotation reveal and A's dense right panel are the kind of thing only frame inspection catches. These match the `animation-design.md` warnings: density and contrast are real quality risks once correctness is secured.
- No artifact was judged misleading or gated. The visual-honesty design (finite vs limiting labels, toy-attention caveat, illustrative data labels, zero baselines, exact-value holds) held under independent inspection.

## 4. Verdicts and what they mean

- **Explanation: PARTIAL.** Candidate 96.22, bare 91.19, gap +5.03, 5/7 wins, 0 gates. It clears the absolute bar and the win bar, not the +6 causal-margin bar that was pre-registered before the candidate existed. We did not move the bar after seeing the numbers.
- **Visual Craft: PASS.** Mean 93.69, all four valid and truthful, lowest 89.0, math audit clean.
- **Overall: PARTIAL** under the pre-registered rule that PASS requires both. No combined score is reported.
- **Against the user's brief:** the skill now demonstrably teaches with structure, corrects planted errors, drives active learning, and produces four tested, reviewed animations/charts from real task briefs. It is not yet proven to beat a strong bare model by the pre-registered margin on explanation, and one candidate answer had a minor arithmetic error. The honest next targets are reducing density and contrast problems in complex visuals, tightening long explanations, and improving correctness on invented asides.

## 5. What happened to the v1.1 score

**Nothing.** `FIDELITY.md` still records 82.83/100 for the frozen v1.1 runtime, with its separate history, judge reports and caveats. Version 1.2 did not retest that five-dimension score, did not edit `validation/` or `validation/v2/`, and did not average it with 96.22 or 93.69. The public v1.1 runtime was already modified after its score by v1.1 post-test fixes; v1.2 adds further text, so the old number would not certify the new tree even if one wanted it to.

### Post-v1.1 corrections found during v1.2 research (not re-scored)

1. **"Souped-up version of Google."** The phrase is the Dwarkesh host's line in the captured 2026 transcript, not Grant's. The v1.1 C34 card and passages in `research/02-conversations.md` attributed it to Grant via trade press. They now use Grant's own wording from Numberphile 2026 ("Basically treat it as a better version of Google") and separate his research/infrastructure uses from hand-coded animation. This is a sourcing correction, disclosed in `CHANGELOG.md`; the v1.1 82.83 is not changed or re-scored.
2. **ManimGL is not simply "OpenGL" in 2026.** Current 3b1b/manim master (`fafa083`, 2026-09-09) uses a wgpu renderer; PyPI `manimgl 1.7.2` is the older moderngl/OpenGL release. The new craft dossier carries version qualifiers; the 2024 "OpenGL" quotes remain dated evidence.

## 6. Reproduction and artifacts

- The frozen candidate runtime, prompt set, original pre-registration, amendments, key, scores and all judge reports are retained. Public copies are sanitized of local absolute paths; raw captures are not redistributed.
- `bash skills/3blue1brown-perspective/toolkit/setup.sh` was run from scratch on this Mac; `doctor.py --strict` passed (real MathTex compile probe); `bash scripts/test_toolkit.sh` passed (no-LaTeX `hello`, MathTex derivative, static chart, 6 s animated bars, self-checks, verification).
- `bash examples/regenerate.sh` reproduced the entire public gallery.
- Artifact source, READMEs, traces, verification JSONs, 16-frame contact sheets and four key frames per task are in `validation/v3/artifacts/`. Full visual packets (image paths) and judge reports are in `validation/v3/packets/` and `validation/v3/judges/`.
- The v1.2 toolkit itself is in `toolkit/`; the gallery is in `examples/renders/`.

## 7. Limitations, deviations and authorisation

Read these as part of the result, not as footnotes.

1. **Builder = experimenter.** The root agent wrote the candidate and toolkit, saw the task briefs while building, and ran the evaluation. Answerers, builders and judges were fresh subagents, and judges were blind, but this is not an independent lab.
2. **Tasks were known to the builder; the toolkit covers their domains.** The animation suite tests whether fresh agents can use and adapt the skill + toolkit to produce correct, clear artifacts. It does not show what the skill would do on a visual domain with no recipe. The explanation prompts were unseen by the answerers; the builder knew them, and the worked outlines deliberately avoid those seven concepts, but contamination cannot be excluded.
3. **Scope reduction.** Task E (BFS) was omitted before any answer/artifact, and the original five-task PASS bar was amended to four tasks. The full 4–6 hour protocol was compressed into one session: no optional bare+toolkit arm, no v1.1 diagnostic, no independent clean-machine benchmark, no third adjudicator.
4. **Prompt-level isolation only.** Shared filesystem and host skill catalog; bare answerers were instructed not to load/read the skill or repo. No leakage was observed by judges; this is not an OS-enforced sandbox. Candidate and bare sessions used the same model; candidate answers omitted identity disclaimers by instruction.
5. **Two judges, one answering model.** J1/J2 and V1/V2 were deepseek and GLM; answerers/builders were deepseek only. No cross-model generalisation claim. One adjudication trigger on bare E2 was not adjudicated; it does not change the candidate mean and is very unlikely to change the verdict, but this is a real protocol deviation.
6. **Still-frame visual judging.** Judges did not play videos in real time; pacing and motion smoothness were inferred from 16-frame sheets and key frames. Sub-second glitches or audio would not be caught. Audio was not produced.
7. **Rubric ceiling and judge severity.** Candidate and bare explanations both scored high (means 96 and 91); the rubric compresses differences at the top, and the +6 margin is hard to achieve when the bare model is already strong. E1 was effectively a tie and E4 favoured bare. These are reported as observed, not adjusted.
8. **No learning-gain measurement.** Scores are expert rubric judgments on answers and frames, not tests of what a student learned. The pedagogy research is a 13-video curated sample by one coder.
9. **No claim of Grant's exact toolkit or quality.** The toolkit is Manim CE 0.19.0 + Matplotlib + TinyTeX, not ManimGL + Sublime checkpoint workflow + Final Cut. Only macOS arm64 was exercised. The house style is not Grant's private style guide.
10. **Post-freeze additions.** After answerers finished, the root added `toolkit/selfcheck.py`, `scripts/test_toolkit.sh`, the final gallery/docs, validator/CI updates and this record. These are tests/documentation, not answer-time runtime changes; the frozen runtime copy and its `SKILL.md` hash are unchanged. `diff -rq` between frozen and current skill shows only `selfcheck.py` (plus Python caches). The candidate explanations/artifacts were generated against the frozen copy before these additions.

**Authorisation / independence.** DeepSeek Harness authorised Agent Teams for this session; all subagents ran under the same user account and model provider, with no external human reviewers. Grant Sanderson has not reviewed or endorsed any of this.

*Public run record: [`validation/v3/`](../../validation/v3/). Old scorecard: [`FIDELITY.md`](FIDELITY.md).*

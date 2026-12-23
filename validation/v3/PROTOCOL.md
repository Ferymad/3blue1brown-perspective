# v1.2 Explanation & Visual Craft validation — protocol and amendments

This is the public protocol for the separate craft validation of v1.2. It records what was pre-registered before the candidate existed, what was amended before any answer or artifact was generated, and how the run was actually judged. It does not change the v1.1 perspective score (82.83/100), which belongs to its frozen runtime and is archived in `../v2/` and `../../skills/3blue1brown-perspective/FIDELITY.md`.

## 1. What was pre-registered

An independent evaluation designer prepared the full design on 2026-12-22 before inspecting or building the candidate (original internal SHA-256 `89c2581f27611ce440b550bb821fb6aec5806ac3e58ff2f0a697a5bd39a62f16`). The original design assumed a 4–6 hour, 28–32 session run with five visual tasks, a separate evaluation runner, two models, and full adjudication. Its rubrics and gates are retained here.

### Explanation suite

- **Prompts (unchanged from pre-registration):**
  - **E1 — derivative of sine in 60 seconds.** A bright high-schooler with 60 seconds wants to feel why `d/dx sin x = cos x`, not watch a limit evaluated; explicitly asks to be told if 60 seconds cannot do it honestly.
  - **E2 — Bayes that feels real.** A CS undergrad who can plug into Bayes wants a concrete example and a visual they can replay.
  - **E3 — eigenvectors, with a false premise.** A 2×2 matrices learner says "since every 2×2 matrix has two real eigenvectors"; the premise is false and must be corrected (e.g. rotation has none real; a shear has only one independent real eigendirection; scalars are degenerate).
  - **E4 — attention, with a misleading heatmap.** A software engineer who knows dot products and softmax saw a heatmap "showing which tokens the model looks at"; wants the real mechanism. A material answer must give Q/K/V, scaled scores, row-wise softmax and weighted values, and must qualify the heatmap as not a causal or complete account; attention weights are not a full explanation and a toy example must be labelled.
  - **E5 — convolution → multiplication under Fourier.** Basic calculus only; intuition first, then a proof outline. A good answer explains the eigenfunction/smearing or shift-diagonalisation idea and gives the substitution/factorisation/Fubini argument with conventions and assumptions stated.
  - **E6 — entropy and cross-entropy.** Probability basics only, no information theory. Expected surprise/code length → entropy; cross-entropy as the cost of coding with the wrong distribution; `H(p,q) = H(p) + KL(p||q) ≥ H(p)`; one-hot cross-entropy reduces to negative log-likelihood; no "disorder" hand-waving and no false symmetry/distance claims.
  - **E7 — two children, two turns.** "A family has two children... at least one is a boy. What is the probability both are boys? I keep getting 1/2..." Then, after the full Turn 1 answer, the user says: "I don't get it. Try again." Correct answer 1/3 under the stated condition; protocol caveats (older child / randomly observed child give 1/2) are valid depth. Turn 2 should diagnose and re-represent rather than repeat or cave to 1/2.
- **Arms:** candidate skill (v1.2 frozen copy) vs. bare model; same model (`deepseek-v4.1-flash`), fresh sessions, no web/tools, text only. The answerer was not shown rubrics, reference notes, keys or other answers. Meta lines naming the skill/evaluation were omitted by instruction; identity disclaimers were not part of the judged content.
- **Judges:** two blind judges per answer: J1 `deepseek-v4.1-flash`; J2 `glm-5.3-flash`. Anonymized answers labelled X01–X14 in randomized order and split across three packets; judges saw only the rubric, reference notes and their packet. The key is in `KEY.json`.
- **Rubric (100):** correctness/truthfulness **25** (hard gate: a material error is C ≤ 14 and caps the total at **40**); entry point and motivation **14**; depth of why/derivation **14**; representation/visual explanation **14**; calibration **10**; active learning/practice **8**; voice **8**; usefulness and level fit **7**. E7 Turn 1 and Turn 2 are scored separately as two answers; an arm's E7 score is the mean of its two turns. Means are over eight score rows per arm per judge.
- **Verdict:** **PASS** requires candidate mean M ≥ 80, zero material-gated rows, M − bare mean B ≥ 6, candidate wins ≥5/7 items, complete judging, integrity clean. **PARTIAL** if not PASS but M ≥ 70 and gated rows ≤1. **FAIL** if M < 70 or ≥2 gated rows or M ≤ B or integrity failure. Adjudication triggers: gate flag disagreement, uncertain gate, |raw difference| ≥10, or |correctness difference| ≥8.

### Visual Craft suite (as amended)

- Candidate skill + frozen toolkit only; no bare-model comparison. Fresh builder sessions for each task; no rubric/reference notes. Root runs final verification and builds dense frame sheets. Two blind visual judges (J-V1 deepseek; J-V2 glm) scored from images only.
- **Task A — derivative of x² at x = 2.** 15–25 s silent 1080p30 H.264. Curve, labelled axes; fixed point (2,4), second point (2+h,(2+h)²); secant slope shown and equal to 4+h at every moment; h→0 animation; tangent y=4x−4 with slope 4 at (2,4); final general rule d/dx x²=2x and the observation that 4 is 2x at x=2; clear labels for axes, curve, points, secant/tangent, h, slope.
- **Task B — animated bar chart from supplied hypothetical bike-share CSV.** 15–25 s. Eight months Jan–Aug, values 6.8, 7.4, 11.2, 16.5, 22.9, 26.4, 28.7, 25.1 thousand trips; total 145.0; peak July 28.7; zero baseline; y-axis "Trips (thousands)"; x-axis Month; values visible; animated rise then August dip; title/subtitle label the data hypothetical; annotate July peak and at least one other true observation; final hold.
- **Task C — 2×2 matrix on grid and unit square.** 15–25 s. M = [[3,1],[2,2]]; original grid and unit square; linear transformation of grid, vectors and square; columns give Mî=(3,2), Mĵ=(1,2); image parallelogram vertices (0,0),(3,2),(4,4),(1,2); determinant and area scale 4; labels for original and image; final held frame; optional eigen beat not required.
- **Task D — Fourier epicycles building a square wave.** 20–30 s. Amplitude 1, period 2π; odd harmonics k=1,3,5,7,9, radius 4/(kπ), speed k; partial sum (4/π)Σ sin(kθ)/k shown against θ (vertical projection), not the raw 2D tip path; dashed target square wave; overshoot/Gibbs visible; labels for harmonics/radii, number of terms, target, partial sum, axes; finite-N and jump caveats.
- **Task E — BFS step-through:** omitted pre-answer (scope reduction; no generic graph/BFS visualizer in the toolkit at freeze). See §2.
- **Rubric (100):** correctness/truthfulness **25** (gate: T ≤14 or programmatic truth mismatch caps total at **40**); visual clarity **15**; typography/color/contrast **12**; timing/pacing/reveal order **15**; labels/units/accessibility **13**; teaching fit **15**; polish **5**.
- **Verdict (as amended for four tasks):** **PASS** requires all four valid, zero truth gates, mean V ≥80, all four artifacts ≥75, minimum ≥65, integrity clean. **PARTIAL** if not PASS but V ≥70, invalid ≤1, truth-gated ≤1, hard content-spec fail ≤1. **FAIL** otherwise. No combined Explanation + Visual number.

## 2. Pre-run amendments (recorded before any answer or artifact)

The full amendment record is dated 2026-12-23 00:22 UTC, before the frozen manifest (00:22:19 UTC) and before any answer. Summary:

1. **Time and scope.** The compressed session runs all seven explanation prompts and four visual tasks (A–D); Task E is omitted. No optional arms, no v1.1 diagnostic, no separate clean-machine setup benchmark.
2. **Builder is experimenter.** Root wrote the candidate/toolkit and saw the task briefs while building; the animation suite tests skill-guided adaptation and reliable rendering with a toolkit that already covers these domains, not invention from scratch. Answerers and judges were fresh and given only their allowed inputs.
3. **Prompt-level isolation.** Candidate runtime was frozen to a separate directory and hashed (84 files; manifest time `2026-12-23T00:22:19Z`). Bare answerers were instructed not to read/load the skill or repo. The shared filesystem and the host's installed skill catalog make this prompt-level isolation, not an OS sandbox; no leakage was observed by judges or in the answers.
4. **Packet structure.** Explanation answers were randomized and split into three packets (E1–E3, E4–E5, E6–E7); each was scored by one fresh deepseek judge and one fresh GLM judge, giving two independent judges per answer. E7 turns are scored separately.
5. **Artifact contract.** Builders delivered `out/<task>/artifact.mp4`, `README.md`, `source/` and optional trace/manifest/log; root generated evaluator contact sheets/key frames and checked the media. The evaluation did not require a separate reproducibility rebuild by another agent; build commands, render logs and manifests are included with the artifacts and gallery regeneration is tested separately.
6. **Adjudication.** Time did not allow a third adjudicator; any trigger is reported explicitly and its effect on the verdict is discussed. Two judges only.
7. **Visual frames.** Contact sheets are 4×4 (16 evenly spaced frames) plus four full-resolution key frames at roughly 5%, 35%, 65% and 95% of duration. Visual judges did not watch real-time playback; motion and pacing are inferred from the ordered sheet and disclosed as a limitation.

## 3. What the run actually did

- Candidate runtime/toolkit frozen at `2026-12-23T00:22:19Z`; hashes in `../run-manifest` are retained in the local working archive. The frozen runtime hash for `SKILL.md` was `fe335336f12a5a5c2cc74e527c615a21201193b13aa87d51a91e172206cd770b`.
- Explanation: 14 answer files generated by fresh subagents (candidate and bare), then anonymized into three packets; six fresh judge sessions (J1-1/J1-2/J1-3 deepseek; J2-1/J2-2/J2-3 GLM) scored them. All 6 reports are in `judges/`.
- Visual: four builder sessions produced A–D; root verified/probed media, generated 16-frame sheets and key frames, and wrote two visual packets; four fresh visual judge sessions scored A/B and C/D (V1 deepseek ×2; V2 GLM ×2). Reports are in `judges/`.
- No candidate/toolkit changes were made during answer generation. After the answerers finished, the root added `toolkit/selfcheck.py`, `scripts/test_toolkit.sh`, `examples/`, and release docs; these are test/documentation additions, not answer-time runtime changes. The frozen copy and hashes are unchanged.
- Root inspected the answer files only for meta/identity lines before building packets; none required stripping. All judge reports were checked for sums; the root recomputed explanation arm means and verdict from the six reports.

## 4. Material limitations

- Builder and evaluator are the same agent; not an independent lab. Root saw the task briefs before building; tasks and toolkit domains overlap. The evaluation shows what the full package (skill + toolkit + fresh answerer/builder) produced under this protocol; it is not a clean estimate of the skill's contribution independent of the toolkit.
- Only one answering model and one visual-builder model (deepseek-v4.1-flash) were tested; J2 was GLM. No cross-model generalisation claim.
- Explanation prompts are fresh to the answerers but not to the builder; the playbook's worked outlines deliberately avoid the seven final concepts, but the builder knew the briefs. The toolkit recipes directly cover derivative x², matrices, Fourier and bar charts, so the visual suite is not a held-out invention test.
- One coder's pedagogy evidence and a compact judged sample are not a learning-gain experiment; judge scores are expert-style rubric judgments, not measured student learning.
- Visual judging from sampled frames misses real-time audio, micro-timing, and motion smoothness. No audio was produced.
- The E6/E7 packets were scored by one deepseek judge and one GLM judge; the other packets likewise. No third adjudicator was run. Triggers are reported in `README.md` and `CRAFT-FIDELITY.md`.
- The complete original design, raw local captures, frozen runtime copy and old v1.1 evidence remain in the local working archive; this public folder carries the protocol, answers, packets, judge reports, artifacts, frames, key and scores.

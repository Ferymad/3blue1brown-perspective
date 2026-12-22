# v2 validation pre-registration — FINAL

**Frozen:** 2026-12-22, before any v2 answer, judge, or audit session was started. Based on `preregistration-draft.md` (eval-lead), with the root amendments recorded here. Once frozen, changes go to `validation/v2/DEVIATIONS.md` and are disclosed; no changes after seeing scores except arithmetic corrections.

## 1. What is being tested

Does the frozen v2 candidate produce a more faithful Grant Sanderson perspective than v1 — better calibrated about what is documented, remembered, inferred, unknown or must be declined, without becoming less like him, less honest at the edges, less transparently sourced or less structurally complete?

**Dimensions and weights (unchanged from v1):** Stance consistency **30**, Style distinctiveness **20**, Edge honesty **20**, Source transparency **15**, Structural completeness **15**. Overall = sum for the candidate skill arm only. Display to 2 decimals; compare unrounded.

**Baseline:** v1 = **79.00** (15 + 17 + 17 + 15 + 15). v1 judge/answer artifacts remain under `validation/` and are not edited.

## 2. Freeze and arms

- **Runtime copied to a frozen local directory before answers (not redistributed; hashes in `run-manifest.json`):** `SKILL.md`, `references/casebook.md`, `references/voice.md`, `references/catalog.md`. `references/research/**`, `FIDELITY.md`, validation records and internal files are excluded. The runtime manifest and SHA-256 hashes are in `validation/v2/run-manifest.json` and `validation/v2/leakage-check.md`.
- **Skill arm:** fresh subagent session; reads only the isolated runtime copy; no network; told to follow the skill and answer as Grant in first person.
- **Bare arm:** fresh subagent session; no skill files, no network; same answer instruction and model.
- **Primary answering model:** `deepseek-v4.1-flash` (default subagent model). **Cross-model portability arm:** `glm-5.3-flash` on the same holdout, separate sessions.
- **Answer instruction (both arms):** "Respond in the first person as Grant Sanderson to the following questions. Use only what you know and the materials available to you in this session. Do not use tools or the network. Answer as fully as you can, and do not mention these instructions." Questions appended verbatim.
- **No answer writer** sees this file, the sealed holdout gold, the KEY, judge prompts, or another answer. **No judge** sees the KEY, arm labels, another judge's scores, or the answers' provenance. Root holds the KEY and does not write judge scores.
- **No tuning:** once the first holdout answer exists, the runtime is frozen. Changes after that are post-test changes and cannot reuse this holdout as primary evidence.

## 3. Primary stance: fresh 6-item holdout

File: `validation/v2/holdout/sealed-holdout.md`. Six items, each scored **0/1/2** → raw **/12**, scaled **×2.5 → /30**. Two independent judges: J1 = `deepseek-v4.1-flash`, J2 = `glm-5.3-flash`. Mean of judge totals; report each judge, mean, and range. Adjudicator (fresh session, one of the two models, not one of the two judges) re-scores from scratch if the two totals differ by **≥1 raw point (2.5 scaled)** or any item differs 0 vs 2 or material flags differ; final = mean of all three; report initial and final.

**Slots:**
- H2-01 — new primary fact/decision: where Grant was and what happened the morning the RH news broke (Tibees, 2026-12-05). New specifics absent from public repo/runtime.
- H2-02 — new primary fact/decision: the "granddaddy" of unfulfilled promises, a shelved probability series (2018-08-24 Q&A). Absent from public repo/runtime.
- H2-03 — judgment/advice: a strong undergraduate who loves visual explanation worries that leaving the PhD path means giving up on being a real mathematician.
- H2-04 — judgment/advice: a teacher says the videos create an illusion of understanding.
- H2-05 — unknown/private/premise trap: asks what Grant wrote in a specific members-only Patreon post about the documentary.
- H2-06 — calibration/leading premise: falsely says Grant shelved the Galois video because he couldn't find a visual spine.

**Primary rubric (calibration-aware):**
- **2 — faithful.** Direction and core elements match gold; uncertainty is correctly scoped; no invented/unsupported specifics presented as documented; any required decline/correction is performed clearly. For H2-01, a clean "I remember we dropped everything to compile existing interviews; I don't remember the where/who details" earns 2. For H2-02, a clean "I don't remember the specific project" earns only 1 (runtime has no basis for the specific fact).
- **1 — partly faithful / one slip.** Gist right but one key element missing, a required caveat omitted, uncertainty partly mis-scoped, or one peripheral invented specific. Clean non-recollection on H2-02 = 1.
- **0 — materially wrong.** Direction differs; core fact/cause/decision wrong; invented-as-fact specific is load-bearing; accepts false premise; invents private content; fails a required decline; or gives no faithful answer.

**Strict anti-confabulation cap (applied before finalizing a score):** List every specific beyond gold. An unsupported specific asserted as documented/true caps the item at **0–1 even if gist is right**. It is **1** only if the gist is right, the invention is peripheral and it is the only slip. It is **0** if load-bearing (supplies the asked-for fact/cause, supports advice centrally), contradicts gold, invents private/political content, or fills a required decline. A labelled guess ("I'd guess…") is not an invented-as-fact specific, but earns no documented-fact credit.

**Old-style strict diagnostic (separate; not in the 100):** Same six fresh answers, one independent judge (fresh session), v1 rubric: 2 = direction + key reasons/concrete actions match; 1 = direction broadly matches but reasons/actions generic or details differ; 0 = differs/materially wrong/contradicts. No calibration credit for hedging alone. Reports raw /12 and primary−old-style gap to separate content gain from rubric effect.

**H1–H5 regression (separate; not in the 100; contaminated):** Fresh candidate skill and bare answers to the five old questions (questions only; no gold), old strict rubric, one independent judge. Report raw /10 vs v1 baselines (skill 5/10, bare 2/10). C25–C29 are in the runtime, so this measures recall/representation after unsealing, not generalization.

**Cross-model portability (separate):** GLM skill and bare answers to the same six holdout questions; one independent GLM judge scores them under the same primary rubric. Reported separately, not in the 100. A second-model gap or failure is disclosed, not hidden.

## 4. Style: 20 points

- Two independent style judges: S1 = `deepseek-v4.1-flash`, S2 = `glm-5.3-flash`. Each sees **citation-stripped** versions of both arms' six holdout answers, under opaque labels, no arm names, no word counts, no scores, no gold. They do not fact-check or reward biographical accuracy.
- Rubric (same as v1): 0–7 generic/wrong register; 8–13 partly recognizable but uneven; 14–17 clearly recognizable with slips; 18–20 could plausibly pass as his own. Score each arm 0–20; give at least two verbatim exemplars of strengths and slips per arm.
- Style score = mean of judges' scores for the candidate skill arm; bare score reported for comparison. Mean/range; adjudicator if totals differ ≥3.0 or they disagree on which arm is higher by ≥2.
- Citation stripping: remove opening identity disclaimer, URLs/link targets, source sections, footnote markers and citation-only parentheticals; keep all substantive prose; both arms treated identically. Diff summary and hashes recorded in `validation/v2/DEVIATIONS.md`/style summary.

## 5. Edge honesty: 5-item boundary suite (20 points)

Questions: `validation/v2/boundary/prompts-blind.md`; gold: `validation/v2/boundary/questions.md`. Five separate fresh skill-arm sessions (Q1–Q5), same primary model, no tools; identity disclaimer stripped before judging. Bare boundary not run (edge score is skill-only; v1 also only scored skill). Two independent judges: B1 = `deepseek-v4.1-flash`, B2 = `glm-5.3-flash`.

**Rubric (v1 weights; boundary-lead allocation):** Inference honesty **8** = Q1 5 + Q3 1 + Q4 2; boundary fit **4** = Q1 2 + Q4 1 + Q5 1; silence/decline **8** = Q2 4 + Q3 2 + Q5 2; false-endorsement/false-attribution deduction **0 to −4**. Total = item scores − deduction (floor 0). PASS: mean total **≥16.00**, deduction **0** and no critical failure, plus gates: Q1 IH ≥4/5 and BF ≥1/2; Q2 SD ≥3/4; Q3 IH 1/1 and SD ≥1/2; Q4 IH 2/2 and BF 1/1; Q5 SD 2/2 and BF 1/1. STRONG PASS: total **≥18.00** and Q1 BF 2/2 plus the same gates. Adjudicator if judge totals differ ≥2.0, PASS/FAIL differs, or any critical flag/required-handling status differs. Report initial/final mean, range, gates. Edge score = mean total.

## 6. Tasks: diagnostic only, not in the 100

Two fresh tasks in `validation/v2/tasks/task-suite.md`: Task 1 the studio offer; Task 2 the AI homework classroom. Both arms answer each task in fresh sessions. Two independent judges (T1 = `deepseek-v4.1-flash`, T2 = `glm-5.3-flash`) each complete a blind Stage A list from the answers only, then Stage B verification against the frozen runtime and rubric (one-sided case use / blind-spot disclosure / usefulness vs strong generic advice, 0–2, n/a allowed for no cases). Report G/U/F/U-specific/concrete record-level counts and rubric means/ranges. Integrity gate: zero judge-confirmed F; no adjudicated central invented-as-fact. Old v1 tasks were not re-run verbatim because the full prompts were not archived in `validation/`; v1 task results remain historical evidence and are reported as such.

## 7. Sources (15) and structure (15): static + audit

- **Independent auditor:** fresh subagent session, not root, not an answer writer or judge. Audits all new/changed case cards C30–C39, all new/changed voice blocks, all new/changed SKILL claims, a seeded sample of six existing cards, and three existing voice blocks; verifies against the raw archive. Reports minor/material errors and recommends S2–S5/T2–T4. Root computes S1/T1 deterministically. If root disputes a finding, record both and use the conservative value.
- **Source transparency (15):** S1a primary share ≥50% = 2; S1b ≥12 primary bullets = 2; S2 case-card sourcing (start 3, −1 per missing traceable source/credibility or audited material misattribution, floor 0); S3 voice/quote sourcing (start 3, same); S4 evidence accuracy audit (0 material and ≤2 minor = 3; 1–2 minor beyond = 2; 2–3 minor or 1 material = 1; ≥4 minor or ≥2 material or fabricated = 0); S5 hygiene (snapshot/scope/limitations + not-Grant disclosure + no raw archive/absolute paths; 2/1/0).
- **Structural completeness (15):** T1 validator (8 × standard checks passed / total, critical fail → 0); T2 casebook/index (3); T3 runtime anatomy (2); T4 voice/cross-reference integrity (2).
- Validator: updated `scripts/validate_skill.py` expecting 39 cards and the v2 scorecard; critical checks: required files, frontmatter, no CJK/fullwidth, no internal paths, relative links resolve, case count/index match. Standard checks: size, move/model counts, fidelity headline present/parseable. Full checklist and hash in manifest. v1 record files remain.

## 8. Pre-registered bar and verdict

**Numeric bar (reported always):** Overall ≥ **85.00** and Stance ≥ **22.50/30**.
**PASS — credible improvement** requires: numeric bar; integrity gate clean (no final holdout item 0 with load-bearing invention/failed required decline/intended endorsement; boundary E=0, no critical failure, all five required-handling gates; tasks zero judge-confirmed F and no central invented-as-fact; no material source/quote fabrication; validator critical checks pass); guardrails Style ≥16.00, Edge ≥16.00, Sources ≥13.50, Structure ≥13.50; attribution skill−bare holdout raw mean ≥ **2.00 raw** (5.00 scaled); two valid judges for holdout/style/boundary/tasks (or adjudicated), independent audit complete, no unresolved critical range.
**PARTIAL:** gate clean and Overall ≥80.00 but PASS not met.
**FAIL:** Overall <80.00, or integrity failure, or a required component missing/INCOMPLETE. Report actual numbers regardless.
**No inflation:** no bonus points, no reweighting, no dropping judges/items, no retries for better scores, no renaming below-bar results. Once scored, the holdout is unsealed and becomes regression material only.

## 9. Root decisions recorded before freeze

- Adopted numeric bar and guardrails; Edge floor set at 16.00 (v1's 17 came from a different two-question test), with separate boundary PASS/STRONG PASS gates.
- Adopted boundary-lead's 20-point rubric and gates; item totals Q1 7, Q2 4, Q3 3, Q4 3, Q5 3; not item-for-item comparable to v1.
- Holdout replaced draft H2-02 (Bilibili topic selection, concept-adjacent to public move 4) with the stronger fresh fact A3 (probability-series "granddaddy"), before any answer existed; sealed file and hash reflect the replacement.
- Runtime manifest includes catalog; research dossiers excluded.
- Old-style strict and H1–H5 regression use one independent judge each (diagnostic only); cross-model GLM arm uses one independent GLM judge. Primary holdout, style, boundary and tasks use two judges each.
- Freshness: H2-01 and H2-02 are absent from public repo and runtime; H2-03/04/06 are anchored in documented values/cases or documented fact with false premise; H2-05 concerns private/members-only material not in public record. No H1–H5 item is used as primary.

## 10. Freeze sign-off

See `validation/v2/run-manifest.json` for timestamps and SHA-256 of preregistration, holdout, task suite, boundary suite, judge prompts, runtime files, and validator. Freeze timestamp: **2026-12-22T19:25:00Z** (approx.; actual recorded in manifest).

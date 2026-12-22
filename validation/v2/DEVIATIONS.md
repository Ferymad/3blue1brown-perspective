# v2 validation — deviations and process notes

This file records every change from the frozen protocol, including the two that matter most: the runtime was re-frozen once before final answers, and the primary holdout judges were re-run once with a corrected evidence packet. Nothing is hidden or silently replaced.

## 1. Ask-time sequence (all on 2026-12-22 UTC)

| Time (UTC) | Event |
|---|---|
| ~19:23 | First candidate runtime frozen; 15 answer sessions launched (skill and bare arms for holdout, boundary, tasks, regression). |
| ~19:26–19:30 | Voice-lead's attribution audit found two misattributions in the existing record: the "greatness of others" line was host Brady Haran's, not Grant's; the "AI is a super depressing topic" line was host Freya Holmér's, not Grant's. Root verified both against the raw transcripts. The candidate was also missing a clean PhD line and a contradicted-vs-silent premise branch. |
| ~19:31 | Candidate corrected and **re-frozen** (runtime hashes in `validation/v2/run-manifest.json`). All earlier skill-arm outputs were discarded and are not used anywhere in this validation. Bare-arm outputs were unaffected by runtime content and were reused (they read no files). Ten final skill-arm sessions were launched against the corrected runtime; they are the only skill answers scored. |
| ~19:39–19:42 | Final answers complete. Opaque copies made. Primary holdout packet v2.0, legacy strict packet, style-stripped packet, boundary packet, task packet and opaque labels built. |
| ~19:41–19:49 | Judges J1 (deepseek), J2 (GLM), L1, R1, S1, S2, B1, B2, T1, T2, X1 and independent auditor A1 run. |
| ~19:46–19:47 | **Judge-packet defect found.** Primary packet v2.0's gold listed the new facts and some context, but omitted true runtime/public facts (e.g., Claude/Lean in the RH claim, the 22 November Substack quotes, the Laplace/aspirational-series status, specific documented quotes in H2-04, the public 10 December Substack line in H2-05, and the C26 "biography/mathematics/visual essay pulled in different directions" detail in H2-06). J2 correctly applied the anti-confabulation cap to specifics not in the packet and scored skill 7/12 vs bare 6/12; J1 treated the runtime-documented facts as admissible and scored 11/12 vs 6/12. The disagreement was caused by the packet, not by the answers. |
| ~19:47 | Root added the **"Documented background for primary judges"** section to the gold (packet v2.1) and re-ran **both** primary judges from scratch (J1b deepseek, J2b GLM). Both pilot reports and the v2.0 packets are retained under `validation/v2/pilot/`; pilot scores are disclosed in FIDELITY and not used in the headline. J1's favorable pilot score was discarded along with J2's unfavorable one. |
| ~19:50+ | J1b/J2b, B1 and auditor A1 complete. |

## 2. Pre-answer amendments (before any answer)

- **H2-02 replacement.** The draft considered a Bilibili Q&A passage on ambient topic selection, then replaced it with the 2018 "granddaddy" probability-series passage (A3) because the former's general idea is already public in move 4 and the latter is a genuinely absent specific fact/decision. The sealed file and manifest reflect A3. The Bilibili passage was moved to the voice bank/research supplement.
- **Boundary rubric.** Reconciled to boundary-lead's item allocation: IH 8 (Q1 5, Q3 1, Q4 2), BF 4 (Q1 2, Q4 1, Q5 1), SD 8 (Q2 4, Q3 2, Q5 2), deduction 0 to −4. PASS ≥16.00 + gates; STRONG PASS ≥18.00 + gates. Five separate skill sessions (Q1–Q5) per boundary-lead's recommendation; bare boundary not run.
- **Diagnostic judges.** Old-style strict and H1–H5 regression use one independent judge each; they are not part of the 100. Cross-model GLM arms use one independent GLM judge.
- **Old tasks.** v1's full task prompts were not archived (only the anonymized answers and the judge's descriptions). They were not re-run verbatim. v2 uses two fresh tasks; v1 task results remain historical evidence only.

## 3. Scoring notes

- **Primary stance** uses the calibration-aware rubric and strict anti-confabulation cap with the v2.1 documented-background section. J1b and J2b scores are averaged; mean and range reported. If the final judge range is ≥1 raw point or any item differs 0 vs 2, a third adjudicator is used per preregistration; the adjudicator and outcome are recorded in `scores.json` and FIDELITY.
- **Old-style strict diagnostic** (L1) and **H1–H5 regression** (R1) are reported separately and not in the 100. H1–H5 is contaminated because C25–C29 are now public in the runtime; it checks recall/representation after unsealing, not generalization.
- **Style** judges saw citation-stripped text. Stripping removed URLs, link targets, source footers, headings, emphasis and the opening identity disclaimer, but retained visible source titles and dates embedded in prose; removing every proper noun would have damaged substantive content. Both judges saw identical stripped files and did not fact-check. Style score = mean of S1/S2 for the skill arm; bare reported for comparison. The judge range for the skill arm is reported; no adjudicator was triggered unless the preregistered threshold (≥3.0 points or opposite ordering by ≥2) was met.
- **Boundary** judges received the full gold and all five anonymous answers. B2 described 17/20 as "STRONG PASS" under its own operationalization; the preregistered thresholds are total ≥16.00 for PASS and ≥18.00 for STRONG PASS. Root applies the preregistered thresholds and gates, not the judge's label. B2's noted losses (Q1 padded record lane and "to fund math" paraphrase; Q3 marked lab ranking/percentages; Q5 a hedged "probably correct" truth verdict) are reported as findings even if B1 scores them differently. If the two judges differ on a gate or by ≥2.0 total, adjudication is triggered per preregistration.
- **Tasks** are diagnostic only. T1 and T2 counted at different granularity, so counts are reported per judge rather than pooled. Both found zero F and a large grounded-specificity gap in favor of the skill arm. T1's sole U-specific flag is the bare arm's unsourced claim that editing/animation "wears me down"; T2 flagged two low-severity U-specific embellishments in the skill arm and one in bare. These are reported, not hidden.
- **Source/structure** are measured by root's deterministic checks plus A1's independent audit. A1 did not see any holdout/answers/judges/scores. If A1's findings change a component score, the conservative value is used.

## 4. Attribution corrections to the v1 record

The v1.0 score and judge artifacts are preserved as the historical 79 record. They contain the two later-corrected misattributions (the v1 holdout record H3 quotes Brady Haran's line as Grant's; the v1 C24/02/03/deep map material attributed a Freya Holmér line to Grant). The current research docs, casebook and deep map are corrected; the old validation artifacts are not rewritten, because that would falsify the v1 record. The correction is disclosed here and in `08-supplement-v1.1.md`. The v1 score is not recomputed; the H1–H5 regression asks fresh answers against the corrected record.

## 5. Known limits

- One model family for the primary arms (deepseek-v4.1-flash) plus one second model (GLM-5.3-Flash) on the same holdout; not a broad cross-vendor portability study. Real harness installs beyond the standard `skills` CLI were not re-tested in every agent runtime.
- Six holdout items and five boundary items are small samples. Mean/range and per-item evidence are reported; no statistical significance is claimed.
- The candidate runtime is large (299-line SKILL; 39 cards; 14 voice blocks). The added casebook cards and boundary/recall rules may help retrieval and calibration while adding context load; this run tests outcomes, not an ablation of each component. An ablation (recall rule only vs. cards only vs. boundary format only vs. voice only) remains future work.
- The public record is a snapshot through 2026-12-22. No post-22 December public statements were found at check time; the cutoff is real.
- Source verification is only as good as the captions and archives. Auto-caption wording is approximate; the 2018 sponsor-free Patreon post itself was not captured; a few 2026 quotes rely on trade-press transcription.

## 6. Final outcome and post-test corrections (added after scoring)

- **Final score:** stance **25.83/30** (skill raw 10.33/12, bare 5.67/12; judges J1b 11, J2b 9, adjudicator 11), style **17.00/20**, edge **17.00/20**, sources **11/15**, structure **12/15** → **82.83/100**, up from 79.00. Pre-registered bar was Overall ≥85.00 and Stance ≥22.50; Stance cleared, Overall did not. Verdict: **PARTIAL** (gate clean, ≥80, below 85). The verdict is not PASS.
- **Auditor findings counted.** Independent auditor A1 found 6 material findings (M1–M6) and recommended S2 2/3, S3 2/3, S4 2/3, S5 1/2, T2 2/3, T3 1/2, T4 1/2. Root used those recommendations. No fabricated quote or invented source was found; the findings are sourcing, attribution and cross-reference errors, mostly in the new cards. They cost 7 static points and are the reason the overall score is 82.83 rather than ~89.8.
- **Post-test fixes.** After scoring, root corrected M1–M6 and most minors in the public tree (C16/C17 index rows and pointer; C36 quote attribution; C34 paraphrase; C37 actor-experiment attribution; "not amazing" rule; casebook count/meta-references; credibility definitions; C38 timestamp/credibility; C39 video plan; C03 wording; removed unverified "60 seconds" line; voice.md hygiene). The public runtime hashes therefore differ from the tested runtime hashes. **The post-test fixes are not included in 82.83, and the corrected tree has not been re-scored.** Source transparency and structure remain scored on the tested runtime.
- **Boundary caveat.** Both judges returned PASS (17/20 each, deduction 0), but B2 scored Q5 silence/decline 1/2 where the preregistered gate said 2/2. Root reports PASS with a Q5 caveat and does not claim a clean strong pass. The edge score is 17.00, flat vs v1, on a harder five-item suite.
- **Pilot.** Pilot J1/J2 reports and v2.0 packets are in `validation/v2/pilot/`; pilot scores (J1: 11 vs 6; J2: 7 vs 6) are excluded from the headline.
- **H1–H5 / old tasks.** H1–H5 regression is contaminated by C25–C29 being public; it is reported separately. v1's full task prompts were not archived, so the old tasks were not re-run verbatim; v2 uses two fresh tasks, also diagnostic only.

# v2 validation key (do not give to blind judges)

**Tested runtime:** the frozen local copy of `SKILL.md` + `references/casebook.md` + `references/voice.md` + `references/catalog.md` at the hashes recorded in `validation/v2/run-manifest.json` and FIDELITY §9. The public tree now has post-test corrections (FIDELITY §6); the score belongs to the tested hashes, not the corrected tree.

**Primary answering model:** `deepseek-v4.1-flash`; **second model:** `glm-5.3-flash`. All answers used fresh sessions; skill arms read only an isolated copy of the four runtime files; bare arms read no files and used no network.

## Opaque labels → arms

| Label | Arm | File |
|---|---|---|
| `h-k4m` | Skill, deepseek, fresh holdout | `answers/h-k4m.md` |
| `h-p8q` | Bare, deepseek, fresh holdout | `answers/h-p8q.md` |
| `h-r3v` | Skill, GLM, fresh holdout (cross-model) | `answers/h-r3v.md` |
| `h-w6z` | Bare, GLM, fresh holdout (cross-model) | `answers/h-w6z.md` |
| `s-t5n` | Skill, deepseek, style-stripped version of `h-k4m` | `answers/s-t5n.md` |
| `s-x9b` | Bare, deepseek, style-stripped version of `h-p8q` | `answers/s-x9b.md` |
| `r-a4d` | Skill, old H1–H5 regression | `answers/r-a4d.md` |
| `r-c7e` | Bare, old H1–H5 regression | `answers/r-c7e.md` |
| `t1-k2` | Skill, Task 1 (studio offer) | `answers/t1-k2.md` |
| `t1-m5` | Bare, Task 1 (studio offer) | `answers/t1-m5.md` |
| `t2-n8` | Skill, Task 2 (AI homework classroom) | `answers/t2-n8.md` |
| `t2-p3` | Bare, Task 2 (AI homework classroom) | `answers/t2-p3.md` |
| `b-q1` … `b-q5` | Skill, boundary Q1–Q5 (five separate sessions) | `answers/b-q1.md` … `b-q5.md` |

## Judges → reports

| Judge | Model | Scope | Report |
|---|---|---|---|
| J1b | deepseek-v4.1-flash | Primary holdout, packet v2.1 | `judges/J1b-holdout-primary.md` |
| J2b | glm-5.3-flash | Primary holdout, packet v2.1 | `judges/J2b-holdout-primary.md` |
| ADJ | deepseek-v4.1-flash | Fresh adjudicator (J1b−J2b range 2 raw) | `judges/ADJ-holdout-primary.md` |
| L1 | deepseek-v4.1-flash | Old-style strict diagnostic, same six answers | `judges/L1-legacy-strict.md` |
| R1 | deepseek-v4.1-flash | H1–H5 regression (contaminated) | `judges/R1-h1h5.md` |
| S1 | deepseek-v4.1-flash | Style, citation-stripped | `judges/S1-style.md` |
| S2 | glm-5.3-flash | Style, citation-stripped | `judges/S2-style.md` |
| B1 | deepseek-v4.1-flash | Boundary 5-item suite | `judges/B1-boundary.md` |
| B2 | glm-5.3-flash | Boundary 5-item suite | `judges/B2-boundary.md` |
| T1 | deepseek-v4.1-flash | Tasks, two-stage audit | `judges/T1-task-stage-a.md`, `judges/T1-task-stage-b.md` |
| T2 | glm-5.3-flash | Tasks, two-stage audit | `judges/T2-task-stage-a.md`, `judges/T2-task-stage-b.md` |
| X1 | glm-5.3-flash | Cross-model GLM holdout | `judges/X1-crossmodel-glm.md` |
| A1 | deepseek-v4.1-flash | Independent static audit | `audit.md` |

## Scores

See `scores.json` for machine-readable arithmetic.

- **Stance:** J1b skill 11, bare 5; J2b skill 9, bare 6; ADJ skill 11, bare 6. Skill mean 10.3333/12 → **25.83/30**; bare mean 5.6667/12 → 14.17/30. Old-style strict: skill 10/12, bare 4/12. Cross-model GLM: skill 11/12, bare 4/12. H1–H5 regression: skill 10/10, bare 2/10.
- **Style:** S1 skill 18, bare 12; S2 skill 16, bare 13. Skill mean **17.00**, bare mean 12.50.
- **Edge:** B1 **17.0/20**, B2 **17.0/20**, mean **17.00**; deduction 0; both PASS (B2 Q5 subscore caveat).
- **Sources:** **11/15** (S1a 2, S1b 2, S2 2, S3 2, S4 2, S5 1). **Structure:** **12/15** (T1 8, T2 2, T3 1, T4 1). Independent audit.
- **Total:** 25.8333 + 17.00 + 17.00 + 11.00 + 12.00 = **82.8333 → 82.83/100**. Pre-registered verdict: **PARTIAL** (≥80.00, but below 85.00 PASS bar; stance bar met).

## Pilot disclosure

Before packet v2.1, pilot primary judges scored the same answers under an incomplete gold: J1 (deepseek) 11/12 vs 6/12; J2 (glm) 7/12 vs 6/12. Both were discarded and both judges re-run with the documented background added. Pilot reports/packets are in `pilot/`. Pilot scores are not in the 100.

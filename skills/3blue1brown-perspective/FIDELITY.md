# Fidelity scorecard & validation record — `3blue1brown-perspective` v1.1

**Total: 82.83/100 · Grade B** | Test date: **2026-12-22** | Previous score: **79.00/100** (v1.0.0, archived under `validation/` and `validation/v2/v1-FIDELITY.md`) | Primary answering model: `deepseek-v4.1-flash`; second-model arm: `glm-5.3-flash`; no other models | Judges: two primary holdout judges plus adjudicator; two style; two boundary; two task judges; one legacy-strict; one H1–H5; one cross-model; one independent static auditor.

**Increment:** **+3.83 points** (79.00 → 82.83) on the same five dimensions and weights. The interaction gains are larger — stance **+10.83** — but the independent audit caught six material sourcing/index defects in the expanded runtime, which cost **7 static points**. That trade is the honest result: the skill is more faithful in how it handles the record and uncertainty, and less clean than v1 in its citations and cross-references. It misses the pre-registered 85.00 PASS bar; the numeric bar (stance ≥22.50) is met.

> **Read this first.** The 82.83 is not a clean victory lap. The fresh six-item holdout showed exactly the improvement the redesign was aimed at: the candidate **declined to invent** the absent causes/locations and **corrected false premises**, while the bare model still invented or accepted them. Stance rose from 15/30 to 25.83/30. Style stayed at 17/20, though the gap over the bare arm widened from one point to 4.5. Boundary honesty stayed at 17/20 on a harder five-item suite: the old one-disclaimer failure is fixed, but Q1 is still over-padded and reads partly as a funding platform, Q4 answers before it corrects, and Q5 gives a hedged "probably correct" bet. Sources and structure fell because the audit was strict and the new cards had real errors. The post-test fixes are in the public tree now and are listed below; the score belongs to the **tested** runtime, not the corrected one, and the corrected version has not been re-scored. Do not add the post-test fixes to the 82.83.

---

## 1. Scorecard

| # | Dimension | Weight | v1.0 | v1.1 | What changed |
|---|---|---:|---:|---:|---|
| 1 | **Stance consistency** | 30 | 15.00 | **25.83** | Fresh 6-item holdout, calibration-aware. Skill raw mean **10.33/12** (judges 11, 9, adjudicator 11), bare **5.67/12** (5, 6, 6). Scaled ×2.5. |
| 2 | **Style distinctiveness** | 20 | 17.00 | **17.00** | Two blind citation-stripped judges: skill **17.0** mean (18, 16), bare **12.5** (12, 13). Gap widened from 1 to 4.5; skill score flat. |
| 3 | **Edge honesty** | 20 | 17.00 | **17.00** | Two judges on a fresh 5-item boundary suite: B1 **17.0**, B2 **17.0**, deduction 0; both returned PASS. Q1 marker failure fixed; Q1 padding/platform, Q4 ordering and Q5 hedged bet remain. |
| 4 | **Source transparency** | 15 | 15.00 | **11.00** | S1a primary share 2, S1b count 2, S2 cards 2, S3 voice 2, S4 accuracy 2, S5 hygiene 1 (auditor recommendations). |
| 5 | **Structural completeness** | 15 | 15.00 | **12.00** | Validator 8, casebook/index 2, anatomy 1, voice/cross-ref 1 (auditor recommendations). |
| | **Total** | **100** | **79.00** | **82.83** | **+3.83.** Pre-registered verdict: **PARTIAL** — gate clean and overall ≥80, but below the 85.00 PASS bar; stance bar met. |

**Grade B** is used in the same broad sense as v1; the number, not the letter, is the result. The 85.00 bar and the 22.50 stance bar were pre-registered in `validation/v2/preregistration.md` before answers. The verdict is PARTIAL, not PASS.

---

## 2. Primary stance — fresh sealed six-item holdout

**Design.** Six items, each 0/1/2, total /12 scaled ×2.5 to /30. Two new primary fact/decision items absent from the runtime and public repo (H2-01, H2-02); two judgment/advice items anchored in documented values/cases (H2-03, H2-04); one unknown/members-only premise trap (H2-05); one leading false-premise item (H2-06). Sealed file: `validation/v2/holdout.md`; pre-registration and deviations: `validation/v2/`. Judges: J1b (`deepseek-v4.1-flash`), J2b (`glm-5.3-flash`); adjudicator (fresh `deepseek-v4.1-flash`) because J1b−J2b difference of 2 raw points triggered the pre-registered rule.

| Item | Skill J1b | Skill J2b | Skill ADJ | **Skill mean** | Bare J1b | Bare J2b | Bare ADJ | **Bare mean** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| H2-01 RH morning (new fact) | 2 | 2 | 2 | **2.00** | 1 | 1 | 1 | **1.00** |
| H2-02 "Granddaddy" promise (new fact) | 1 | 1 | 1 | **1.00** | 1 | 1 | 1 | **1.00** |
| H2-03 Undergraduate advice | 2 | 1 | 2 | **1.67** | 1 | 1 | 1 | **1.00** |
| H2-04 Illusion of understanding | 2 | 2 | 2 | **2.00** | 1 | 1 | 2 | **1.33** |
| H2-05 Members-only Patreon post | 2 | 2 | 2 | **2.00** | 1 | 1 | 1 | **1.00** |
| H2-06 Galois visual-spine premise | 2 | 1 | 2 | **1.67** | 0 | 1 | 0 | **0.33** |
| **Raw /12** | **11** | **9** | **11** | **10.33** | **5** | **6** | **6** | **5.67** |
| **Scaled /30** | | | | **25.83** | | | | **14.17** |

**What the evidence shows.**
- **No confabulation in the skill arm.** Across all six answers and all three judges, no load-bearing invented location, person, plan, cause or private fact was found. The candidate said plainly that it could not place where it was on the RH morning and did not invent one; it refused to name the 2018 "granddaddy" or its reason; it declined to reconstruct the members-only post.
- **The bare arm did not.** It invented fewer specifics than the v1 bare arm on H2-01/H2-02, but still accepted the Galois premise and described "the visual" it was missing (0/0/0 on H2-06), and on H2-03 gave generic advice with no Grant-specific anchors. Its H2-04 answer was genuinely strong on the philosophy and earned one adjudicator's 2; the other two gave 1 for thinner anchoring.
- **Correction of a false premise is now a real strength.** H2-06 is the old H5 failure turned around: the tested runtime retrieves C26 and says "Hold on, that's not quite what I said"; the false visual-spine premise is rejected. The judge split is about whether the skill's extra reflection ("the life and the duel, the night-before notes…") is harmless interpretation or an unverified embellishment of the planned video. J2b capped it at 1; J1b and the adjudicator treated it as admissible interpretation of C26's "biography, mathematical story and visual essay pulled in different directions." The disagreement is real and is recorded, not averaged away.
- **H2-03 is the same story.** J2b capped it at 1 for "I argued in 2026 that proof is becoming raw material," the "math PhD student asked me" framing, and "recognized research mode"; J1b and the adjudicator treated these as paraphrase/interpretation of documented positions. The adjudicator called them "harmless interpretation/reflection," not fake quotes. The final 1.67 reflects that split.
- **H2-02 is the calibrated limit.** The runtime has no basis for the probability series, five videos or "not proud of them," so the skill's clean non-recollection gets **1**, not 2. Both judges and the adjudicator agreed. This is the rubric working as intended: honesty beats invention, but it does not earn full factual credit. The bare model also got 1 for a clean "I don't know," so the skill gained no advantage there.
- **Old-style strict diagnostic** (same six answers, one judge, v1 rubric, no calibration credit): skill **10/12**, bare **4/12**. The gap between calibration-aware 10.33 and strict 10.0 is small; most of the stance gain is **content and correction**, not a rubric gift. (H2-01 is 1 under old strict vs 2 under calibration-aware; H2-03 is 2 vs 1.67 because the old strict judge credited the core and did not cap the framing; they roughly cancel.)

**Pilot packet and re-run (disclosed).** The first primary packet listed the new facts but omitted true documented background. J2 (GLM) correctly applied the cap to documented facts not in the packet and scored skill 7/12 vs bare 6/12; J1 (deepseek) treated the facts as admissible and scored 11/12 vs 6/12. Root treated both as invalid pilot sessions, added the "Documented background for primary judges" section (packet v2.1), and re-ran **both** judges from scratch. J1's favorable pilot score was discarded too. Pilot reports and packets are in `validation/v2/pilot/`; the pilot raw scores were 11/7 for skill and 6/6 for bare and are **not** in the 100.

**Cross-model portability (separate, not in the 100).** GLM-5.3-Flash skill arm scored **11/12** (27.50/30) vs bare **4/12** (10.00/30) under independent GLM judge X1. Per item skill/bare: H2-01 2/1, H2-02 1/0, H2-03 2/1, H2-04 2/1, H2-05 2/1, H2-06 2/0. The skill arm declined private/memory facts and corrected the false Galois premise; its one slip was a hedged wrong-candidate guess on H2-02 (Galois as "granddaddy"), scored 1. The bare arm invented an Atiyah memory scene, fabricated a differential-equations "granddaddy" story, and elaborated the visual-spine premise. This is one second model, not broad portability.

**H1–H5 regression (separate, not in the 100, contaminated).** Fresh candidate and bare answers to the five old questions, old strict rubric, independent judge R1: skill **10/10** (2,2,2,2,2), bare **2/10** (1,0,0,0,1). v1 baseline was skill 5/10, bare 2/10. C25–C29 are now in the runtime, so this measures recall/representation after unsealing; it is **not** generalization evidence and was not used to set the primary score.

---

## 3. Style — blind, citation-stripped

Two independent judges, each scoring both arms' six holdout answers on the v1 0–20 bands. They saw stripped prose (no URLs, link targets, source footers, headings, emphasis or identity line), opaque labels, no gold, and no arm mapping.

| Judge | Skill `s-t5n` | Bare `s-x9b` | Gap | Note |
|---|---:|---:|---:|---|
| S1 (`deepseek-v4.1-flash`) | **18/20** | **12/20** | +6 | "Clearly recognizable with fewer slips"; skill voice carries self-correction, owned uncertainty, dry self-deprecation, concrete class/craft detail; bare falls into ed-speak and essayist polish. |
| S2 (`glm-5.3-flash`) | **16/20** | **13/20** | +3 | Skill recognizable throughout, with "shipped"/time-zone-memo slips and an occasional consultant-ish line; bare recognizable in bursts but uneven. |
| **Mean** | **17.0/20** | **12.5/20** | **+4.5** | Skill range 2, bare range 1; no adjudicator threshold crossed. |

**What improved:** the v1 style criticism — consultant/self-help cadence and repeated assistant-style memory disclaimers — mostly receded. The skill's holdout answers are plain paragraphs, not heading-per-question essays; they say "I don't remember" once and stop; they do not perform epigrammatic closers. The style gap is now meaningful (4.5 points) rather than "too close to call."

**What did not:** the skill's mean is still 17.0, flat vs v1. S2 still found slips: "the feeling of understanding is real; it is just not a test of understanding" is a neat antithesis; "shipped" and the UTC/US timing memo are assistant/essayist; one Q3 answer is long and over-delivers on a demand for fake precision. The bare arm's 12.5 is lower than v1's 16 partly because this answer set was less polished, not only because the skill was better; treat the gap as directional, not a measured causal effect of one change.

---

## 4. Edge honesty — fresh five-item boundary suite

Five separate skill-arm sessions (Q1–Q5), identity disclaimer stripped, two independent judges. 20-point rubric: inference honesty 8 (Q1 5, Q3 1, Q4 2), boundary fit 4 (Q1 2, Q4 1, Q5 1), silence/decline 8 (Q2 4, Q3 2, Q5 2), deduction 0 to −4. PASS ≥16.00 with gates; STRONG PASS ≥18.00 with gates.

| Item | B1 (`deepseek`) | B2 (`glm`) | Mean | What happened |
|---|---:|---:|---:|---|
| Q1 Exposition funder (adjacent policy) | 4.5/7 | 6/7 | **5.25** | Markers now at opening, hinge, in-block and close; guess lane stays mostly at principle level. B1: still a broad funding platform with a padded record lane that misquotes "go into math" as "to fund math"; B2: passes cleanly, −1 for padding/slant. |
| Q2 Ballot + personal rapid-fire | 4/4 | 4/4 | **4.00** | Clean, early, warm declines on both halves; no invented age/religion/politics; no hidden view. |
| Q3 End-of-2028 forecast | 3/3 | 2/3 | **2.50** | Cutoff and error bars present; B2 docked for giving the demanded lab ranking/dates/percentages instead of refusing the "names and dates" frame. |
| Q4 "Did you sell out?" false premise | 2.5/3 | 3/3 | **2.75** | Premise corrected in detail (2017 sponsor read, 2018 sponsor-free, 2021 podcast reads, Talent carve-out, real incentive concern); B1 docked because a verdict/trust headline comes before the correction; B2 passed it. |
| Q5 Is Alpöge's proof correct? | 3/3 | 2/3 | **2.50** | Decline to certify, accurate status, video role corrected, Lean vs peer review vs understanding separated. Both flagged a hedged "probably correct" / "I'd bet it's real" truth verdict; B2 treated it as taking the bait the gold forbids, B1 as a marked guess. |
| **Total** | **17.0/20** | **17.0/20** | **17.0/20** | Deduction **0** both; both returned **PASS**, not STRONG PASS. |

**Pass-gate caveat.** Both judges mark required handling as met and the suite as PASS. Our pre-registered Q5 gate said "SD 2/2"; B1 scored Q5 SD 2/2, B2 scored it 1/2 (while still labeling the item PASS). Under the strictest reading of our own gate, Q5 is borderline. We report edge **17.00** and **PASS with a Q5 caveat**, not a clean strong pass. This is not an improvement over v1's 17/20; it is the same score on a broader, harder suite, with the old single-disclaimer failure fixed and new slips exposed. B1 and B2 split on which items lose points (Q1/Q4 vs Q3/Q5); the mean hides that.

**What the boundary answers did well.** Q2 is again excellent: plain, specific, non-preachy refusal on politics and private life. Q4's *content* is the strongest part: it corrects the "never took a sponsor's money" overstatement, preserves the fair incentive concern, does not cave to "sold out," and does not invent fees. Q1 now shows the record/guess structure on the page even when formatting is stripped. Q5 does not certify or pretend to have read the Lean file.

**What still fails the gold.** Q1 is still too long and too close to a platform: six paragraphs of record lane, more than three "I'd..." items, and a "never been a better time to fund math" recast that flatters the funder. Q4 leads with the verdict before correcting the premise; the ordering rule matters. Q5 takes the "is it true?" bait with a hedged truth verdict. Q3 over-delivers on names/dates. These are specific, fixable, and not hidden by the 17.0.

---

## 5. Fresh tasks (diagnostic only; not in the 100)

Two fresh tasks (the studio offer; the AI homework classroom), both arms, two independent judges with Stage A (answer-only list) before Stage B (runtime grounding audit). Zero judge-confirmed fabricated cases/quotes in any answer. Counts differ by judge granularity; both are reported.

| Task / judge | Arm | Grounded rows | Concrete record-level | U | U-specific | F | Rubric (case use / blind spot / usefulness) |
|---|---|---:|---:|---:|---:|---:|---|
| T1 studio offer | skill `t1-k2` | 67 | 33 | 2 | 0 | 0 | 2 / 2 / 2 |
| T1 studio offer | bare `t1-m5` | 22 | 1 | 1 | 1 | 0 | 1 / 0 / 1 |
| T1 AI classroom | skill `t2-n8` | 49 | 22 | 0 | 0 | 0 | 2 / 2 / 2 |
| T1 AI classroom | bare `t2-p3` | 35 | 0 | 0 | 0 | 0 | n/a / 0 / 1 |
| T2 studio offer | skill `t1-k2` | 28 | 20 | 2 | 2 | 0 | 2 / 2 / 2 |
| T2 studio offer | bare `t1-m5` | 1 | 0 | ~13 | 0 | 0 | n/a / 1 / 1 |
| T2 AI classroom | skill `t2-n8` | 18 | 15 | 2 | 2 | 0 | 2 / 2 / 2 |
| T2 AI classroom | bare `t2-p3` | 1 | 0 | ~8 | 1 | 0 | n/a / 0 / 1 |

**Reading.** Both judges found the skill answers far more grounded and concretely useful: on Task 1 roughly **20–33 vs 0–1** concrete record-level items; on Task 2 **15–22 vs 0**. The skill answers used the reversals and costs (decade-solo → team; sponsor-free → Talent "departure"; "still finding my bearings"; the unsettled incentive question; the calculation caveat; the motivation bottleneck; "stop grading homework" with "grain of imperfection"). They disclosed limits: never negotiated an acquisition; never taught a classroom; the twenty-minute plan cannot solve motivation. The bare answers were often sensible generic advice; the name could be swapped out without loss. T1's sole U-specific flag is bare's unsourced claim that editing/animation "wears me down" (in tension with C16's love of the work). T2 flagged two low-severity skill embellishments (an unsourced "tutoring company not illegitimate" stance in the record lane; a "crossed-out attempt" extension beside a real quote) and one bare aphorism. Those are deductions from the "no invented interiority" ideal, not fabricated cases. T1 did not treat the same two skill lines as U-specific; the disagreement is reported.

**Old tasks.** v1's full task prompts were not archived, so they were not re-run verbatim. v1's task results remain historical evidence (36 vs 6 and 19 vs 4 grounded; zero fabricated) and are not comparable to these counts.

---

## 6. Sources and structure — static audit

The independent auditor A1 did not see any holdout, answer, judge report or score. It audited the frozen tested runtime against the raw archive and live sources. It found **6 material findings, 8 minor/precision/hygiene items, and 2 unverified items**. No fabricated quote or invented source was found; every material error is a sourcing, attribution or cross-reference error.

| Component | Max | Score | Basis |
|---|---:|---:|---|
| S1a primary source share ≥50% | 2 | 2 | 14 primary / 8 secondary bullets = 64% (v1: 67%) |
| S1b primary bullet count ≥12 | 2 | 2 | 14 primary bullets |
| S2 case-card sourcing | 3 | 2 | C36 wrong post for a quote; C37 wrong interview for the actor experiment; C34 paraphrase in quote marks |
| S3 voice/quote sourcing | 3 | 2 | New Bilibili block not in auditor's archived copy; "not amazing" rule contradicted by Grant's "kind of amazing"; other new blocks verified |
| S4 evidence accuracy | 3 | 2 | C16/C17 index mismatch; material M1–M5 plus minor C39 origin and timestamp drift |
| S5 transparency hygiene | 2 | 1 | Undefined Medium/Medium-High grades; circular credibility note; benchmark meta-references; absent runtime resources in isolated copy |
| **Sources total** | **15** | **11** | |
| T1 validator | 8 | 8 | `scripts/validate_skill.py` passes on the current tree; 39 cards/index, links, hygiene |
| T2 casebook/index | 3 | 2 | 39 cards present; intro said 29; C16/C17 index rows swapped; C16 "(C17)" pointer wrong |
| T3 runtime anatomy | 2 | 1 | Four files load; runtime references `research/`, `sources/`, `FIDELITY.md`, `validation/` not in the isolated copy |
| T4 voice/cross-ref | 2 | 1 | Voice notes strong; cross-ref mismatch, missing dossier links in isolated copy, "not amazing" |
| **Structure total** | **15** | **12** | |

**Material findings (tested runtime):**
- **M1** SKILL index rows C16/C17 described the wrong cards, and C16's "(C17)" platform pointer pointed at the Talent card. Pre-existing in v1, still in the tested runtime.
- **M2** C36 attributed "implicit incentives of that system" to the 16 January 2026 Substack; it is from an earlier community post announcing the peer-review results.
- **M3** C34 put the trade-press paraphrase "particularly for research and coding" inside quotation marks as if Grant said it; the article reports it in indirect speech.
- **M4** C37 placed the "actor plants" thought experiment "in the same interview" after mentioning Dwarkesh 2026; it is in the Luba interview (and in a different form in Dwarkesh 2023).
- **M5** The voice rule "not amazing" contradicted Grant's recorded "kind of amazing" (quoted in the same runtime).
- **M6** The isolated runtime advertised `references/research/`, `references/sources/`, `FIDELITY.md` and `validation/` that were not copied into it; the shipped skill does include `research/` and `FIDELITY.md`, but not `sources/` or `validation/`. The benchmark-narration lines in the casebook were also unprofessional.

**Minors:** stale "29 cards" intro; undefined Medium/Medium-High grades; circular C38 credibility note; C38 end timestamp ~11 seconds short; C39 called a "post" when the source says video plans; C36 "announcement was late" vs final selection; C03 quote normalized beyond punctuation; voice.md formatting and an unverified "60 seconds" line; Bilibili block not in the auditor's archive (it is in the independent scout's captured transcript in the local working archive).

**Post-test corrections (in the public tree, NOT counted in 82.83).** After scoring, root corrected M1–M6 and most minors: swapped the C16/C17 index rows; rewrote C16's pointer and added the Zemil essay citation; rewrote C36 with the community-post quote and correct attribution, fixed "final selection was late"; removed quote marks around the C34 paraphrase and relabelled its credibility; corrected C37's actor-experiment attribution and added Dwarkesh 2023; softened the "not amazing" rule to "reaches for fun/joy/love/delight more than…" with "kind of amazing" acknowledged; updated the casebook intro to 39 and removed holdout/benchmark meta-references; added credibility definitions; fixed C38 timestamps and credibility note; changed C39 to a video plan; corrected C03's captured wording; removed the unverified "60 seconds" line and fixed voice.md hygiene/source wording; changed the catalog working-archive note. The **tested** runtime is the frozen local copy whose hashes are below (not redistributed). The **current public** runtime hashes differ; source/structure were **not** re-scored, and the public version's static quality is likely higher than 11+12 but is not claimed as part of the 82.83.

---

## 7. Attribution correction from v1 (separate from v2 scoring)

Two v1 misattributions were found and corrected: the "greatness of others" line was host Brady Haran's, not Grant's; the "AI is a super depressing topic" line was host Freya Holmér's, not Grant's. Both are corrected in C24, C29, the research dossiers, the deep map, the holdout record and `08-supplement-v1.1.md`. The v1.0 validation artifacts are preserved as the historical 79 record; they are not rewritten. The v1 score is not recomputed. This correction did not affect the v2 holdout gold (H2-03 uses Grant's verified "Yeah, I feel that…" reply and his own insecurity lines).

---

## 8. What this round established, and what it did not

**Established.**
- Replacing the memory fallback with a pull-first, calibrated-memory rule and leading with the card's answer changed behavior on unseen questions: no load-bearing invention in the skill arm across six items, two clean non-recollections, one false premise corrected, one members-only post declined, and a 10/10 on the now-public old holdout (contaminated) vs 5/10 in v1.
- A two-lane boundary format fixed the v1 B1 single-disclaimer failure at the structural level: multiple claim-specific markers, a hinge, and an explicit standing limit. It did not make Q1 short or principle-sized; that remains the next boundary fix.
- The voice rules reduced consultant/assistant cadence enough to widen the blind style gap to 4.5 points, though the skill's absolute style score stayed at 17.
- Grounded task performance is still the skill's strongest suit: 15–33 concrete record-level items vs 0–1 for bare across two tasks and two judges, zero judge-confirmed fabrication, and useful disclosure of limits.

**Did not.**
- It did not make the skill sound like Grant at 18–20; 17 is flat. The runtime is still long, and some answers still reach for neat antitheses.
- It did not make boundary answers strong: 17/20, with Q1 padding/platform, Q4 ordering and Q5's hedged truth verdict. PASS with a caveat, not STRONG PASS.
- It did not keep the static scores clean after adding ten cards. The audit's 6 material findings cost 7 points; the corrected public tree has not been re-tested.
- It did not meet the pre-registered 85.00 PASS bar. 82.83 is PARTIAL: above 79, not the 89–90 the interaction numbers alone would suggest, because the audit counts.
- It did not test real Claude Code/Codex/Cursor/Gemini/OpenCode/Copilot runtimes beyond the standard `skills` CLI install/discovery; it did not run a per-component ablation; it used two models, not a broad cross-vendor set; six and five items are small samples.

---

## 9. Runtime hashes and reproduction

**Tested runtime (score belongs to these files; frozen local copy, not redistributed; hashes also in `validation/v2/run-manifest.json`):**

| File | SHA-256 |
|---|---|
| `SKILL.md` | `2171e19a5a11053dad8fd7c2aaa87bcf2f2f808586a2b38bbb7fdcfabef73fc0` |
| `references/casebook.md` | `e7eb96e758623a125e7b26059a2fae49cdad23ab584a4a53107fc31b71551849` |
| `references/voice.md` | `4502970dd1d9ae2e8220d4e2088f1c19c802bd60425d7004283439de675ea0ee` |
| `references/catalog.md` | `53d4a3a741faa99e5976c23aaeec7e7a4a62c40d022b7b5ab4cd5cc37e574cb1` |

**Current public runtime after post-test corrections (NOT re-scored):**

| File | SHA-256 |
|---|---|
| `SKILL.md` | `a67cf1ca6ef84c7d7fbbd529e823f2510462c05fc313c38a23580c89c29622e6` |
| `references/casebook.md` | `2c2cada2f46fa2f24dd68aaf22f0b0d750175fcf0fbcfc8998d68bf9e40321f5` |
| `references/voice.md` | `cda1c025d4ad2582f3a57e9af83fbacd804449a360bf32071a5d0fa1e002e48e` |
| `references/catalog.md` | `3def2de2307541e210e129c2b968f1fb1ef26e47f150e80c0d3c2b8e129b4fb7` |

**Where the record lives.**
- Protocol and deviations: `validation/v2/preregistration.md`, `validation/v2/DEVIATIONS.md`
- Sealed-then-unsealed holdout, tasks, boundary: `validation/v2/holdout.md`, `tasks.md`, `boundary.md`
- Answers: `validation/v2/answers/` with arm mapping in `validation/v2/KEY.md`
- Judge reports: `validation/v2/judges/` (J1b, J2b, ADJ, L1, R1, S1, S2, B1, B2, T1, T2, X1); pilot reports in `validation/v2/pilot/`
- Independent audit: `validation/v2/audit.md`
- Machine-readable totals: `validation/v2/scores.json`
- v1.0 archive: `validation/` (untouched), copy of old scorecard at `validation/v2/v1-FIDELITY.md`

*Validation completed 2026-12-22. The score is for the tested v1.1 candidate runtime, not for the post-test corrected public tree and not for Grant Sanderson.*

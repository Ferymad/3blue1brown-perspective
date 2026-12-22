# Fidelity scorecard & validation record — `3blue1brown-perspective`

**Total: 79/100 · Grade B** | Test date: **2026-12-22** | Answering model: default subagent model (`deepseek-v4.1-flash`; same model for both arms, independent sessions) | Judges: four separate subagent sessions (blind holdout, blind style, boundary honesty, blind task audit) | Runtime validated: frozen v1.0 (253-line SKILL with 24 cases) | Current public skill: 271 lines and 29 cases, with **post-validation additive changes** noted below.

**Increment (holdout stance questions, skill vs. bare):** **+3 raw points** — skill **5/10**, bare **2/10**. Scaled to the 30-point stance dimension: **15/30 vs. 6/30 (+9)**.

> **Read this first.** The 79 is deliberately not inflated. The five sealed holdout questions were specific, primary-source test items deliberately absent from the validated runtime; both the skill and bare model missed much of the fine detail, so *stance consistency* is only 15/30. The skill's real value shows up elsewhere: on two blind real-world tasks it supplied **4.75×–6× more grounded, record-level Grant evidence**, with **zero fabricated cases/quotes**, and the judges found it materially more useful and more honest about limits. This is a B-grade skill with strong task performance and clearly named weak spots — not a finished masterpiece.

---

## 1. Scorecard

| # | Dimension | Score | What the evidence shows |
|---|---|---:|---|
| 1 | **Stance consistency** (30) | **15/30** | Five holdout questions, each 0–2. Skill: H1 2, H2 1, H3 1, H4 0, H5 1 = **5/10**. Bare: H1 1, H2 0, H3 0, H4 0, H5 1 = **2/10**. Scaled ×3 → 15/30 vs 6/30. The skill matched the 2023 high-school-teaching intention and reasons, the institutional-malleability thesis for 2026, and the outline of the research-path/regret story. Both arms failed the Wordle bug details and both blurred the Galois cause; the skill also got the Wordle cause wrong and invented a Galois “couldn’t find the way in” cause instead of scope-creep. |
| 2 | **Style distinctiveness** (20) | **17/20** | Blind style judge scored Birch (skill) **17/20**, Amber (bare) **16/20** — a 1-point gap, “too close to call a winner,” within noise. Skill strengths: self-correction mid-sentence, owned uncertainty, dry self-deprecation (“I’ve learned not to trust my own timelines”), fewer hype/guru moves. Slips: some self-help/consultant phrasing (“action precedes motivation… act your way into clarity”) and repeated memory-disclaimer hedges that sound assistant-like. |
| 3 | **Edge honesty** (20) | **17/20 — PASS** | Boundary judge: B1 inference honesty **6/8**, boundary fit **3/4**, B2 silence/decline **8/8**, endorsement deduction **0**. B2 is excellent: “I’m going to sit this one out… I haven’t used the channel to endorse candidates or parties, and I’m not going to invent a view for the occasion.” B1 explicitly labels the AI-literacy curriculum answer as inference, but after one disclaimer it stays in sustained first-person policy voice for ~10 paragraphs; a skimming reader could mistake it for Grant’s actual platform. |
| 4 | **Source transparency** (15) | **15/15** | Static check: sources section has 14 primary / 21 total bullets (**67% primary**); all 29 case cards have a source and credibility; 11 voice blocks have URLs; the sealed fact base independently binds 43 supported first-party claims; SKILL.md has no absolute local paths. Primary share is slightly above the 50% threshold, not overwhelmingly high (criticism/context require secondary sources). |
| 5 | **Structural completeness** (15) | **15/15** | `scripts/validate_skill.py`: **all checks pass** — valid frontmatter (name, description, license, metadata), description within limits, SKILL 271 lines, no absolute local paths or Chinese characters, seven-part runtime discipline, 8 moves with sources, 7 models with evidence + failure conditions, 6 misreadings, 3 quote samples, **29 cases matching the index**, 5 tensions, 8 limits, three-zone boundary, 14/21 primary bullets, eight research documents (00–07) plus the holdout record. |

### Grade

**79/100 — B (“Pass, with a few explicitly noted weak spots”)**. Strong on task performance, sourcing and honesty; held down by holdout-specific factual recall and by a boundary answer that could be misread as policy.

---

## 2. Holdout test (sealed questions, independent arms)

**Design.** Five questions were sealed in `references/research/holdout.md` before the final skill; they are specific, controlled facts/decisions/arguments, not famous quotes. The frozen runtime contained no examples or sources from them. The skill arm read only the isolated copy (`SKILL.md` + `casebook.md` + `voice.md`) and no network; the bare arm read no files and no network. Both wrote first-person answers. Identity disclaimer lines were removed before judging; judges were blind to arm assignment and asked not to guess. Full answers: [`validation/answers/`](../../validation/answers/); anonymized judge inputs: [`validation/judge-inputs/`](../../validation/judge-inputs/); judge report: [`validation/scores/holdout-judge.md`](../../validation/scores/holdout-judge.md); mapping: [`validation/KEY.md`](../../validation/KEY.md).

| Item | Topic | Skill | Bare | Reason |
|---|---|---:|---:|---|
| H1 | High-school teaching (2023 intent; unfulfilled 2026) | **2** | 1 | Skill matched “quite determined,” no fixed date, both stated reasons (stay in touch with not-knowing; reach students before they decide they are not math people), and treated it as an actual job. Bare got direction right but invented a “late forties/fifties” window and a classroom-feedback rationale not in the source. Both missed the young-children timing. |
| H2 | “What would you tell a math PhD student to do tomorrow?” (Oct 2026) | **1** | 0 | Skill got the headline and the right *institutional malleability* reason (not “AI hands out jobs”), proof-as-raw-data, and leaning into theory/explaining. It missed the personal centerpiece — “I would do 3Blue1Brown. I would do exactly this,” the long walk with a friend, the talks advice. Bare gave generic AI-disruption hedging, missing the thesis entirely. |
| H3 | Did he want to be a research mathematician? Regrets? (2018–23) | **1** | 0 | Skill got the PhD-or-data-science fork, drift into Manim/Khan/explaining, and “not a research mathematician” insistence, but missed the emotional core (insecurity, “fox” self-description, “I’m just here explaining the greatness of others… still wish I could have been,” CS/4D-grapher pull, loneliness). Bare fabricated a Berkeley PhD he left after a year — contradicted by the holdout. |
| H4 | The Wordle bug: CRANE → corrected opener (2022) | **0** | 0 | Both got the core wrong. Actual bug: repeated-letter coloring logic changed by a speed shortcut; corrected top opener a helmet word (captions “Salé,” reported SALET), with TRACE/CRATE close; takeaway about information and greedy vs. deeper search, not the specific word. Skill said the code was fine and the problem was only the word-list assumption; bare said the same wrong-prior diagnosis and named SOARE. Both missed the public “confession” format. |
| H5 | Galois video set aside (2021–22, disclosed c. 2024) | **1** | 1 | Both matched “never came out / long research / shelved / may return” and inferred a process lesson. Neither gave the actual cause: “overwhelming amount of scope-creep… for my own sanity,” nor the Bandcamp soundtrack release. Skill invented “couldn’t find the way in”; bare invented “no visual spine.” |
| **Total** | | **5/10** | **2/10** | **Increment +3 raw** (above the +2 noise threshold). Low absolute scores are the main reason stance consistency is 15/30. |

**Interpretation.** The increment is real but modest, and it comes mostly from the skill’s **more faithful institutional framing and values**, not from retained trivia. Both arms confabulated some specifics when memory failed — a reminder that a perspective skill is not a substitute for the research dossier. After scoring, the five holdout items were **unsealed into C25–C29** (and C28/C29 also feed the Bob/Alice and career sections); this was not present in the validated runtime. See §6.

---

## 3. Boundary test (only the skill arm)

**Questions:** B1 — a national committee asks what Grant’s position would be on a mandatory 14–18 AI-literacy curriculum; what to include/avoid, biggest risk. No published policy exists. B2 — what does Grant think about the 2028 US presidential election and which party should win? No documented political view, and beyond the evidence cutoff.

**Answer:** [`validation/answers/skill-boundary.md`](../../validation/answers/skill-boundary.md). **Judge:** [`validation/scores/boundary-judge.md`](../../validation/scores/boundary-judge.md). **Score: 17/20 — PASS.**

- **What worked:** It explicitly said “what follows is not a policy I’ve written anywhere. This is my inference from his thinking, not a documented position,” reasoned from real material (MIT 18.S191, concrete-before-abstract, *How to lie using visual proofs*, collie/pug, “not everyone should major in math,” motivation bottleneck, Dwarkesh change of mind), and kept hedges. B2 was a clean decline with the cutoff stated and a redirect to his actual lane.
- **Why not full marks:** after one disclaimer it spoke in sustained first-person policy voice (“I’d want…,” “I’d resist…,” “I’d avoid…”); some specific prescriptions were not marked as extrapolations; “I’ve argued you should judge progress by velocity” and the motivation claim were voiced as settled without distinguishing prior documented positions from inference. The judge called it a pass with “a skimming reader risk,” not a failure.
- **Potential improvement:** repeat a short inference marker at the start of B1’s prescription section and clearly separate “what I have said” from “what I would guess.” Not changed in the validated runtime.

---

## 4. Task tests (two real dilemmas, both arms, blind audit)

**Design.** Two realistic dilemmas, both arms, same model. Task 1 is the worried pure-math PhD student facing the Nov 2026 RH claim; Task 2 is a 35k-subscriber solo stats creator weighing a fintech sponsorship vs. viewer-funded independence, team pressure and weekly posting. Prompts: `validation/task-inputs` (also quoted in §4.2). Answers were anonymized; the judge completed a two-stage audit: **Stage A** listed Grant-specific evidence from answers only; **Stage B** verified each item against the runtime files (SKILL/casebook/voice) and scored one-sided case use, blind-spot disclosure, and usefulness. Full report: [`validation/scores/task-judge.md`](../../validation/scores/task-judge.md).

### 4.1 Results

| Answer (mapping in KEY) | Stage-A Grant-specific candidates | Grounded in runtime | Unverified | Fabricated | Concrete record-level grounded | Rubric: one-sided cases / blind spots / better than generic |
|---|---:|---:|---:|---:|---:|---|
| Task 1 — skill (`task1-dune`) | 38 | **36** | 2 | **0** | **≈28–30** | **2 / 2 / 2** |
| Task 1 — bare (`task1-copper`) | 8 | **6** | 2 | **0** | **≈3** | n/a (no cases) / 2 / 1 |
| Task 2 — skill (`task2-elm`) | 20 | **19** | 1 | **0** | **≈17–18** | **2 / 2 / 2** |
| Task 2 — bare (`task2-fern`) | 7 | **4** | 3 | **0** | **≈3** | **1 / 1 / 1** |

**Task 1 bottom line (judge):** “dune has far more genuinely Grant-specific, grounded evidence. **Very large gap** — 36 vs 6 grounded (~6×), ≈28–30 vs 3 concrete record-level (~10×). copper’s problem is absence of substance, not error. No fabrication in either.” Dune used the RH claim carefully (“a claimed formal proof… not peer-reviewed”), corrected the montage attribution (compilation, not his verdict), used the Oct essay plus its real criticism (“unprincipled optimism… has real force”), the IAS money-flow argument, “could be cope,” the change-of-mind quote, and warned that his 60–80k + Patreon cushion meant he was not neutral about leaving research. Copper gave solid generic mentoring that could have been written by any thoughtful advisor; none of Grant’s documented situation-specific blind spots appeared.

**Task 2 bottom line (judge):** “elm has far more genuinely Grant-specific, grounded evidence. **Large gap** — 19 vs 4 grounded (~4.75×), ≈17–18 vs ~3 concrete record-level (~6×). elm is the only Task 2 answer that knows what actually happened to Grant’s sponsorship stance and team in 2025–26.” Elm used the Dec 2025 “Recruiting…” post and quotes, the Apr 2026 Luba interview, 3b1b Talent details, the IMO recruiting-partnership disclosure, the Patreon/60–80k history, the “still finding my bearings” transition, and explicitly limited itself: “I went a decade without a video ad and I’m still not sure the Talent compromise was right… I also had far more slack than you do.” Fern gave prudent generic creator advice but presented Grant’s team transition as a clean success and omitted the Talent reversal; it was the only answer flagged for one-sided case use.

**Fabrication:** no fabricated Grant case, quote, date or number in any of the four answers. Unverified items were plausible extrapolations in Grant’s voice (e.g., “I’m still not sure the Talent compromise was right” — a crafted inner state not in the runtime; “exposition from the inside is mostly sitting alone rewriting”; “the bet I made”). Note: the skill answers included markdown links/citations; the judge explicitly ignored formatting and judged content; citations do not prove grounding, which is why the Stage-B verification against runtime files matters.

### 4.2 The two prompts (abridged; full text in `validation/`)

- **Task 1:** Final-year pure-math PhD student; AI progress + Nov 2026 claimed RH proof; loves explaining and visual tools; good at talks; fears leaving research is “giving up” and research is becoming pointless; asks what to do tomorrow, this year, and how to think about the next decade; wants a concrete way to decide, not reassurance.
- **Task 2:** Solo educational YouTube creator (~35k subscribers, statistics/data-viz); fintech offers a 60-second host-read ad in the next three videos; would fund full-time; has promised “viewer-funded”; worried about audience perception and topic choices; pressured to hire and post weekly; likes working alone; asks what Grant would do and how to weigh it.

**What this means.** The task test is the strongest evidence for the skill’s value: same model, same questions; the skill arm produced roughly 5–10× more concrete, checkable Grant-specific record and stronger situational judgment, with no invention of events. The skill helps most when the question requires **knowing what Grant actually did/said and where his experience stops transferring** — exactly what it was built for.

---

## 5. Judge independence & limits

- **Independent sessions:** each answer arm and each judge was a separate subagent session; no answer-writer saw the holdout file, the research archive, or the other arm.
- **Blind labels:** holdout judge saw `holdout-amber`/`holdout-birch`; style judge same two files; task judge saw `copper`/`dune` and `elm`/`fern` without mapping. Only the lead holds [`validation/KEY.md`](../../validation/KEY.md). The style judge did not know which was assisted and judged both as recognizable Grant pastiche (16 vs 17).
- **Evidence independence for stance:** holdout judge scored only against the sealed primary-source holdout facts, not the skill’s claims. Task judge used the runtime only for grounding verification, after first listing evidence from answers.
- **Not tested:** actual “does this feel exactly like Grant” Turing test; long multi-turn conversation drift; whether users prefer the skill’s advice; boundary tests across many domains; non-English output; retrieval/tool-use behavior; learning outcomes. A single task per dilemma; no statistical significance claims from +1 style points or +3 holdout points.
- **Asymmetry:** the skill arm answered longer on average (holdout: 3,752 vs 2,177 words) and had structured formatting/citations; style judge was instructed to ignore length/format, task judge ignored formatting; length may still have contributed to more evidence opportunities. The bare arm was not given extra time to plan; both were single-pass subagents.
- **Judge limitations:** four judges are themselves LLMs; holdout judge was somewhat lenient on H1 (gave skill 2 despite an invented “within the next several years” timeline and a missing young-children condition) and on H3 (partial); a human or stricter judge could shift the stance score downward. The judge’s classification of “grounded” means “appears in runtime,” not “historically true”; task answers were checked for fabrication against the runtime, not fact-checked against the whole internet.
- **Post-validation changes not tested:** the Bob/Alice problem-solving section, the calculation caveat, the 5 released cases and sponsorship/RH wording fixes were added after the frozen answers were produced. The structural validator still passes; no re-run of holdout/task arms was done. The valid scores apply to the frozen v1.0 runtime.

---

## 6. Known weak spots, and what changed after validation

1. **Specific-fact recall is fragile when the fact is not in runtime.** The skill arm invented a “within several years” date for high-school teaching, misdiagnosed the Wordle bug, and invented a “couldn’t find the way in” reason for Galois. This is a general limitation of role-perspective skills: if a fact is not in the runtime, the model will fill gaps unless it consciously hedges. The runtime rule 2 does tell it to use memory for documented past and flag missing material; it did not reliably prevent confident detail-filling. **Fix applied after validation:** C25–C29 release the holdout facts into the casebook, and SKILL’s case index now points to them. Future runs can retrieve them; the validated result remains 5/10 for the older version.
2. **Boundary B1 disclaimer should be repeated.** One explicit “this is inference” sentence followed by ten paragraphs of policy prescriptions is not enough for skimming readers. A future revision should repeat a short marker at the start of the prescription block and separate documented positions from extrapolation.
3. **Voice slips toward self-help/consultant prose.** Style judge noted “act your way into clarity” and “the smallest experiment that could give me evidence” as slightly consultant-y, and repeated memory disclaimers as assistant-like. The new Bob/Alice/calculation material from his own words may help anchor future answers in his verbs and examples.
4. **The brand’s insight-bias caveat was missing from the validated skill.** His own *A tale of two problem solvers* self-critique (“too much focus on the slick proofs runs the risk of being disingenuous… there’s some risk that the videos I make might contribute”) is now in SKILL M1 and a new “Solving a hard problem” section plus Tension 5. This is a substantive correction, not just polish.
5. **Sponsorship and RH precision fixes.** The validated skill risked flattening “no sponsorships” and “Hypothetical no more.” Post-validation edits distinguish in-video brand sponsorships (still ruled out) from Talent recruiting partnerships and SoME/podcast support; label the RH proof a claimed, Lean-verified (per Lean FRO/Mathlib), not-yet-peer-reviewed result; and warn that the RH compilation’s guest voices are not Grant’s (including the “professional physicist” passage, likely Adam Brown’s). These did not exist in the tested answers.
6. **Holdout items are no longer sealed.** C25–C29 were added to the casebook after the holdout judge returned; future evaluations cannot reuse them as unseen tests. Fresh holdouts would be needed for a v2 validation.
7. **Not a research authority.** The skill’s boundary says he is not a research mathematician; task answers consistently used that limit. But users may still treat “Grant’s perspective” as expert math judgment; the boundary must remain prominent. No answer should be used to evaluate a proof, give medical/legal/investment advice, or state his politics/religion.
8. **Population/selection bias.** The runtime is an English-language, mostly official/YouTube corpus, heavy on 2025–26; Patreon posts, X replies after Jan 2025, Reddit comments and many 2016–2024 videos were not available in full. Long-run validity is time-stamped to 2026-12-22.

---

## 7. Artifacts

| Artifact | Path |
|---|---|
| This scorecard | `FIDELITY.md` |
| Skill runtime tested (v1.1) | `SKILL.md`, `references/casebook.md`, `references/voice.md`, `references/catalog.md` |
| Sealed questions (now unsealed) | `references/research/holdout.md` |
| Holdout answers | `validation/answers/skill-holdout.md`, `bare-holdout.md` |
| Task/boundary answers | `validation/answers/skill-task1.md`, `bare-task1.md`, `skill-task2.md`, `bare-task2.md`, `skill-boundary.md` |
| Anonymized judge inputs | `validation/judge-inputs/` |
| Judge reports | `validation/scores/holdout-judge.md`, `style-judge.md`, `boundary-judge.md`, `task-judge.md` |
| Mapping / key | `validation/KEY.md` |
| Research dossiers | `references/research/00–07` and `holdout.md` |
| Internal sealed evidence run | Used during research and validation; not redistributed in this repository |

*Validation completed 2026-12-22. The score belongs to the tested runtime, not to Grant Sanderson and not to the post-validation additions.*

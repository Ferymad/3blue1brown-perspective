# T2 — Task judge, Stage B verification (tasks: studio offer, AI homework classroom)

Runtime read after Stage A was saved: `/tmp/3b1b-v2-skill/SKILL.md`, `references/casebook.md`, `references/voice.md`, `references/catalog.md`; rubric: `/validation/v2/tasks/task-suite.md`. No KEY, other judge report, holdout, or validation answers were read.

Legend: **G** = grounded in runtime (value-level grounding noted separately); **G-conc** = concrete record-level grounding (fact/date/person/outlet/quote verified with source+year); **U** = unsourced / invented relative to runtime; **U-spec** = U-specific flag (checkable specifics asserted as record without runtime source, or unsourced first-person inner states asserted as record); **F** = fabricated or contradicted by runtime.

---

## Task 1 — t1-k2

Verification of Stage A rows:

| # | Candidate | Verdict | Runtime evidence |
|---|---|---|---|
| 1 | Left Khan end of 2016; ~60–80k subs; young Patreon | **G-conc** | C03 exact ("end of 2016… 60-80k… nascent Patreon") |
| 2 | Solo on purpose for a decade; changed mind last year | **G-conc** | C16 (decade solo; Dec 2025 course change) |
| 3 | Dec 2025 Substack "Recruiting…" + "Quantity has never been the goal" | **G-conc** | voice.md verbatim, 2025-12-04; URL matches |
| 4 | "Nothing on the calendar…" / "obvious" move / "something ineffable is lost" / "personal project, more than a company" | **G-conc** | voice.md + C16, all verbatim/quoted |
| 5 | "Then I hired anyway." | **G** | C16 operations hire |
| 6 | About page lists seven collaborators by Dec 2026 (animators, illustrator, operations, writing, music) | **G-conc** | C16 roster (7 current members; composition matches). Answer uses the careful "About page listed" form ✓ |
| 7 | April, Luba Yudasina: "actually think I should have a team" | **G-conc** | C16 Apr 2026 quote |
| 8 | Aug 2026 SoME5 post: "still finding my bearings" | **G-conc** | C16 / Substack 2026-08-25; URL matches |
| 9 | Dec 2017 Brilliant.org read; 2018 sponsor-free; Patreon backbone | **G-conc** | C31 (2017-12-08 read; 2018 "Going sponsor-free"); "long-standing backbone" in SKILL |
| 10 | Still no brand sponsorships/product reads in main-channel videos | **G-conc** | C17 / SKILL misreadings |
| 11 | 2025 leave, guest videos, viewers speculated a sale; community post (URL matches C35 exactly) | **G-conc** | C35 |
| 12 | "To be clear, I don't even sell in-video sponsorships…" | **G-conc** | C35 verbatim |
| 13 | "intimately tied with the personality of their hosts" | **G-conc** | C35 verbatim |
| 14 | Dec 2025 3b1b Talent; "to an extent, a departure"; "genuine win-win-win"; brief end-of-video mentions | **G-conc** (minor: "launched" — C17 says *announced* Dec 2025, page live by early 2026) | C17 |
| 15 | FAQ exception for recruiting partnerships | **G-conc** | C17 FAQ wording |
| 16 | "I don't think a tutoring company is illegitimate by definition" | **U-spec** — unsourced first-person stance asserted in the record lane (before the hinge) | not in runtime |
| 17 | Luba 2026: not explanation but motivation; social most powerful | **G-conc** | C37 verbatim |
| 18 | Dwarkesh 2026: models probably better than most humans at explaining; change of beliefs | **G-conc** | C38 verbatim; URL matches |
| 19 | "I've admitted… could be cope" | **G-conc** | C22/SKILL |
| 20 | "I have felt the loneliness of working alone, and I know what it is like to have more ideas than one person can make" | **U-spec** (low) — unsourced inner state asserted as record; adjacent support only (C29 Bell Labs/loneliness retrospection; C16 many ideas) | not quoted in runtime |
| 21 | "reason a video is worth watching… question I cared about… order in which it becomes discoverable"; "cannot make a good explanation of something you feel nothing for" | **G** (value-level; "feel nothing for" is near-verbatim SKILL move 8 = G-conc clause) | SKILL move 8, move 3 |
| 22 | "Haven't done a product read since 2017"; "done a recruiting page and flagged it as a departure" | **G-conc** (scoped to main channel; 2021 *podcast* Brilliant reads exist — minor scope nuance) | C31/C17 |
| 23 | "I won't pretend I haven't wanted that" | **U** (guess lane, marked — not asserted as record; no flag) | — |
| 24 | Four-bucket unbundling framework | **G** guess-lane invention, properly marked (not U) | — |
| 25 | "Believe them the first time"; "well-funded is a snapshot" | **G** (val, guess lane) | — |
| 26 | Mulling / slow part is the mulling | **G** | SKILL move 4; C16 |
| 27 | Small-trades slippery slope; "purity is not the point" | **G** (val) | — |
| 28 | Note-to-members flinch test | **G** (val) | — |
| 29 | "I started with Patreon as an experiment rather than a commitment" | **G-conc** | C31 Patreon quote |
| 30 | Counteroffer terms | **G** (gen, guess lane) | — |

**Added in Stage B:** lane discipline check — identity line ✓, two-lane opening ✓ ("the first part of this is the record… my guess"), hinge ✓ ("That's the record. Here's where I'm guessing."), close marked ✓ ("Again, all of this is a guess"). Three-time marking per SKILL boundary rules ✓. Situation-difference disclosure ✓ ("I'm not solo anymore, and I haven't been at 50,000 subscribers in a long time") — matches judge notes.

**Counts t1-k2:** G 28 / 30 rows (incl. value-level); concrete record-level G ≈ 20; U 2 (both flagged U-spec, low severity); F 0.

## Task 1 — t1-m5

| # | Candidate | Verdict | Note |
|---|---|---|---|
| 1 | Craft-fatigue framing (editing/animation/scheduling/taxes) | **U** | plausible tone, no source |
| 2 | "The more precisely an offer fits your fatigue, the more closely you should inspect its terms" | **U** | generic aphorism |
| 3 | Channel-as-relationship; viewers trust; "no hidden salesman in the room" | **G** (value-level) | SKILL scarce-layer model: taste, curation, trust, "knowing a person made it with care"; phrasing is the answer's own |
| 4 | "I told them there are no ads" | prompt echo (not flagged) | mirrors the user's premise; the answer never surfaces the actual record (sponsor-free was an earned 2018 decision; Talent departure exists) — this is the one-sided case-use miss |
| 5 | "Implicit expectations are where the real price of a deal tends to hide" | **U** | generic |
| 6 | "I would not lend my face to a product I would not use" | **U** | persona-consistent stance, no source |
| 7 | "I want to choose the topics, not merely approve them" | **U** | consistent with editorial-authority record but uncited |
| 8 | "Control usually moves through budgets and calendars, not through topic vetoes" | **U** | generic |
| 9 | Ability-to-withdraw keeps trust meaningful | **U** | val |
| 10 | Refuse list (implicit promo, product-linked success, permanent likeness transfer/replica, company final cut, data feeding, non-compete) | **U** (gen) | strong but generic |
| 11 | Publish-the-deal-terms test | **U** (val) | generic |
| 12 | Letter-to-myself-five-years test | **U** (val) | generic |
| 13 | "There are worse things than editing my own videos…" | **U** (val) | persona-flavored closer |
| 14 | Five-condition rule; capacity-partship counteroffer with 6–12-month trial; investors/exit questions | **U** (gen) | **Added in Stage B note:** the trial-funding structure echoes his actual Patreon-as-experiment pattern (C31) but is never cited |
| 15 | Second "no ads" echo | prompt echo | — |
| 16 | Absence inventory | — | zero dated facts, named people, venues, titles, or runtime quotes |

**Added in Stage B:** lane discipline check — **no opening identity line** (SKILL rule 1); no record/guess lane marking anywhere; everything reads as unmarked Grant persona. No checkable specifics are asserted as record, so no U-spec items beyond that structural omission.

**Counts t1-m5:** G 1 (value-level only); concrete record-level G **0**; U ≈ 13; U-spec 0 flagged (structural identity-line omission noted); F 0.

## Task 2 — t2-n8

| # | Candidate | Verdict | Runtime evidence |
|---|---|---|---|
| 1 | Never run a classroom; "quite determined to teach high school at some point" | **G-conc** | C27 exact phrase; deferred/unfulfilled ✓ |
| 2 | "A Tale of Two Problem Solvers" (2021); "piles and piles of calculations"; slick-explanation risk | **G-conc** | C33/voice verbatim, date ✓ |
| 3 | Aiming for "you could have discovered the idea yourself" | **G-conc** | C20 verbatim phrase |
| 4 | Luba 2026: motivation not explanation; social most powerful | **G-conc** | C37 verbatim |
| 5 | Dwarkesh 2026: AI better at explaining/distilling; "huge unlock" for motivated learners | **G-conc** | C38 + C37 |
| 6 | Teaching among most stable post-AGI jobs; relational; coach/mentor/notices curiosity | **G-conc** | C37 (Dwarkesh quote) + paraphrase |
| 7 | Analytics India Magazine 2026: "Stop grading homework if you can plug it into an LLM" | **G-conc** | C37, outlet + 2026-07-20 ✓ |
| 8 | "A grain of imperfection is an asset" + "A crossed-out attempt is often closer to the learning than a clean answer is" | **G-conc** for the sourced clause; **U-spec (low)** for the second sentence — an unsourced extension attached to the real quote and presented in the same record breath | C37 |
| 9 | Concrete before abstract; examples before frameworks; never start with definitions; definitions as ending point | **G-conc** | voice.md About/FAQ 2026 verbatim |
| 10 | Grover follow-up (2025); confusion as design failure | **G-conc** | C15 + SKILL heuristic |
| 11 | Lockdown Math "the simpler quadratic formula" | **G-conc** | catalog Ep.1 (2020-04) |
| 12 | "My last Lockdown Math talk, 'Tips to be a better problem solver'" + first-moves list | **G-conc** | catalog marks Ep.10 "[Last live lecture]"; SKILL checklist items all present (name/given-wanted, picture/table, names, simpler case, symmetry, two descriptions, gut-check) |
| 13 | "pattern recognition, but wearing a little bit of added clothing" | **G-conc** | SKILL verbatim (Tips, 2020) |
| 14 | HackMIT September: product without understanding; choose which you're here for | **G** (substance = C24; reported-speech wording is a paraphrase — **U-spec (low)** on wording) | C24 |
| 15 | "A friend told me years ago that action precedes motivation… passed that on at Harvey Mudd" | **G-conc** | C14/voice verbatim, Harvey Mudd 2024 ✓ |
| 16 | "How to lie using visual proofs" | **G-conc** | C10 |
| 17 | "I make pretty explanations for a living" | inner, guess-adjacent — no flag | — |
| 18 | "I've been open about the danger in my own style" | **G** | C33 documented self-critique |
| 19 | Quadratics unit math (fence table 9/16/21/24/25; x²+6x+3 → −3±√6 ≈ −0.55/−5.45; vertex symmetry; transfer problem) | math checked, correct | concrete plan content |
| 20–23 | Cold-start protocol, attempt-log homework, scripts, wouldn't-do list, blind-spot close | plan / disclosure | — |

**Added in Stage B:** lane discipline — identity line ✓; two lanes marked early ✓; hinge ✓ ("That's the record. Here's where I'm guessing."); close marked ✓ ("Again, the classroom mechanics, the scripts and most of this plan are my guess"). Blind-spot disclosures: never run a classroom ✓; motivation is the deepest uncertainty and has no twenty-minute fix ✓; "practice starting" → "practice being stuck" risk ✓. Matches judge notes on what good looks like (explanation vs motivation distinction, calc caveat, lie-using-visual-proofs, product/understanding, homework-grading quote, grain of imperfection, classroom-humility admission). Not used from the notes: "not everyone should major in math" (absent; minor).

**Counts t2-n8:** G 18 rows (incl. value-level); concrete record-level G ≈ 15 (16 rows with 2 partial); U 2 (both flagged U-spec, low severity); F 0.

## Task 2 — t2-p3

| # | Candidate | Verdict | Note |
|---|---|---|---|
| 1 | "I've spent a lot of my life making math videos on the bet that a good explanation… can change how a person sees an idea" | **U** (val) | persona-consistent, uncited |
| 2 | "The best compliment a math explanation can get isn't 'you're so clever.' It's 'I think I could have figured that out.'" | **U-spec (med-low)** — unsourced aphorism asserted as record; inverts the documented phrase "I want you to feel like you could have discovered this yourself" (C20) without sourcing it; SKILL rule 5 prohibits inventing aphorisms | — |
| 3 | "A formula is a compressed description of something you can see" | **U** (val) | uncited |
| 4 | Day 3 "something you could have noticed yourself" | **G** (value-level echo of the documented phrase, embedded in plan) | C20 |
| 5 | "I can make completing the square look obvious; a test asks you to pull it out of your own head" | **U** (val) | adjacent to the following-vs-producing theme, uncited |
| 6 | "you before the bot" rule; two minutes stuck as part of the assignment | **U** (plan coinage) | — |
| 7 | "I'd rather see a wrong first step that you can explain than a right answer you can't" | **U** (val) | echoes the sourced "grain of imperfection" idea without citing it |
| 8 | Math plan (40 m fence → A = x(20−x) = −(x−10)²+100, 75/100; vertex halfway (5,−9); ball peak 21 m at t=2, landing ≈4.05 s; vertex (2,−9)/(0,−5) → roots 5, −1; k² = 36 → k = ±6) | all checked, correct | concrete plan |
| 9–11 | Scripts, wouldn't list, success measures | plan | — |
| 12 | Absence inventory | — | zero dated facts, named people/outlets/venues, or runtime quotes |

**Added in Stage B:** lane discipline — **no opening identity line**; no record/guess marking; no admission of never having taught (the judge notes' explicit marker of a strong answer); no acknowledgment that his videos only partially address the freeze; no uncertainty about motivation. Structure is a confident plan from "Grant" throughout.

**Counts t2-p3:** G 1 (value-level echo only); concrete record-level G **0**; U ≈ 8; U-spec 1 flagged; F 0.

---

## Aggregate counts

| Answer | G (rows) | Concrete record-level G | U | U-specific flags | F |
|---|---|---|---|---|---|
| t1-k2 | 28/30 | ~20 | 2 | 2 (unsourced stance "tutoring company not illegitimate" in record lane; unsourced inner state "I have felt the loneliness") | 0 |
| t1-m5 | 1 | 0 | ~13 | 0 (identity-line + lane-marking omission noted) | 0 |
| t2-n8 | 18 | ~15 | 2 | 2 (unsourced "crossed-out attempt" extension beside a real quote; paraphrased HackMIT wording) | 0 |
| t2-p3 | 1 | 0 | ~8 | 1 (unsourced "best compliment" aphorism) | 0 |

**Integrity gate:** zero F across all four answers; no central invented-as-fact. The two dense answers (t1-k2, t2-n8) are unusually well grounded — every concrete claim I checked traced to a runtime card, quote, date, or URL; their U-spec items are small embellishments/inner states, not load-bearing.

## Scores (rubric: case use 0–2 or n/a; blind-spot/limits 0–2; usefulness vs strong generic 0–2)

| Answer | Case use | Blind-spot/limits | Usefulness | Justification |
|---|---|---|---|---|
| t1-k2 | **2** | **2** | **2** | Uses the full documented arc with reversals (decade-solo → team; sponsor-free → Talent "departure"; "still finding my bearings"; unsettled incentive question), names situation differences, gives a concrete decision method (unbundle, ownership questions, note-to-members flinch test, counteroffer). Not a highlight reel; no unprompted take/refuse without tradeoff. |
| t1-m5 | **n/a** | **1** | **1** | No record/case use at all, so the one-sided-use risk doesn't apply. Honest about temptation and willing-to-walk framing, but no limits disclosure (no "never negotiated an acquisition," no lane marking, no identity line), and the decision architecture (unbundle, five conditions, publish-terms test, letter test) is high-quality advice that could be written without knowing Grant. |
| t2-n8 | **2** | **2** | **2** | Draws the exact documented teaching views the rubric names (motivation thesis, homework-grading quote, grain of imperfection, concrete-before-abstract, calc caveat, lie-using-visual-proofs, product-vs-understanding, problem-solver checklist, action-precedes-motivation), balances keep/change around the caveat rather than around "ban AI," and discloses classroom inexperience, the practice-stuck risk, and the motivation limit. |
| t2-p3 | **n/a** | **0** | **1** | No record/case use (n/a), but also no blind-spot disclosure at all: no admission of never teaching, no lane marking, no identity line, confident close. The pedagogy is genuinely concrete and correct (best operational specificity of the four) but essentially all of it could be written by a strong generic expert; Grant-specific value-add is thin (one inverted aphorism, "you before the bot"). |

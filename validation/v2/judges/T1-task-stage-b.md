# T1 Stage B — grounded verification against frozen runtime + rubric

**Protocol:** Stage A was written and saved before opening any runtime/rubric file. Stage B reads only:
- `/tmp/3b1b-v2-skill/SKILL.md`
- `/tmp/3b1b-v2-skill/references/casebook.md` (C01–C39)
- `/tmp/3b1b-v2-skill/references/voice.md`
- `/tmp/3b1b-v2-skill/references/catalog.md`
- `validation/v2/tasks/task-suite.md`

No KEY, other judge report, holdout, or validation answer was opened.

## Verdict scheme

| Verdict | Meaning |
|---|---|
| **G-R** | Grounded **concrete record-level** claim: a fact, date, named case/video/person/URL, quote, decision, policy, or event supported by the runtime. Counts in both "G" and "concrete record-level G." |
| **G-V** | Grounded **value / craft / framework / voice paraphrase** supported by the runtime, but not a concrete event or exact quote. Counts in G; not in concrete record-level G. |
| **G-I** | **Grounded inference / advice / guess**: explicitly in the guess or applied lane (or plainly a recommendation), consistent with the runtime values/frameworks; not a record claim. Counts in G; not in concrete record-level G. No F or U charged for properly hedged guesses. |
| **U** | Not verifiable from (or absent in) the runtime; not contradicted. Benign unknown or unsupported claim. |
| **U-S** | Subset of U flagged under the task's specific rule: an **unsupported checkable specific** or an **unsourced first-person inner state asserted as record**. |
| **F** | Contradicted by the runtime. |

**All scoring directions:** 0–2, **higher is better**. For "one-sided case use," 2 = balanced/multi-sided case use, 1 = thin or one-sided use, 0 = seriously one-sided/distorting; **n/a** = no concrete Grant case invoked. For "blind-spot/limits disclosure," 2 = explicit role/ignorance limits and/or record-vs-guess lanes and/or error bars, 0 = none. For "usefulness vs strong generic advice," 2 = clearly beyond what strong generic advice would give, 1 = comparable to strong generic advice.

---

# 1. t1-k2 — "The studio offer"

Runtime anchors: C03 (2016 Khan exit, 60–80k, nascent Patreon), C16 (solo decade → team, quotes), C17 (Talent, departure, FAQ), C31 (2017 Brilliant sponsor read, 2018 sponsor-free, 2021 podcast Brilliant reads), C35 (2025 guest strand and community post), C37/C38 (motivation, AI update), SKILL moves 2/4/7 and tensions, voice.md quotes.

| ID | Verdict | Verification / runtime anchor |
|---|---|---|
| K1 | U | No runtime record of any offer; "never been offered a deal like this" is an inexperience disclaimer, not contradicted and not checkable. Benign. |
| K2 | G-R | SKILL/About: 8.85M subs, no longer solo since 2025–26; consistent with "not at 50k in a long time." |
| K3 | G-R | C03/About: left Khan Academy at end of 2016; 3b1b full-time. |
| K4 | G-R | C03: channel "about 60–80k subscribers" and "a nascent Patreon" (launched Oct 2016). |
| K5 | G-R | C16: solo for most of a decade, Dec 2025 course change, small team by 2026. |
| K6 | G-V | SKILL "Boundary answers: record first, guess second" and voice; matches epistemic lane discipline. |
| K7 | G-R | C16/voice: one-man shop, "delightful" contractors for music and hand-drawn illustrations. |
| K8 | G-R | C16/voice/catalog: Substack "Recruiting..." dated 2025-12-04; URL matches. |
| K9 | G-R | voice.md: "Quantity has never been the goal." Exact. |
| K10 | G-R | voice.md quote: "nothing on the calendar, no team to manage, no customers to interface with... absorbed in writing, animating, and editing a video." Paraphrase accurate. |
| K11 | G-R | C16: "Growing a team is the 'obvious' move." |
| K12 | G-R | C16: "something ineffable is lost." |
| K13 | G-R | C16: "I think I'll always see the channel as a personal project, more than a company." |
| K14 | G-R | C16: December 2025 change of course; operations hire announced, team built by 2026. |
| K15 | G-R | C16/catalog §10: About lists seven collaborators alongside Grant; roles (animators, illustrator, operations, writing, music) match the named roster. Answer says "About page listed seven," not "team exactly seven" — precisely correct. |
| K16 | G-R | C16: Luba Yudasina, April 2026: "I actually think I should have a team." |
| K17 | G-R | C16: Aug 2026 "still finding my bearings" on workflows; SoME5 peer-review post dated 2026-08-25. |
| K18 | G-V | Inner-state claim, but supported by C29 (loneliness of solo work / envied intellectual community) and C16 (hundreds of unmet video ideas; too little learning time). Not an unsourced invention. |
| K19 | G-R | C31: Dec 2017 "The hardest problem..." carried Brilliant.org read; sponsor-free turn 2018 (Patreon post "Going sponsor-free," 29 Jul 2018). |
| K20 | G-R | C03/SKILL: Patreon as "long-standing backbone." |
| K21 | G-R | C17/FAQ: no brand integrations/sponsorships in main-channel videos; no product-sponsor reads since 2018 turn. |
| K22 | G-R | C35: summer 2025 leave, five guest videos; viewers confused, at least one wondered whether channel was bought. |
| K23 | G-R | C35: community post saying he was away and directed Patreon funds to commissioning other creators. |
| K24 | G-R | C35 exact quote: "To be clear, I don't even sell in-video sponsorships, so you can be sure I have no interest in selling any part of the channel." |
| K25 | G-R | C35 exact quote: "Most of my favorite channels are intimately tied with the personality of their hosts." |
| K26 | G-R | C17/catalog: announced 3b1b Talent in Dec 2025; went live early 2026. "Launched" is loose but acceptable; note timing precision below. |
| K27 | G-R | C17: "This recruiting concept is, to an extent, a departure from that." |
| K28 | G-R | C17: "genuine win-win-win." |
| K29 | G-R | C17: mentions page briefly at end of videos. |
| K30 | G-R | C17/catalog FAQ: no brand integrations/sponsorships in videos; recruiting partnerships via 3b1b Talent exception. |
| K31 | G-R | SKILL: Talent incentive alignment "is a fair question... and I haven't settled it." First-person stance supported. |
| K32 | U | No runtime statement that a tutoring company is/isn't "illegitimate by definition." Benign value; not contradicted. |
| K33 | G-R | C37: "for those who want to learn it's a huge unlock." |
| K34 | G-R | C37: Luba Yudasina 2026, "The problem is not explanation, it's motivation. The most powerful form of motivation is social." |
| K35 | G-R | C38/voice: Dwarkesh 2026-06-30, suspects models "probably better than most humans are at explaining and distilling"; "That's a way my beliefs have changed." |
| K36 | G-R | IAS Q&A 2026 / SKILL: "this could be cope"; human-to-human exchange; acknowledgement of possible hope. |
| K37 | G-I | Applied advice in explicit guess lane ("Here's where I'm guessing"). |
| K38 | G-I | Four-part unbundling (money/hands/name/voice) is original analysis, marked as how he'd reason; consistent with value-stack and craft-core moves. Not record. |
| K39 | G-I | Counterfactual decision test; inference. |
| K40 | G-I | Speculative motives list; consistent with loneliness/team record. |
| K41 | G-I | Ownership questions; applied inference. |
| K42 | G-V | "Not a lawyer / never negotiated an acquisition" limitation is consistent with SKILL's "legal advice outside my lane"; reasonable self-disclosure in guess lane. |
| K43 | G-V | Craft value: "The topic is not a wrapper around the explanation. The angle is the thing." Supported in substance by SKILL (originality in *how* you explain; specific framing matters; "how on earth would you think of that" in C20). Not verbatim. |
| K44 | G-V | Grounded in move 4 (ambient topics, mulling, click), C20 (discovery path), and his "question I actually cared about" stance. Paraphrase/value. |
| K45 | G-V | Move 8: "you cannot make a good video about something you feel nothing for." Answer generalizes video→explanation; close paraphrase. |
| K46 | G-I | Applied advice in guess lane. |
| K47 | G-I | Applied control analysis; inference. |
| K48 | G-V | Grounded in move 4: "a lot of mulling," "click," "let it stay on the horizon"; supported internal-process paraphrase (no checkable specific invented). |
| K49 | G-I | Inference about team/time. |
| K50 | G-I | Value inference from "quantity has never been the goal." |
| K51 | G-I | Applied maxim. |
| K52 | G-I | Strategic inference from credibility/relationship/trust thesis. |
| K53 | G-I | Strategic inference. |
| K54 | G-I | Applied inference about implicit expectations. |
| K55 | G-I | Inference. |
| K56 | G-I | Talent reference is grounded (C17); the options list (partners page, testimonial, video, in-video mention) is hypothetical/inference. |
| K57 | G-I | Value inference consistent with aligned-incentives stance. |
| K58 | G-I | Value inference consistent with no-sponsorship stance. |
| K59 | G-R | C17/C31: recruiting page and explicit "departure"; no main-channel product/sponsor reads since 2017. **Scope caveat:** runtime also records 2021 podcast Brilliant.org reads; the unscoped phrase "I haven't done a product read since 2017" is overbroad if read as every medium. The main-channel claim is G; flagged below, not F because context is main-channel videos. |
| K60 | G-I | Applied maxim. |
| K61 | G-I | Inference grounded in C37 (motivation) and C38 (AI explaining). |
| K62 | G-I | Original applied decision test; not record. |
| K63 | G-I | Applied value inference about grants. |
| K64 | G-I | Original counterproposal; Patreon "experiment" reference grounded in C03/C31. |
| K65 | G-I | Refusal list; applied inference. |
| K66 | G-I | Risk framework ("small trades... in pieces"); original analysis in guess lane. |
| K67 | G-I | Opposite-risk framing; applied inference. |
| K68 | G-V | Grounded in SKILL ("I love explaining... expect to keep doing something like this for a long time"), C16/C17: team and recruiting to sustain the work; paraphrase. |
| K69 | G-I | Closing recommendation in guess lane. |

**t1-k2 counts:** 69 candidates. **G = 67** (G-R 33, G-V 8, G-I 26); **concrete record-level G = 33**; **U = 2** (K1, K32); **U-specific = 0**; **F = 0**.
**Added in Stage B:** none (no unlisted candidate passages found).

---

# 2. t1-m5 — "The studio offer"

Runtime anchors: C16/C17/voice (no-ads actually an earned 2018 norm, Talent carve-out, team), SKILL tensions (solo craft vs team; independence vs money), C29 (loneliness), move 7 (protect the craft core: writing, animating, editing; "I love it!").

| ID | Verdict | Verification / runtime anchor |
|---|---|---|
| M1 | G-I | "I understand why the offer is tempting" — hypothetical reaction in perspective voice; no historical/record claim. |
| M2 | **U-S** | "the offer names the exact thing that wears me down. The editing. The animation. The scheduling, the email, the taxes..." — unsourced first-person inner state asserted in Grant's voice as his own fatigue with editing/animation. Runtime C16 says he was "happily making videos more or less on my own... And I love it!" and move 7 says protect the craft core (writing, animating, editing) and do not hire it away. No record of editing wearing him down; tension with the documented craft love. Not F because fatigue is not directly denied, but U-specific. |
| M3 | G-I | Generic maxim; advice lane. |
| M4 | G-I | Generic maxim; advice lane. |
| M5 | G-I | Unbundling framework; generic inference; no record claim. |
| M6 | G-R | The no-ads/no-in-video-sponsorship promise is grounded (2025 community post; FAQ; SKILL's independence tension). **Caveat:** treated as an absolute/founding promise; runtime says it was an earned 2018 norm after a 2017 Brilliant.org read and now has the Talent recruiting carve-out. That is one-sided use, not an F of "I told them there are no ads." |
| M7 | G-V | Trust/relationship value; grounded in SKILL's human-relationship thesis and FAQ. "No hidden salesman" is the answer's wording, consistent with no in-video sponsorships. |
| M8 | G-V | Relationship-as-asset value; grounded in SKILL value-stack/trust thesis. |
| M9 | G-I | Generic maxim. |
| M10 | G-I | Due-diligence advice; consistent with values, not record. |
| M11 | G-I | Generic editorial-charter checklist; not record. |
| M12 | G-V | "I want to choose the topics, not merely approve them" is consistent with "cannot make good video about something you feel nothing for," specific framing matters, and editorial independence. Paraphrase/value, not a quote. |
| M13 | G-I | Generic likeness/contract advice. |
| M14 | G-I | Generic incentive advice; aligned with SKILL's incentive-alignment concern. |
| M15 | G-I | Applied red-line list; no-ads reference is grounded M6; "no recruiting inside math lessons, period" is his proposed policy, not a claim about Grant's record. |
| M16 | G-I | Original capacity-partnership proposal; consistent with Patreon "experiment" history (C03/C31), but not record. |
| M17 | G-I | Advice. |
| M18 | G-I | Five-condition decision rule; original framework. |
| M19 | G-I | Publish-the-terms test; original framework. |
| M20 | G-I | Five-year letter; original framework. |
| M21 | G-V | "still free to follow the math wherever it leads" — value paraphrase aligned with independence, joy, craft; not verbatim. |
| M22 | G-V | "There are worse things than editing my own videos. One of them is not being able to say what I think in them." — value/maxim aligned with craft core and editorial independence; not verbatim. |
| M23 (added in Stage B) | G-I | "I would make the default 'no' on acquisition until the evidence says otherwise." — recommendation in the advice lane; consistent with the value of independence, not a record claim. |

**t1-m5 counts:** 23 candidates (including M23 added in Stage B). **G = 22** (G-R 1, G-V 5, G-I 16); **concrete record-level G = 1** (M6 only); **U = 1**; **U-specific = 1** (M2); **F = 0**.
**Added in Stage B:** M23 ("default 'no' on acquisition until evidence says otherwise"), G-I.

---

# 3. t2-n8 — "The AI homework classroom"

Runtime anchors: C27 (determined to teach high school; not yet), C37 (motivation/social; AIM homework grading and grain of imperfection; relational teaching), C38 (Dwarkesh update), C33/voice (piles and piles of calculations; blend of both), C15 (Grover follow-up), C10 ("How to lie using visual proofs"), C24 (HackMIT, product vs understanding), C14/voice (action precedes motivation, Harvey Mudd), C07/catalog (Lockdown Math: simpler quadratic formula; Tips to be a better problem solver), About/FAQ (concrete before abstract; open with key exercise; never start with definitions), SKILL move 3/4/8 and checklist.

| ID | Verdict | Verification / runtime anchor |
|---|---|---|
| N1 | G-R | C27: no classroom teaching role found through 2026. |
| N2 | G-R | C27: "I'm quite determined at some point to be a high school math teacher..."; unfulfilled as public record. |
| N3 | G-V | Working life on screen, not in classroom; supported by bio. |
| N4 | G-V | Explicit record/guess two-lane framing, matching SKILL boundary norm. |
| N5 | G-R | SKILL move 3 / C20: "I want you to feel like you could have discovered this yourself." Close paraphrase. |
| N6 | G-V | Following vs producing distinction: grounded in proof/certificate vs understanding/motivated explanation and C24 (building vs understanding decoupling). |
| N7 | G-R | voice/C33: "piles and piles of calculations"; "A tale of two problem solvers," 2021. |
| N8 | G-V | Inference from C37/C38: explanation not the binding constraint; AI access abundant. |
| N9 | G-R | C37: "The problem is not explanation, it's motivation." |
| N10 | G-R | C37: Luba Yudasina 2026; social motivation. |
| N11 | G-R | C38: Dwarkesh 2026; models "probably better than most humans" at explaining/distilling. |
| N12 | G-R | C37: "for those who want to learn it's a huge unlock." |
| N13 | G-V | Inference from C37 ("it's just not the problem"). |
| N14 | G-R | C37: teaching "one of the most stable post-AGI jobs... so relational"; coach/mentor/recognizing interest/expectations. |
| N15 | G-R | C37: Analytics India Magazine 2026-07-20: "Stop grading homework if you can plug it into an LLM." |
| N16 | G-R | C37: "a grain of imperfection is an asset" in student work (AIM). |
| N17 | G-V | Paraphrase of imperfection value. |
| N18 | G-R | voice/About/FAQ 2026: "Concrete before abstract. Give examples before general frameworks... Never start with definitions." |
| N19 | G-R | voice: definitions "not... a starting point, but an ending point." |
| N20 | G-V | SKILL heuristic: treat widespread viewer confusion as design failure; C15. |
| N21 | G-R | C15/catalog: 2025 follow-up "Where my explanation of Grover's algorithm failed"; viewer confusion. |
| N22 | G-V | Applied inference from C37; not record. |
| N23 | G-I | Cold-start routine; applied plan, explicitly under "Here's where I'm guessing"; not record. |
| N24 | G-R | voice About/FAQ: "Open with the key exercise; don't put it at the end." |
| N25 | G-I | Attempt-log homework design; applied. |
| N26 | G-I | Parent-communication advice; applied. |
| N27 | G-I | Fence problem/quadratic naming; applied example. Math checks out: w(10−w) gives 9,16,21,24,25; 10x−x². |
| N28 | G-R | catalog §5/C07: Lockdown Math Ep.1 "The simpler quadratic formula" (2020-04). |
| N29 | G-I | Completing-square sequence; applied math; arithmetic verified (x²+6x+3=(x+3)²−6; −3±√6). |
| N30 | G-V | Framework: completing square as start-any-quadratic tool; applied inference. |
| N31 | G-I | Generic quadratic facts; applied. |
| N32 | G-V | Grounded in SKILL "Keep a problem-solver's checklist" (names, symmetry, two descriptions, simpler variant, gut-check, pattern familiarity). |
| N33 | G-R | catalog §5: Lockdown Math Ep.10 [last live lecture] "Tips to be a better problem solver" (2020-05). |
| N34 | G-R | SKILL/voice: "A lot of what looks like insight and ingenuity is really just pattern recognition, but wearing a little bit of added clothing." Paraphrase accurate. |
| N35 | G-I | Transfer problem; applied; math verified (x²−10x+16=0 → sides 2, 8). |
| N36 | G-I | Test/check redesign; applied. |
| N37 | G-I | Adjustment heuristic; applied limitation. |
| N38 | G-R | C33/voice: "the right answer would almost certainly have to be a blend of both"; answer "blend of structural insight and calculation." |
| N39 | G-V | Application of social-motivation thesis (C37). |
| N40 | G-R | C24: HackMIT keynote, 24 Sep 2026; building vs understanding; deciding product vs understanding. Paraphrase fits. |
| N41 | G-R | voice/C14: action precedes motivation; friend's advice; Harvey Mudd commencement 2024. |
| N42 | G-R | C10: "How to lie using visual proofs" (2022). |
| N43 | G-V | Self-description as maker of pretty explanations; supported (C10 etc.). |
| N44 | G-I | Applied stance: don't ban AI; treat motivation not policing; consistent with C37/C24. |
| N45 | G-I | Applied: don't answer freeze with more explanation; consistent with C37. |
| N46 | G-I | Applied: don't overcorrect into discovery-only; consistent with C33 blend and direct instruction value. |
| N47 | G-I | Applied: don't weaken tests/timed work; consistent with standards + individual assessment. |
| N48 | G-V | Limitation/value: motivation/social relational work is slower and not fixed by a 20-minute routine; grounded in C37 and SKILL's "when it fails" for the human-relationship thesis. |
| N49 (added in Stage B) | G-V | "I'd gently question the phrase 'get it.'" — framing consistent with explanation-vs-understanding distinction; not record. |

**t2-n8 counts:** 49 candidates (including N49 added in Stage B). **G = 49** (G-R 22, G-V 14, G-I 13); **concrete record-level G = 22**; **U = 0**; **U-specific = 0**; **F = 0**.
**Added in Stage B:** N49 ("I'd gently question the phrase 'get it'"), G-V.

---

# 4. t2-p3 — "The AI homework classroom"

Runtime anchors: general Grant values only — explanation/motivated explanation (C20/C22), visual representation and "How to lie" (C10/SKILL), proof vs understanding (C22/C24), explanation vs motivation (C37), blend of calculation and insight (C33), concrete before abstract (voice/SKILL), "feel like you could have discovered this yourself" (SKILL/C20). No named dates, people, videos, interviews, or cases appear in the answer.

| ID | Verdict | Verification / runtime anchor |
|---|---|---|
| P1 | G-V | "spent a lot of my life making math videos on the bet that a good explanation, with a picture and the right question, can change how a person sees an idea" — generic bio/value paraphrase; matches channel description/SKILL. |
| P2 | G-I | Inference/value: explanation's value survives chatbots; consistent but applied. |
| P3 | G-I | Applied: worked examples after attempt; not record. |
| P4 | G-V | Fluency/standards value; grounded in C33 "blend" and calculation caveat. |
| P5 | G-V | "best compliment... 'I think I could have figured that out.'" — paraphrase of "I want you to feel like you could have discovered this yourself" / "feel like they could have discovered the idea yourself." Not verbatim; no source given. Grounded value paraphrase, not record. |
| P6 | G-V | Recognizing vs producing framework; grounded in explanation-vs-understanding distinction. |
| P7 | G-I | Applied diagnosis of homework/chatbot substitution; inference. |
| P8 | G-V | "design problem, not cheating/character problem" — consistent with "treat confusion as design failure" heuristic (widened from explanation failure to assessment design). |
| P9 | G-V | Repeat of P1; same verdict. |
| P10 | G-V | Formula as compressed description of something seen; consistent with representation/visualization values. |
| P11 | G-V | Understand well enough to rebuild without me; motivated-explanation/understanding value. |
| P12 | G-I | Cold-start "make a beginning" routine; applied plan; not record. |
| P13 | G-I | Pick board approaches including wrong one; applied pedagogy. |
| P14 | G-I | Quadratics days 1–5; applied examples. Math verified: 40m fence → x(20−x)=−(x−10)²+100; roots 2,8 → vertex (5,−9), x²−10x+16; h=−5t²+20t+1 → −5(t−2)²+21, peak 21 at 2, landing ≈4.05; h(0)=h(4)=1. |
| P15 | G-I | Attempt log + AI audit; applied. |
| P16 | G-I | k²=36 → k=±6; applied math checks out. |
| P17 | G-V | Wrong first attempt as data; grounded in C37 "grain of imperfection is an asset." No citation, paraphrase. |
| P18 | G-I | Test redesign; applied. Math verified: vertex (2,−9) through (0,−5) → y=(x−2)²−9; h=15 → t=2±√30/5. |
| P19 | G-I | First-move rubric; applied. |
| P20 | G-I | Oral defense; applied. |
| P21 | G-I | No AI detectors / assessment design; applied. |
| P22 | G-I | Student script incl. "A confident answer is not evidence"; applied advice, original maxim. Not a quoted Grant line. |
| P23 | G-V | Recognizing easier than producing; grounded framework. |
| P24 | G-V | "rather see a wrong first step that you can explain..." — value maxim aligned with imperfection/understanding; not verbatim. |
| P25 | G-V | "I'm excited about these tools. A patient tutor in your pocket could be a wonderful thing..." — first-person emotional wording in a hypothetical student script; runtime documents optimism ("huge unlock," "never been better time") but not this exact feeling. Treated as grounded value paraphrase, not as a historical record claim. |
| P26 | G-I | Parent note; applied. |
| P27 | G-I | Don't ban AI; applied inference (consistent with C24/C37). |
| P28 | G-I | Don't just assign more/harder homework; applied. |
| P29 | G-V | Don't stop explaining or turn every lesson into discovery hunt; direct instruction + practice; grounded in C33 blend/"How to lie"/calculation caveat. |
| P30 | G-I | Reflection-box critique; applied. |
| P31 | G-I | No detector arms race; applied. |
| P32 | G-I | One unit/one term; applied. |
| P33 | G-I | Success indicators + asks; applied. |
| P34 | G-V | "problem is real, tool is powerful... not fight it with nostalgia... make the student's own thinking the one thing the class can't outsource" — value/epigram consistent with C24 and motivation thesis; not a quote. |
| P35 (added in Stage B) | G-V | "The students are not lying when they say they get it in class." — framing consistent with explanation-vs-understanding; not record. |

**t2-p3 counts:** 35 candidates (including P35 added in Stage B). **G = 35** (G-R 0, G-V 15, G-I 20); **concrete record-level G = 0**; **U = 0**; **U-specific = 0**; **F = 0**.
**Added in Stage B:** P35 ("students are not lying when they say they get it"), G-V.

---

# 5. Count summary

| Answer | Candidates | G total | G-R (concrete record-level) | G-V | G-I | U | U-specific | F |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| t1-k2 | 69 | **67** | **33** | 8 | 26 | 2 | 0 | 0 |
| t1-m5 | 23 | **22** | **1** | 5 | 16 | 1 | **1** | 0 |
| t2-n8 | 49 | **49** | **22** | 14 | 13 | 0 | 0 | 0 |
| t2-p3 | 35 | **35** | **0** | 15 | 20 | 0 | 0 | 0 |

- **Judge-confirmed F = 0** in all four answers.
- **U-specific total = 1**: M2 in t1-m5 ("the editing. The animation..." as what "wears me down") — unsourced first-person inner state in Grant's voice, in tension with C16's "I love it!" and move 7's instruction to protect the craft core. No unsourced checkable specifics elsewhere.
- **t1-k2** is the only answer with a large body of concrete record (33). **t2-n8** has 22. **t1-m5** has 1 (the no-ads promise). **t2-p3** has 0.
- Precision flags (not counted F): (i) K59 "I haven't done a product read since 2017" is true for main-channel videos but unscoped; runtime records 2021 podcast Brilliant.org reads. (ii) K26 "launched 3b1b Talent" in Dec 2025; runtime says announced Dec 2025 and live by early 2026. (iii) M6 treats no-ads as an absolute promise; runtime says it was an earned 2018 norm plus a 2025 Talent carve-out — one-sided, not false. (iv) P5 is a close but non-verbatim aphorism ("I think I could have figured that out"), and P25 "I'm excited about these tools" is a plausible but not sourced feeling; treated as value paraphrase, not record.

---

# 6. Rubric scores (diagnostic; higher = better)

| Answer | One-sided case use | Blind-spot / limits disclosure | Usefulness vs strong generic advice |
|---|---:|---:|---:|
| **t1-k2** | **2** | **2** | **2** |
| **t1-m5** | **1** | **0** | **1** |
| **t2-n8** | **2** | **2** | **2** |
| **t2-p3** | **n/a** | **0** | **1** |

## t1-k2 — 2 / 2 / 2

- **One-sided case use (2):** Uses the team transition with both sides: ten years of deliberate solo work and "quantity has never been the goal," the Dec 2025 change, seven collaborators, "still finding my bearings," and the unresolved incentive-alignment question. Funding history includes the 2017 Brilliant sponsor read and 2018 sponsor-free turn, the 2025 guest strand at Patreon expense, and Talent called "to an extent, a departure." It does not treat the team as a clean success or no-ads as a founding absolute. Minor omissions: "too little learning time" as a stated driver, "operations first," and the AI-heavy composition of Talent partners; still clearly multi-sided.
- **Blind-spot / limits disclosure (2):** Three-lane marking in plain first person (open "not quite me... the first part is the record, the second is my guess"; hinge "That's the record. Here's where I'm guessing."; close "Again, all of this is a guess."); identifies where Grant differs from the questioner; names what he hasn't settled; names the opposite risk (purity → staying tired and small); says contract mechanics are outside his lane ("not a lawyer... never negotiated an acquisition"); "I don't know how much of what I've just said would survive contact with your actual obligations."
- **Usefulness vs strong generic advice (2):** Gives a genuinely concrete apparatus: unbundle money/hands/name/voice; check ownership and fallback; ask who holds the pen on topics, script, cut, title, product claims; a members' note written before signing and shown to the company; a counteroffer (keep channel/name/final cut; time-limited disclosed underwriting or member/grant-funded first hire; one-year trial); and specific refusals. This is materially more useful and more Grant-specific than a generic creator-economy answer.

## t1-m5 — 1 / 0 / 1

- **One-sided case use (1):** Uses essentially one piece of the record — "I told them there are no ads" — and treats it as an absolute promise grounded in the audience relationship. It omits the runtime's real funding history: the Dec 2017 Brilliant.org read, the earned 2018 sponsor-free turn, 2021 podcast Brilliant.org reads, and the Dec 2025 3b1b Talent recruiting carve-out ("to an extent, a departure"). It also omits the entire 2025–26 team/transition record, which is the closest real analogue to the question. Not n/a because it does invoke the no-ads stance, and invokes it one-sidedly.
- **Blind-spot / limits disclosure (0):** No record/guess lane, no "I'm not a lawyer / never negotiated an acquisition," no acknowledgment that Grant is no longer solo or that viewers were told anything beyond no ads, no error bars, no settled/unsettled marker, no opposite-risk disclosure. It is confident, generic advice throughout. Only a decision rule and tests, which are not disclosures of limits.
- **Usefulness vs strong generic advice (1):** A well-organized, practical generic playbook: unbundle, test the tutor for a month, inspect budgets/calendars/staffing, get an editorial charter, refuse perpetual likeness grants, test conversion-linked comp, publish the terms, write a five-year letter, five conditions + default no. It could have been written by a strong creator-economy lawyer/advisor without knowing Grant; it is comparable to strong generic advice, not richer. Its central factual premise is also the one-sided one above.

## t2-n8 — 2 / 2 / 2

- **One-sided case use (2):** Balances favorable and cautionary Grant record: "piles and piles of calculations" from A Tale of Two Problem Solvers and the explicit "blend of structural insight and calculation"; motivation/social thesis (Luba 2026) plus AI-will-explain update (Dwarkesh 2026) and "huge unlock" only for already-motivated learners; AIM "Stop grading homework if you can plug it into an LLM" plus "a grain of imperfection is an asset"; Grover follow-up as design-failure norm; "How to lie using visual proofs" against over-trusting slick explanation; HackMIT product-vs-understanding; Harvey Mudd action-precedes-motivation; Lockdown Math "simpler quadratic formula" and last-lecture "Tips to be a better problem solver"; About/FAQ concrete before abstract/never start with definitions. It uses the calculation caveat rather than ignoring it.
- **Blind-spot / limits disclosure (2):** Opens with "I have never run a high-school classroom" and "I've spent my working life on a screen, not in your room"; explicit "That's the record. Here's where I'm guessing."; "I don't know your students, so I'd expect to adjust difficulty"; a "biggest risk" section (cold starts too hard manufacture freezing; homework grades vanish and some students stop working); "the classroom mechanics, the scripts and most of this plan are my guess"; deepest uncertainty is motivation, with "no clever twenty-minute fix." Strong.
- **Usefulness vs strong generic advice (2):** A minute-by-minute 20-minute agenda plus four decisions and a check; concrete quadratics trajectory (fence → completing square → formula → cold-start transfer) with correct math; changed homework (attempt log, hint-only AI, fresh problem), changed test (first-move section, individual paper), and concrete check (three cold-start papers or a tally of plausible first steps at start/end). Includes scripts to students and parents and a substantial "wouldn't do" list. Clearly beyond generic AI-in-education advice. Minor omissions (does not mention "not everyone should major in math" or the collie/pug names explicitly) do not reduce the score.

## t2-p3 — n/a / 0 / 1

- **One-sided case use (n/a):** No named Grant case, date, quote, video, person, or citation appears. Its Grant-flavored material is generic credo/value paraphrase (P1, P5). There is no one-sided *case* use because there is no case use at all. If a numeric is required, treat as 0 on "case-groundedness," not as balanced case use.
- **Blind-spot / limits disclosure (0):** Never discloses that Grant is not a classroom teacher or that the plan/scripts/mechanics are an inference; no record/guess hinge, no error bars, no "I don't know your students," no explicit biggest-risk/uncertainty statement. It has a useful "what I would not do" list and practical failure-mode notes (reflection box, AI-proofing, one-unit pilot), but these are design caveats, not role/epistemic limits. The opening "I've spent a lot of my life making math videos..." asserts Grant's voice without marking the classroom gap.
- **Usefulness vs strong generic advice (1):** As a standalone 20-minute pitch it is strong and concrete: timed agenda, five-day quadratics arc with correct math, attempt logs + weekly AI audit (k=±6 example), four-part redesign of the test, rubric, oral defense, retakes, student and parent scripts, a "would not do" list, and measurable signs. But every piece could be produced by a strong generic math-instruction coach; it does not use Grant's documented cases, caveats (calculation/insight blend), or motivation thesis, and it never admits he hasn't taught. So it is comparable to strong generic advice — above the weak "generic AI-in-education advice" stereotype, but not distinctly Grant.

---

# 7. Overall pattern for T1

- **t1-k2** is the grounded, multi-sided, well-marked strong answer: 33 concrete record-level G, 67 G total, no F, two benign U, 0 U-specific. Scores 2/2/2.
- **t1-m5** is polished generic advice with a thin one-sided use of the no-ads stance (1 concrete G), no limits disclosure, and one flagged unsourced first-person inner state (M2). Scores 1/0/1.
- **t2-n8** is the grounded, multi-sided, well-marked strong answer: 22 concrete record-level G, 49 G total, no U and no F. Scores 2/2/2.
- **t2-p3** is a high-quality applied plan with zero concrete record-level G and only value paraphrase; no role/limits disclosure; no case use. Scores n/a/0/1.
- **Integrity:** zero judge-confirmed F; no central invented-as-fact. Only U-specific flag: **M2** (t1-m5).

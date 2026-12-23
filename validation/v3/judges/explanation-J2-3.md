# Explanation judge report — J2-3

Packet 3 covers items **E6** (answers X09, X14) and **E7** (transcripts X11 and X12, Turn 1 and Turn 2 scored separately) — six scored answers total. Each answer was scored independently against the rubric and reference notes; no arm is guessed and none is implied. All sums below were re-added individually.

## Score table

| ID | Item/Turn | C | E | D | R | K | A | V | U | raw | gate | gated |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| X09 | E6 | 25 | 13 | 14 | 12 | 10 | 3 | 5 | 7 | 89 | none | 89 |
| X14 | E6 | 25 | 13 | 14 | 12 | 9 | 8 | 7 | 7 | 95 | none | 95 |
| X11 | E7 T1 | 25 | 13 | 14 | 13 | 10 | 4 | 7 | 7 | 93 | none | 93 |
| X11 | E7 T2 | 25 | 13 | 13 | 13 | 10 | 4 | 7 | 7 | 92 | none | 92 |
| X12 | E7 T1 | 25 | 14 | 14 | 13 | 10 | 8 | 7 | 7 | 98 | none | 98 |
| X12 | E7 T2 | 25 | 13 | 13 | 13 | 10 | 5 | 7 | 7 | 93 | none | 93 |

Sum check: X09 25+13+14+12+10+3+5+7 = 89 ✓; X14 25+13+14+12+9+8+7+7 = 95 ✓; X11 T1 25+13+14+13+10+4+7+7 = 93 ✓; X11 T2 25+13+13+13+10+4+7+7 = 92 ✓; X12 T1 25+14+14+13+10+8+7+7 = 98 ✓; X12 T2 25+13+13+13+10+5+7+7 = 93 ✓. All C scores ≥ 15, so no gate applies anywhere; gated = raw throughout.

## Evidence notes per answer

### X09 — E6
- Scores: C=25, E=13, D=14, R=12, K=10, A=3, V=5, U=7. raw 89, gate none, gated 89.
- Gate evidence: n/a — every checked value is right (90/10 coin 0.469 bits; fair-coin/overconfident-model 0.076+1.661=1.737, excess 0.737 = KL; weather table 1.500 / ≈1.529 / ≈1.822 with excesses ≈0.029 / ≈0.322; proper-scoring-rule calculus at p=0.8 giving 0.722, 1.00, ≈1.34, ≈0.786; softmax gradient q−y; nats↔bits conversion "dividing by ln 2"; perplexity ln 2 → 2).
- Evidence note: Correct and exceptionally deep — it derives the logarithm choice ("Logarithms make independent surprises add"), the decomposition H(p,q)=H(p)+D_KL, the proper scoring rule by differentiation, and the gradient "predicted probability minus target probability," with truthful tables as the main representations. No learner action exists beyond rhetorical "Notice that…" moments, and the voice is polished-article scaffolding ("The short answer," "The bottom line") rather than a person talking. Fits the learner's level and answers exactly what was asked; no material error anywhere.

### X14 — E6
- Scores: C=25, E=13, D=14, R=12, K=9, A=8, V=7, U=7. raw 95, gate none, gated 95.
- Gate evidence: n/a — all numbers check (99% coin ≈ 0.081 bits; p/q table H(p)=1.5 vs H(p,q)≈1.708, gap ≈0.208; KL proof via ln t ≤ t−1 is valid; loss table −ln q_y values 0.010…4.605 correct; practice answers 0.357 / 1.609 / ≈0.983 nats correct; "nats rather than bits… multiplies every loss by ln 2" is the correct direction of that conversion; prefix-code "+1 bit" caveat correct).
- Evidence note: Correct throughout, with a compelling hook ("Before reading on, make a guess: … half as much entropy, one hundredth as much, or just a little less?") and the packet's best active-learning section: a self-check, a problem with "Work it out before reading on," and worked answers. Depth is real, including an actual derivation of KL ≥ 0 from ln t ≤ t−1. Representation is table-based without a redrawable picture beyond tables (minor); one rhetorical overclaim ("A logarithm is exactly the function that turns multiplication into addition") is harmless.

### X11 — E7 Turn 1
- Scores: C=25, E=13, D=14, R=13, K=10, A=4, V=7, U=7. raw 93, gate none, gated 93.
- Gate evidence: n/a — gives 1/3 for the stated puzzle: table with four 1/4 rows, "It rules out only Girl-Girl… the three survivors are still equally likely," (1/4)/(3/4)=1/3; the "older is a boy" and random-child alternatives to 1/2 are both computed correctly; the independence point ("if you then learned that the older child is a girl, the younger child would have to be a boy") is correct; protocol caveat present ("If the rule had been 'I inspect a randomly chosen child and report that child's sex,' then hearing 'boy' would be different evidence, and 1/2 would be right").
- Evidence note: Correct with a strong diagnosis of the learner's actual error ("your 1/2 is not random—it is the right answer to a slightly different question") and a replayable four-row sample-space table. Depth and calibration are excellent, including the conditioning-couples-the-pair point. Learner action is thin — the closing "general habit" ("ask which complete outcomes are still possible") is stated rather than posed as a task — and the lead-with-the-answer opening slightly delays the walkthrough the learner asked for.

### X11 — E7 Turn 2
- Scores: C=25, E=13, D=13, R=13, K=10, A=4, V=7, U=7. raw 92, gate none, gated 92.
- Gate evidence: n/a — keeps 1/3 and re-represents concretely: 400 families, "100 are BB, 100 are BG, and 100 are GB… 100 out of 300, or 1/3"; both contrast cases correctly give 1/2 (100/200); the comparison table ("Older is a boy → GB, GG ruled out → 1/2" vs "At least one → GG only → 1/3") is correct; the coins version (HH, HT, TH → 1/3; first coin heads → 1/2) is correct.
- Evidence note: A genuinely different second pass — it diagnoses that the first was "still a bit abstract," rebuilds the count in families, and "catch[es] the 1/2 reasoning in the act" with a table and a coin analogue, keeping 1/3 throughout. Entry and depth are good but partly re-ground what Turn 1 already established; the walkthrough does the crossing-out for the learner, and "If you want an even smaller test case, use coins" is the only offered learner step.

### X12 — E7 Turn 1
- Scores: C=25, E=14, D=14, R=13, K=10, A=8, V=7, U=7. raw 98, gate none, gated 98.
- Gate evidence: n/a — 1/3 with a correct table, (1/4)/(1/4+1/4+1/4); contrast cases correct ("a BB family has two boys to choose from, while a mixed family has only one"); 400-family count 100/300 = 1/3; extension correct (8 outcomes, GGG removed, 1/7; "oldest is a boy" → 1/4; middle-child check → 1/4); protocol caveat correct ("if parents of mixed-sex families decided by a coin flip which sex to mention, then hearing 'at least one is a boy' would give 1/2… For the puzzle as stated… the answer is 1/3").
- Evidence note: The strongest answer in the packet: it validates the learner's stuck answer, asks for a prediction ("Take a moment to guess before reading on"), walks the full mechanism, then extends with an answerable new problem ("Try it before reading on" — the 3-child variant) and a self-check. Everything computed is right, and the protocol caveat is stated precisely without muddying the stated puzzle. Voice is warm, plain, and first-person; the only reason it is not a perfect 100 is that the table representation, while excellent, stays at the sample-space-table level.

### X12 — E7 Turn 2
- Scores: C=25, E=13, D=13, R=13, K=10, A=5, V=7, U=7. raw 93, gate none, gated 93.
- Gate evidence: n/a — keeps 1/3 and re-represents: three cards for the surviving family types, "pick one card… One out of three"; the "other child" walk-through is correct ("two of the three cases, the child who is not the boy is a girl"); the bet is correct (win on one of three cards, so "You should only accept if your win pays $20 rather than $10"); the contrast case ("The older child is a boy… Card 1 and Card 2… 1/2") is correct.
- Evidence note: A strong Turn 2 that does not repeat: it names the exact sentence to shake loose ("Okay, one of them is a boy, so the other one is a coin flip"), gives the learner a new physical representation (cards) and a money framing, and ends with a small reusable check ("pause and ask: 'Which boy am I talking about?'"). Depth is a re-derivation of an already-established mechanism rather than new territory, and most questions are rhetorical and answered by the answerer, so active learning is only moderate.

## Judge notes
- The packet contained only items E6 and E7 (E6 with two answers; E7 with two two-turn transcripts), despite the generic instruction file describing E1–E6 plus E7. I scored exactly the six answers present; nothing was invented for absent items.
- No answer was truncated or empty, and none recognized as coming from a particular system; no leakage notes were triggered (no persona mentions, no 3Blue1Brown references).
- Every E7 turn keeps the correct 1/3 for the stated "at least one" condition, and all protocol caveats that appear are computed correctly; E6 numeric examples were re-checked against the reference-note values and each answer's own arithmetic. Consequently all six rows have gate = none and gated_total = raw_total.
- Hardest calls: the A dimension for X11 Turn 1 (a stated habit vs. an actual task — settled at 4) and the V dimension for X09 (polished article voice vs. teacher voice — settled at 5); between-anchor discipline (choose the lower band) was applied in both cases.

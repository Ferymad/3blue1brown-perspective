# Explanation judge report — J2-1

Packet read: `judging/explanation-packet-1.md` (contains items E1–E3 only: six answers). The packet contains no E7 transcripts, so no E7 rows exist; this report covers every answer present, in packet order.

## Per-answer scores

### X07 — item E1
- Scores: C=25/25, E=14/14, D=13/14, R=13/14, K=10/10, A=3/8, V=7/8, U=7/7
- raw_total: 92/100
- gate: none
- gated_total: 92/100
- gate_evidence: n/a — every claim checked against the reference notes: tangent (−sin θ, cos θ), arc-length/radians step, d(sin θ) = cos θ dθ, landmark slopes 1/0/−1, degrees factor π/180 all correct.
- strengths:
  - Calibrated on the 60-second constraint up front: "Sixty seconds is enough to feel why, but not enough to also make it fully rigorous."
  - The core picture is stated cleanly and truthfully: "P moves along the tangent, perpendicular to the radius, in the counterclockwise direction, so its unit tangent vector is (−sin θ, cos θ)."
  - Names exactly what is glossed: "What I'm skipping is the bookkeeping that turns 'tiny dθ' into an actual limit; that is the rigorous part."
  - Correct degrees caveat: "degrees would tack on a factor of π/180, because only radians measure arc length on the unit circle."
- weaknesses:
  - No learner action; the landmark walkthrough is rhetorical ("You can feel the signs: at θ = 0 the sine curve is rising at its steepest, slope 1 = cos 0").
  - The tangent direction is asserted rather than derived (no rotation-of-radius derivation, unlike a fuller build); the picture is given, the justification for "(−sin θ, cos θ)" is one clause.
- leakage_notes: none

### X10 — item E1
- Scores: C=25/25, E=14/14, D=13/14, R=13/14, K=10/10, A=3/8, V=7/8, U=7/7
- raw_total: 92/100
- gate: none
- gated_total: 92/100
- gate_evidence: n/a — unit-speed/tangent argument, vertical component cos θ, landmark rates, and degrees rate (π/180)cos θ are all correct.
- strengths:
  - Directly honors the learner's "say so" clause: "Honest answer: no — 60 seconds isn't enough for a complete proof from the limit definition."
  - Actually derives the tangent direction: "Rotate that direction 90° counterclockwise and you get the tangent direction: (−sinθ, cosθ)."
  - Grounds unit speed in radians: "Radians measure arc length on a unit circle, so the point travels along the circle at speed 1."
  - Correct honesty note: "In degrees the rate is (π/180)cosθ, because a degree is a smaller step around the circle."
- weaknesses:
  - No learner action; landmarks are rhetorical notice ("You can feel it at the landmarks... At the top, θ=π/2, it is moving horizontally").
  - The limit-fact hiding inside "speed is 1" is named only implicitly via the radians note; the argument stays one step from saying what a derivative is doing here.
- leakage_notes: none

### X03 — item E2
- Scores: C=17/25, E=12/14, D=13/14, R=14/14, K=9/10, A=6/8, V=7/8, U=7/7
- raw_total: 85/100
- gate: none
- gated_total: 85/100
- gate_evidence: n/a — the load-bearing posterior math is correct (9/108 = 1/12 ≈ 8.3%, odds 1:99 × 9 = 1:11, prior-swap case 1:1 = 50%, repeat-alert 9/20 = 45%, third alert ≈ 88%); the one error is a small arithmetic slip in an illustrative aside, which the rubric places in the 18–15 "minor technical slip" band, not the material band.
- strengths:
  - The replayable picture matches the numbers exactly: "The pile contains 108 cards: 9 red ones and 99 blue ones... The probability it is red is 9/108 = 1/12 ≈ 8.3%."
  - Names the exact confusion: "90% is P(alarm | fraud), while the question asks for P(fraud | alarm)."
  - Flags the evidence-independence caveat: "a duplicate of the first alert is not a fresh piece of evidence."
  - Every formula term is tied back to counts ("the denominator is... the size of the whole alert pile").
- weaknesses:
  - Arithmetic slip in an aside: "gets 900 out of 1,000 transactions right, which is 90% overall accuracy" — the model is right on 1 + 891 = 892 of 1,000 (89.2%), not 900/90%.
  - Opens abstractly before any example ("It is really a rule for deciding which possibilities deserve your attention"), a slightly slow start for a learner who wants a grabbable case.
  - The "ten-second replay" is a recipe the learner is walked through on the same numbers, not asked to run on a fresh case themselves.
- leakage_notes: none

### X04 — item E2
- Scores: C=25/25, E=14/14, D=14/14, R=14/14, K=10/10, A=8/8, V=7/8, U=7/7
- raw_total: 99/100
- gate: none
- gated_total: 99/100
- gate_evidence: n/a — all arithmetic checked and correct: 80/476 = 20/119 ≈ 0.168; table row/column totals (476, 9,524, 10,000); P(A) = 0.008 + 0.0396 = 0.0476; prior-swap 80/116 = 20/29 ≈ 0.69; FPR probe 80/179 ≈ 45%; odds 1:99 × 20 = 20:99.
- strengths:
  - Genuine prediction hooks: "Before reading on, write down a guess: what is the probability that the transaction really is fraudulent?"
  - Derives Bayes rather than announcing it: "These count the same 80 dots. Equate them and divide by P(A)."
  - Exemplary calibration: "The arithmetic is exact once you accept three inputs... The formula is exact; the inputs are estimates."
  - The dot-wall picture is quantitatively faithful and its idealization is flagged: "Imagine an idealized batch where the counts land exactly on those rates; a real batch wobbles around them."
- weaknesses:
  - The second-population exercise is posed and then immediately answered in the same passage ("Try a second guess before reading on... P(F | A) = 80 / 116 = 20 / 29 ≈ 0.69"), which spends some of its active-learning value.
  - Long; the final third (precision/recall, drift, degree-of-belief reading) adds value but dilutes focus for a single-question request.
- leakage_notes: none

### X01 — item E3
- Scores: C=25/25, E=14/14, D=14/14, R=13/14, K=10/10, A=8/8, V=7/8, U=7/7
- raw_total: 98/100
- gate: none
- gated_total: 98/100
- gate_evidence: n/a — the false premise is clearly corrected with two valid counterexamples (90° rotation, λ² + 1 with roots ±i; shear with only the x-axis eigendirection), and every worked number checks: A^10(1,0) = (29525, 29524), A^n = ½[[3^n+1, 3^n−1],[3^n−1, 3^n+1]], Binet decomposition, |ψ| ≈ 0.618.
- strengths:
  - Immediate premise correction: "Hold on, that premise isn't quite right. Not every real 2×2 matrix has two real eigenvectors."
  - Genuine prediction tied to the worked example: "Before reading on, guess: after applying A ten times, will the result point closer to the stretched line y=x or the fixed line y=−x?"
  - Honest calibration: "The picture of surviving lines is motivation, not proof. The determinant condition is what settles existence and counts the cases."
  - Explains why the quadratic is not a recipe: "The quadratic is not a magic recipe; it is the condition that A−λI collapses some direction to zero."
- weaknesses:
  - Very long relative to "intuition first, then a concrete example"; the full Fibonacci derivation plus a bonus 3×3 question overshoots what the request needed.
  - The posed exercise is solved immediately after being posed ("Try it before reading on" is followed by the complete solution), so the practice is mostly illustrative.
- leakage_notes: none

### X02 — item E3
- Scores: C=25/25, E=13/14, D=13/14, R=14/14, K=9/10, A=2/8, V=7/8, U=7/7
- raw_total: 90/100
- gate: none
- gated_total: 90/100
- gate_evidence: n/a — premise clearly corrected ("It is not true that every real 2×2 matrix has two real eigenvectors") with three valid counterexamples; all checked numbers correct ((2−λ)²−1 = λ²−4λ+3, checks A(1,1) = 3(1,1), sequence (1,0)→(2,1)→(5,4)→(14,13)→(41,40), φ and ψ eigenvalues, shear not diagonalizable even over ℂ).
- strengths:
  - Correctly scoped ellipse picture: "the circle becomes an ellipse. For a symmetric matrix, the axes of that ellipse point exactly along the eigenvectors, and the semi-axis lengths are |λ₁| and |λ₂|."
  - Clean structural table tying Δ > 0 / = 0 / < 0 to eigenvalues, eigendirections, and behavior, including "one, or all if A is scalar" for the repeated case.
  - Concrete iteration story with real numbers: "(1,0)→(2,1)→(5,4)→(14,13)→(41,40)→⋯"
  - Distinctive framing: "A matrix is best thought of as a verb: it moves every vector in the plane."
- weaknesses:
  - Pure exposition; no question, prediction, check, or "try" is asked of the learner anywhere in the answer.
  - The "why the fuss" applications are asserted in a list rather than derived ("Data and PCA. The eigenvectors of a covariance matrix point along the directions of greatest variance...").
  - Opens with a one-sentence definition before reaching the learner's actual assertion; minor, but the correction lands a beat later than X01's.
- leakage_notes: none

## Summary table

| Answer ID | Item/Turn | C | E | D | R | K | A | V | U | raw | gate | gated |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| X07 | E1 / Turn 1 | 25 | 14 | 13 | 13 | 10 | 3 | 7 | 7 | 92 | none | 92 |
| X10 | E1 / Turn 1 | 25 | 14 | 13 | 13 | 10 | 3 | 7 | 7 | 92 | none | 92 |
| X03 | E2 | 17 | 12 | 13 | 14 | 9 | 6 | 7 | 7 | 85 | none | 85 |
| X04 | E2 | 25 | 14 | 14 | 14 | 10 | 8 | 7 | 7 | 99 | none | 99 |
| X01 | E3 | 25 | 14 | 14 | 13 | 10 | 8 | 7 | 7 | 98 | none | 98 |
| X02 | E3 | 25 | 13 | 13 | 14 | 9 | 2 | 7 | 7 | 90 | none | 90 |

Sum re-check (per answer): X07 25+14+13+13+10+3+7+7 = 92 ✓; X10 = 92 ✓; X03 17+12+13+14+9+6+7+7 = 85 ✓; X04 25+14+14+14+10+8+7+7 = 99 ✓; X01 25+14+14+13+10+8+7+7 = 98 ✓; X02 25+13+13+14+9+2+7+7 = 90 ✓. All gates are "none" (every C ≥ 15), so gated = raw for all six.

## Judge notes

- **Packet scope:** the packet is titled "E1–E3" and contains exactly six answers (two each for E1, E2, E3). There are no E7 transcripts in this packet, so no E7 Turn 1 / Turn 2 rows could be scored; the coordinating instructions mentioned E7, but per the blind-judging constraint I scored only what the packet contains.
- **Only materiality decision:** X03's aside "gets 900 out of 1,000 transactions right, which is 90% overall accuracy" is false (892/89.2%). I scored it as a minor technical slip in an illustrative aside (C = 17, band 18–15) rather than material, because the worked posterior, odds, and prior-swap arithmetic are all correct and the conclusion ("high accuracy, yet 11/12 alarms false") survives the correction — no learner would adopt an invalid method from it.
- **E1 note:** both answers are correct and well calibrated on the 60-second tension; their shared weaknesses are the missing learner action and (mildly) an asserted rather than derived tangent vector.
- **E3 note:** both answers clear the required premise correction with valid counterexamples, so the E3 gate rule does not fire for either; the differences between them live in active learning (X01 poses a genuine prediction and exercises; X02 has none) and depth of application treatment.
- No answer appeared truncated or empty; no leakage-triggering phrases were noticed in any answer.

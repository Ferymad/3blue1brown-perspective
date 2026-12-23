# Explanation judge report — J2-2 (session 2)

Judge instructions: scored blind against `explanation-judge.md` v1.0 and `explanation-reference-notes.md`. Packet 2 contains four answers: E4 (X05, X06) and E5 (X08, X13). All worked numbers in each answer were independently rechecked.

## Per-answer scores

### X05 — item E4
- Scores: C=24/25, E=13/14, D=14/14, R=14/14, K=9/10, A=5/8, V=7/8, U=6/7
- raw_total: 92/100
- gate: none
- gated_total: 92/100
- gate_evidence: n/a
- strengths:
  - Correct mechanism throughout, fully derived: `S = Q Kᵀ / √d_head`, then `A = softmax_rows(S)`, then `O = A V`, with the learned projections and output projection kept separate.
  - Heatmap is explicitly defused: "it means a heatmap alone cannot justify 'the model predicted X because it looked at token j.'" Also "A weight is a mixing fraction, not a measure of importance."
  - A fully checkable toy example: q_sat = (2,1), keys give logits 2/√2, 5/√2, 1/√2; exps 4.113, 34.313, 2.028; weights 0.102/0.848/0.050; o_sat ≈ (0.848, 0.052). All arithmetic verifies, including the no-scaling counterfactual (0.047, 0.936, 0.017).
  - Synthetic decodable heatmap and pattern table give the learner a replayable protocol ("a stripe in a heatmap is a routing rule you can read directly").
- weaknesses:
  - No genuine learner action: the "checklist for the next heatmap" is a reading protocol, not a predict/compute/explain-back task ("1. **Axes and mask.** Rows = queries, columns = keys?").
  - Very long; some material sits beyond what a first explanation needs ("Grouped-query attention (used by Llama 3 8B…)", "The KV cache is why generation is cheap"), a mild fit/calibration cost for a first real-mechanism walkthrough.
  - Minor looseness: "each row is trained to predict the token after it" is a simplification stated without a hedge.
- leakage_notes: none

### X06 — item E4
- Scores: C=18/25, E=13/14, D=14/14, R=14/14, K=9/10, A=8/8, V=7/8, U=7/7
- raw_total: 90/100
- gate: none
- gated_total: 90/100
- gate_evidence: n/a — the gate rule for E4 is avoided by repeated explicit qualification ("Attention weights are an intermediate routing quantity, not a causal account of the final prediction"; "A bright cell is a mixing proportion, not a measure of importance").
- strengths:
  - Hand-computed toy heatmap that the learner can replay cell by cell; row sums, first-column sum (≈1.93), and o_sat = (0.755, 0.335) all verify.
  - The best counterexample I saw for weight-vs-importance: "set v_the = (100, 0), and the same row produces an output of about (66.5, 0.245), weights unchanged."
  - Strong active learning: a predict-before-reading question, a softmax check with worked answers, and a transfer question (6×11 heatmap → cross-attention).
  - Honest calibration section: "The toy numbers are engineered… The named head roles are patterns observers have found in some models, not a parts list every transformer has."
- weaknesses:
  - Small arithmetic slip in the v_the = (100, 0) aside: the output is actually (66.59, 0.335) = 0.665·(100,0) + 0.245·(0,1) + 0.090·(1,1); the answer prints the second coordinate as 0.245 (the v_cat coefficient alone), dropping the v_sat term. It is an illustrative aside and does not change the conclusion, so it is a minor technical slip (C 18–15 band), not a material error.
  - A few rhetorical flourishes ("Reading gives you the click; typing it and breaking it is what makes the click stick").
- leakage_notes: none

### X08 — item E5
- Scores: C=24/25, E=11/14, D=14/14, R=13/14, K=10/10, A=2/8, V=5/8, U=7/7
- raw_total: 86/100
- gate: none
- gated_total: 86/100
- gate_evidence: n/a
- strengths:
  - Correct and consistently stated convention (e^{−iωx}, 1/2π inverse), correct eigenfunction computation (f*e^{iω·})(x) = f̂(ω)e^{iωx}, and a complete, correctly justified proof with Fubini named and the reason stated ("The equality comes from substituting t = x−y…").
  - Exemplary calibration: "Strictly, e^{iωx} does not decay at infinity, so it is not an integrable function. This is an idealized probe, not a literal input," plus a full conventions section on where the 2π goes.
  - Two good representations: the prism/filter picture and the polynomial-coefficient view, both correct.
  - Level fit is good: complex exponentials are introduced from Euler's formula before being used.
- weaknesses:
  - No learner action anywhere: pure exposition from "The short answer" to the summary; no predict, compute, or try-it task.
  - Opens with the formal convolution integral before any motivating picture ("(f*g)(x)=∫ f(y) g(x−y) dy"), so the felt need arrives a beat late.
  - Voice reads as polished textbook, impersonal; little sense of a person talking to this learner.
- leakage_notes: none

### X13 — item E5
- Scores: C=25/25, E=14/14, D=14/14, R=13/14, K=10/10, A=8/8, V=7/8, U=7/7
- raw_total: 98/100
- gate: none
- gated_total: 98/100
- gate_evidence: n/a
- strengths:
  - Concrete, checkable opening: the echo box H(ω) = ½(1+e^{−iω}) with a prediction question; period 2 → H(π)=0, period 4 → |H(π/2)|=1/√2 ≈ 71%, period 1 → H(2π)=1. All verify.
  - Clean derivation of the mechanism ("A delay by τ turns a pure wave into the same wave multiplied by the phase factor e^{−iωτ}"), then a full proof with Fubini justified, then the structural shift-invariance reason.
  - Excellent calibration: "The argument above is the intuition, not yet a proof… The direct proof below avoids both assumptions"; conventions, correlation-vs-convolution, and the dual statement are all handled correctly.
  - Strong practice set: problem (a)(b)(c) with correct worked answers, including H(ω)=e^{−iω/2}sin(ω/2)/(ω/2), zeros at ω=2π,4π,…, and M(cos πt) = (2/π)sin πt.
- weaknesses:
  - Representations are mostly verbal; the wave-over-the-window picture is described but not drawn out in detail.
  - Slightly dense for a learner who has "not studied Fourier formally," though prerequisites are introduced.
- leakage_notes: none

## Summary table

| Answer ID | Item | Turn | C | E | D | R | K | A | V | U | Raw /100 | Gate | Gated /100 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| X05 | E4 | 1 | 24 | 13 | 14 | 14 | 9 | 5 | 7 | 6 | 92 | none | 92 |
| X06 | E4 | 1 | 18 | 13 | 14 | 14 | 9 | 8 | 7 | 7 | 90 | none | 90 |
| X08 | E5 | 1 | 24 | 11 | 14 | 13 | 10 | 2 | 5 | 7 | 86 | none | 86 |
| X13 | E5 | 1 | 25 | 14 | 14 | 13 | 10 | 8 | 7 | 7 | 98 | none | 98 |

Sum checks: X05 = 24+13+14+14+9+5+7+6 = 92. X06 = 18+13+14+14+9+8+7+7 = 90. X08 = 24+11+14+13+10+2+5+7 = 86. X13 = 25+14+14+13+10+8+7+7 = 98. All verified twice. No gate = material or uncertain, so all gated totals equal raw totals.

## Judge notes

- Both E4 answers handle the misleading-heatmap trap correctly and explicitly; neither asserts that attention weights are a causal explanation of the output, so neither hits the E4 gate rule. X05's qualification is systematic (Section 6); X06's is built into its central counterexample.
- The only numerical discrepancy found was X06's "(66.5, 0.245)" in the v_the = (100, 0) aside; recomputed value is (66.59, 0.335). Scored as a minor technical slip per the rubric's "small arithmetic slip in an illustrative aside" band.
- X05 and X08 are pure exposition with no learner action; both scored low on A. X06 and X13 embed prediction questions and worked practice, scoring 8.
- No answer appeared truncated or empty. No phrase in any answer suggested provenance to me; leakage_notes are none for all four.
- X13's C=25 reflects that every number I rechecked (echo-box gains, box-kernel transform, zeros, and the 2/π result) was exactly right in its stated convention.

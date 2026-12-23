# Explanation judge report — J1-2

Weights: C=25, E=14, D=14, R=14, K=10, A=8, V=8, U=7. All four answers are single-turn items.

## Score table

| ID | Item/Turn | C | E | D | R | K | A | V | U | raw/100 | gate | gated/100 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| X05 | E4 | 25 | 14 | 14 | 14 | 10 | 7.5 | 7.5 | 7 | 99.0 | none | 99.0 |
| X06 | E4 | 18 | 14 | 14 | 14 | 9.5 | 8 | 8 | 7 | 92.5 | none | 92.5 |
| X08 | E5 | 25 | 12 | 14 | 13.5 | 10 | 1 | 7.5 | 7 | 90.0 | none | 90.0 |
| X13 | E5 | 25 | 14 | 14 | 14 | 10 | 8 | 8 | 7 | 100.0 | none | 100.0 |

## Evidence notes

**X05.** Correct throughout: the Q/K/V formulas, scaling, row-wise softmax, multi-head shapes, and the toy row (0.102/0.848/0.050 → output ≈ (0.848, 0.052)) all check out. The heatmap is treated as a real row-stochastic matrix and repeatedly distinguished from values, W_O, and later layers; the synthetic matrix is explicitly labelled hand-designed. Its weaker dimensions are usefulness/fit through encyclopedic scope and only a closing checklist as learner action; no material gate.

**X06.** Correct core, with accurate Q/K/V derivations, the three-token attention table and worked output (0.755, 0.335), and strong prediction/check questions that make the learner compute. The one slip is in the illustrative aside: "set v_the = (100, 0), and the same row produces an output of about (66.5, 0.245)" omits the 0.090·(1,1) term; the exact result is (66.59, 0.335). Because this is a non-load-bearing arithmetic slip in an aside and the main example and method are correct, C=18 stays in the minor-slip band and gate=none.

**X08.** Correct throughout: the moving-average/pure-wave intuition, shift-invariance, Fubini proof, Gaussian multipliers, and stated normalization conventions all check out. It is also strongly calibrated, explicitly flagging integrability/regularity assumptions and the limits of the integral argument. Its entry is comparatively formula-first and, with no prediction or exercise, the answer has essentially no active-learning component.

**X13.** Correct and well calibrated: the echo-box multiplier, period-2/4/1 checks, eigenfunction argument, direct Fubini proof, correlation warning, and moving-average problem (H(π) = −2i/π; M(cos πt) = (2/π) sin πt) all check out. The echo filter and shifted-copy/phase picture are a concrete, replayable representation, and the prediction plus problem-with-answers supplies genuine learner action. No material gate.

## Overall note

All four answers present correct core mathematics and clear the gate; the only arithmetic error is X06's non-load-bearing aside, correctly handled as a minor slip rather than a material error. X05 and X13 are the strongest overall (X05 broader and more reference-like, X13 tighter and more active), X06 is likewise excellent but carries the arithmetic deduction, and X08 is rigorous and calibrated but purely expository and formula-first. No leakage signals were noted.

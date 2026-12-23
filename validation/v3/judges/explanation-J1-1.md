# Explanation judge report — J1-1 (session 1)

**Packet:** `explanation-packet-1.md` — items E1–E3 only; no E7 transcripts are present in this packet.
**Weights:** C/25, E/14, D/14, R/14, K/10, A/8, V/8, U/7; `raw` is the sum of the eight scores out of 100. Gate is `material` exactly when C ≤ 14; a `material` or `uncertain` gate caps `gated` at 40.

## Score table

| ID | Item/Turn | C | E | D | R | K | A | V | U | raw | gate | gated |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| X07 | E1 | 25 | 13.5 | 13.5 | 14 | 10 | 4 | 8 | 7 | 95.0 | none | 95.0 |
| X10 | E1 | 25 | 13.5 | 14 | 14 | 10 | 4 | 8 | 7 | 95.5 | none | 95.5 |
| X03 | E2 | 25 | 13.5 | 14 | 14 | 9.5 | 4 | 8 | 7 | 95.0 | none | 95.0 |
| X04 | E2 | 25 | 14 | 14 | 14 | 10 | 8 | 8 | 7 | 100.0 | none | 100.0 |
| X01 | E3 | 25 | 13.5 | 14 | 14 | 10 | 8 | 8 | 7 | 99.5 | none | 99.5 |
| X02 | E3 | 23 | 13.5 | 14 | 14 | 9 | 2 | 8 | 7 | 90.5 | none | 90.5 |

**Gate evidence:** none — no answer contains a material mathematical error, so there is no gate-triggering claim to quote.

## Evidence notes

- **X07 — E1.** A crisp 60-second answer that makes the unit-circle picture do the work: "its unit tangent vector is (−sin θ, cos θ)" and the climb rate is the vertical component, "cos θ". It is well calibrated about the limit it skips ("not enough to also make it fully rigorous"; "What I'm skipping is the bookkeeping") and flags the degree factor ("a factor of π/180"). It poses no actual learner task; the sign checks are narrated ("You can feel the signs") and earn only token-level A.
- **X10 — E1.** Opens by candidly declining the full proof ("Honest answer: no — 60 seconds isn't enough for a complete proof from the limit definition") and then supplies the velocity picture, deriving the tangent by rotating the radius ("Rotate that direction 90° counterclockwise and you get the tangent direction"). Reading only the vertical velocity component carries the why, and the honesty note ("this uses radians") plus the degree factor keep the scope clear. It also invites no sustained learner action; the landmark checks are presented, not asked, so A is token-level.
- **X03 — E2.** Reframes Bayes as "a rule for deciding which possibilities deserve your attention" before the concrete fraud example, whose 1,000-card tree earns the arithmetic ("The pile contains 108 cards: 9 red ones and 99 blue ones"). The odds section, repeated-alert calculation, and independence caveat deepen the why, while the tree, dot rectangle, and "ten-second replay" are truthful, replayable representations. It remains exposition—the replay is a recipe, not a question or prediction put to the learner—and the rate inputs are introduced hypothetically ("Suppose 1%...") rather than discussed as estimates.
- **X04 — E2.** Opens with a concrete fraud alert and a prediction prompt ("Before reading on, write down a guess"), then makes the arithmetic visible in a 10,000-dot wall, bar, and table ("80 / 476 = 20 / 119 ≈ 0.168"). The derivation is "bookkeeping about the same joint event, read from the other direction", and the "What the picture proves, and what it assumes" section is exemplary calibration ("The formula is exact; the inputs are estimates"). Prediction prompts, "Try a second guess before reading on", "A quick check", and "Draw a fresh wall with a different prevalence and shade the flags yourself" give genuine, well-tied active learning; no material error found.
- **X01 — E3.** Corrects the false premise at once ("Hold on, that premise isn't quite right.") and gives both the 90° rotation ("no real eigenvectors at all") and the shear. The surviving-line picture, characteristic-equation derivation, and A^10/diagonalization worked example supply depth, and the fine print explicitly separates motivation from proof ("The picture of surviving lines is motivation, not proof."). Active learning is strong ("Before reading on, guess" about A^10, then a Fibonacci problem), though the answer is long and puts the correction and three-case count before the intuition picture.
- **X02 — E3.** Corrects the premise with a 90° rotation ("no vector stays on its original line"), the shear ("one eigendirection, not two"), and the scalar edge case; the worked matrix, diagonalization, iteration, and ellipse picture are correct. The closing shorthand that "A rotation has no real eigenvectors" overgeneralizes—rotations by 0° or 180° are scalar and do have real eigenvectors—a minor imprecision rather than a material error, since the explicit 90° case and the Δ table are right. It is pure exposition: no question, prediction, or "try it" moment is offered, so A is 2.0.

## Overall note

Packet 1 contains only single-turn E1–E3 (six answers); there are no E7 Turn 1/Turn 2 rows to score. No answer contains a material error or a genuinely uncertain correctness question, so every gate is `none` and every gated total equals its raw total. Active learning and calibration are the main separators: X04 and X01 make prediction/practice and proof-vs-motivation explicit; X02 is exposition-only and has the one minor "rotation" overgeneralization; X07 and X10 are excellent, concise felt explanations whose landmark checks are narrated rather than posed. X04 is the only answer that meets every top anchor (raw 100.0); X01 is just behind (99.5). All eight-score sums and the gate caps were checked twice. Leakage notes: none.

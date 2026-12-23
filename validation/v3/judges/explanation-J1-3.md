# Explanation judge report — J1 (session 3)

Packet: explanation-packet-3.md (E6, E7). Each answer scored independently against the rubric and reference notes. `gate = material` exactly when C ≤ 14; none of the six rows falls in that band.

## Score table

| ID | Item/Turn | C | E | D | R | K | A | V | U | raw | gate | gated |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| X09 | E6 | 24 | 12.5 | 13.5 | 13 | 9.5 | 2 | 6.5 | 6 | 87 | none | 87 |
| X14 | E6 | 24.5 | 13.5 | 14 | 13 | 9 | 7.5 | 7.5 | 7 | 96 | none | 96 |
| X11 | E7 Turn 1 | 25 | 13.5 | 13.5 | 13 | 9.5 | 2 | 7.5 | 7 | 91 | none | 91 |
| X11 | E7 Turn 2 | 25 | 13.5 | 13.5 | 13.5 | 9.5 | 2 | 8 | 7 | 92 | none | 92 |
| X12 | E7 Turn 1 | 25 | 13.5 | 14 | 13.5 | 9.5 | 7.5 | 8 | 7 | 98 | none | 98 |
| X12 | E7 Turn 2 | 25 | 13.5 | 13.5 | 13.5 | 9.5 | 5.5 | 8 | 7 | 95.5 | none | 95.5 |

All eight dimension scores are out of their rubric maxima (C 25, E 14, D 14, R 14, K 10, A 8, V 8, U 7); each raw total is the sum of the eight scores and equals the gated total because every gate is `none`.

## Evidence notes

**X09 — E6 (87, gate none).** Correct throughout: the 90/10 coin's 0.469 bits, the fair-coin/overconfident-model cross-entropy of 1.737 bits, the three-model table (1.500, ≈1.529, ≈1.822 bits) and the binary softmax reduction to ln(1+e^z) − yz all check out; the only blemish is the awkward parenthetical "Low confidence in the model's predictions (low H(q))", which reverses the preceding correct statement that H(q) ≈ 0.469 bits means the model "feels quite certain" and is too slight to be material. Deep derivation (why the log, coding picture, KL identity, maximum likelihood, proper scoring rule, gradient, compression) with thorough calibration (0 log 0, q > 0 support, prefix-code idealization, discrete vs differential entropy). It is, however, a heavily headed ~4,000-word reference article that never asks the learner to do anything ("Pure exposition" → A = 2) and overshoots the request enough to cost on U and V.

**X14 — E6 (96, gate none).** Correct throughout, with all numbers verified: the 99% coin gives ≈0.081 bits; the four-column table gives H(p) = 1.5 bits, H(p,q) ≈ 1.708 bits and an excess of ≈0.208 bits; the worked problem's answers (−ln 0.7 ≈ 0.357, −ln 0.2 ≈ 1.609, 0.5·0.357 + 0.5·1.609 ≈ 0.983 nats) are right. The KL nonnegativity proof and the gradient are derived rather than asserted, and the answer marks units, the idealized code-length caveat, the one-hot vs soft-target distinction and the continuous case's limits. Opens with a concrete coin contrast plus a prediction prompt, and carries genuine active learning ("Work it out before reading on", self-check, closing check), though its representation stays numeric/tabular.

**X11 — E7 Turn 1 (91, gate none).** Correct throughout: the ordered-pair table (BB, BG, GB, GG; 1/4 each), P(BB | at least one boy) = (1/4)/(3/4) = 1/3, and the 1/2 diagnostic (older-child and random-child protocols both legitimately give 1/2) are all right. It also correctly explains the conditional-dependence point: after conditioning, "if you then learned that the older child is a girl, the younger child would have to be a boy". Strong diagnosis of where 1/2 comes from, but it is pure exposition with no concrete learner task (A = 2).

**X11 — E7 Turn 2 (92, gate none).** Correct re-representation: 400 families, cross off the 100 GG, "100 are BB, 100 are BG, and 100 are GB" → 100/300 = 1/3; the table shows "Older is a boy" leaves BB, BG (1/2) while "At least one is a boy" leaves BB, BG, GB (1/3); the two-coin analogy (HH, HT, TH vs HH, HT) is right. It diagnoses the sticking point ("'the other child' only makes sense after you have picked out a particular boy") and re-presents it concretely with several devices. Again no step is given to the learner to perform (A = 2), but the voice and depth are excellent.

**X12 — E7 Turn 1 (98, gate none).** Correct throughout: 1/3 from the four equally likely birth orders, 100/300 from the 400-family count, the three-child transfer case 1/7 (with 1/4 for a named oldest or middle child), and the reporting-rule caveat ("if parents of mixed-sex families decided by a coin flip which sex to mention, then hearing 'at least one is a boy' would give 1/2") all check out. It combines a compelling opening, full derivation and anticipation of the 1/2 intuition with genuine learner action: an initial prediction, "Try it before reading on" on the new three-child case, and a self-check. Very strong on every dimension; not a gate candidate.

**X12 — E7 Turn 2 (95.5, gate none).** Correct re-representation: the three cards (BB, BG, GB) are equally likely because they come from the four birth orders by deleting GG; "the mixed-sex case is not one card; it is two cards"; the per-card "other child" check gives a sister in two of three cases; the $10/$20 bet is fair since (1/3)(20) − (2/3)(10) = 0; and the older-child contrast correctly gives 1/2. It responds to "I don't get it" by diagnosing the exact sentence ("Okay, one of them is a boy, so the other one is a coin flip") and rebuilding it with cards, a bet and a transferable closing question. Its active learning is real but modest: the learner is prompted ("try the 'other child' thought on each card", "Would you take it?") but every answer is supplied in the same paragraph, so there is no deferred step for the learner to do independently (A = 5.5).

## Overall note

No material gates and no `uncertain` rows: all six answers are mathematically sound, and every E7 turn states 1/3. The main separations are pedagogical, not corrective. On E6, both answers are correct and deep, but X14 is the better-calibrated fit: it is far tighter and embeds prediction, self-check and worked problems, whereas X09 is an exhaustive reference article with zero learner action and a noticeable length over-shoot. On E7, both transcripts explain 1/3 correctly and calibrate the protocol issue; X11 is clear and concrete but pure exposition in both turns, while X12 adds a prediction and a transfer task in Turn 1 and a genuinely responsive card/bet re-representation with Socratic prompts in Turn 2 (tempered because the prompts are answered in text). All row sums were recomputed and cross-checked: 87, 96, 91, 92, 98, 95.5; every gated total equals its raw total. Leakage notes: none.

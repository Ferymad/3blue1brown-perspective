# Visual judge report — vis-glm-1 (J-V2, session 1)

## Per-artifact scores

### V-A — Task A (derivative of x²: secant becomes tangent)
- Scores: T=25/25, C=14/15, Y=11.5/12, P=14/15, L=12/13, G=14.5/15, S=5/5
- raw_total: 96.0/100
- gate: none
- gated_total: 96.0/100
- gate_evidence: n/a — every sampled readout agrees with the geometry: key_2 (t7.7) shows h=0.50, slope=4.50, with the yellow secant drawn from P(2,4) through Q(2.5, 6.25) on the curve (line reaches ≈13 at x=4, correct for slope 4.5) and the dashed tangent crossing the x-axis at x=1 (y=4x−4); key_3 (t14.3) shows h=0.01, slope=4.01 with secant and tangent visually coincident; key_4 (t20.9) shows the solid tangent slope 4 through (2,4) with the boxed d/dx x² = 2x and "2x = 2·2 = 4". No falsehood found in any sampled frame.
- strengths:
  - Slope panel is honest and self-documenting: m_secant = ((2+h)²−4)/h = 4+h, with h and slope matching at every sampled value (2.00→6.00 at contact tile 3; 0.50→4.50 in key_2; 0.25→4.25, 0.10→4.10, 0.01→4.01 in tiles 9–10/key_3). The accumulated h/slope table reinforces the convergence pattern.
  - Geometry is exact: P and Q sit on y = x² (key_2: Q at (2.5, 6.25)), the h bracket shrinks visibly from tile 3 (spanning x=2→4) to a tick at key_3, and the tangent's x-intercept at x=1 confirms y=4x−4.
  - The reveal order matches the idea: curve intro (~t2), secant with clearly visible h≈2 held ~2–3 s (tiles 3–4), progressive h-shrink through ~t4.8–14.4, then the "THE LIMIT" panel with d/dx x² = 2x, "2x = 2·2 = 4", and "The 4 is 2x evaluated at x = 2" held for the last ~5–6 s (tiles 13–16, key_4).
  - Final frame is clean and complete: tangent solid green labeled "tangent : y = 4x − 4", caption "The tangent is the limit of the secants."
- weaknesses:
  - The tangent (dashed) is revealed as early as contact tile 3 (~t3.4) while h is still 2, which slightly deflates the "secant becomes tangent" drama; the dashed-target design is defensible but makes tiles 3–12 partly redundant with the final state.
  - At h=0.01 (key_3) the P and Q labels and dots nearly merge, and the h bracket collapses to a small tick; a brief moment of crowding around x=2.
  - The word "secant" never labels the yellow line itself — it is identified only through the yellow m_secant readout and the yellow Q point; a viewer must connect the color.
  - The transition frame at contact tile 12 (~t15.8) shows the whole right panel mid-fade at reduced opacity; legible intent, but it is a moment where nothing is fully readable.
- leakage_notes: none — the styling (dark background, serif math labels) is generic; nothing identified a tool or author.

### V-B — Task B (North Pier Bike Share animated bar chart)
- Scores: T=25/25, C=14/15, Y=11.5/12, P=15/15, L=12.5/13, G=14/15, S=5/5
- raw_total: 97.0/100
- gate: none
- gated_total: 97.0/100
- gate_evidence: n/a — all eight bar values match the supplied data (6.8, 7.4, 11.2, 16.5, 22.9, 26.4, 28.7, 25.1; key_3 t11.7 and key_4 t17.1); the y-axis starts at 0 with ticks 0/8/16/24/32 and heights are proportional (Jan 6.8 just under the 8 gridline, Jul 28.7 just under 32, Aug 25.1 just above 24); annotations are true: "Jan–Aug total: 145.0 thousand trips" (6.8+7.4+11.2+16.5+22.9+26.4+28.7+25.1 = 145.0), "August dip: 3.6 thousand fewer trips than July" (28.7−25.1=3.6), "July peak: 28.7 thousand trips"; the hypothetical note is on every frame.
- strengths:
  - Faithful data encoding: zero baseline, sensible ticks to 32, every bar labeled with its exact value in thousands, matching the axis unit "Trips (thousands)" (key_3, key_4).
  - Clear reveal structure: bars grow month by month from ~t0.6 to ~t13 (one bar every ~1.1–1.4 s, contact tiles 1–11), the July peak is highlighted in yellow while Aug grows, then the three annotations fade in (~t12.9–14.1) and the full annotated chart is held for roughly the last 4.5 s (tiles 13–16, key_4).
  - All required annotations are present and true — total 145.0, the quantified August dip (3.6 thousand), and the boxed July-peak callout with an arrow to the Jul bar — satisfying the "July peak + at least one other true observation" requirement twice over.
  - Hypothetical labeling is constant and specific: subtitle "Hypothetical monthly trips for the fictional North Pier Bike Share · Jan–Aug 2025" plus footer "Hypothetical data: inputs/bike_share_trips.csv …" on every sampled frame.
- weaknesses:
  - The footer hypothetical/source note is small and relatively low-contrast grey on the dark background; it is legible at full resolution (key_4) but is the dimmest text on screen.
  - The "July peak" callout box sits directly above the plot and its arrow terminates right at the "28.7" value label, so the peak annotation and the bar's value label are stacked closely (key_4); readable, but the tightest spot in the layout.
  - The chart makes no explicit comparison of July to January (July ≈ 4.2× January); the total and dip annotations carry the "other true observation" requirement, so this is only a missed enrichment, not an error.
- leakage_notes: none — the style is a generic dark dashboard/chart look; nothing identified a tool or author.

## Summary table

| Artifact ID | Task | Raw /100 | Gate | Gated /100 |
|---|---|---:|---|---:|
| V-A | A — derivative of x² | 96.0 | none | 96.0 |
| V-B | B — bike-share bar chart | 97.0 | none | 97.0 |

## Judge notes

- **Still-frame timing limitation.** I could not play either video. Timing/pacing scores are inferred from the 16 evenly spaced contact-sheet tiles (V-A: 22 s → ~1.4 s spacing; V-B: 18 s → ~1.1 s spacing) plus the four full-resolution key frames. State changes and holds are clear enough in both sheets to score timing with reasonable confidence, but sub-second moments (e.g. whether individual bar grows are eased, exact fade durations, whether any transient frame contains a glitch) cannot be verified from samples. Contact-sheet labels and layout are evaluator additions and were not scored.
- **Required-state sampling.** Everything the briefs require was visible in the sampled frames for both artifacts; no score rests on a state that was assumed but unseen. For V-B, the August bar's growth is only sampled once before it settles (tile 12) — a faster viewer-facing moment that could not be verified frame-by-frame, but its final labeled state (25.1) is confirmed.
- **Arithmetic double-check.** V-A: 25 + 14 + 11.5 + 14 + 12 + 14.5 + 5 = 96.0 ✓. V-B: 25 + 14 + 11.5 + 15 + 12.5 + 14 + 5 = 97.0 ✓. Both gates `none`, so gated totals equal raw totals. Half-point awards (11.5, 14.5, 12.5) are within the rubric's "whole or half point" allowance.
- **Gate reasoning.** No material falsehood was found in either artifact. V-A's slope readouts agree with the drawn secants at every sampled h, and the tangent is exactly y = 4x − 4 through (2,4). V-B's bars are proportional from a zero baseline and every annotation is arithmetically true. Neither gates.
- **Leakage.** None observed in either packet. No condition or authorship was inferred, and no styling impression affected any score.

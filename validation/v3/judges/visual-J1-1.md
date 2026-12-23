# Visual judge report — J-V1 (session 1), report visual-J1-1

Blind scoring from the supplied contact sheet and four full-resolution key frames per artifact, for V-A (Task A, derivative of x²) and V-B (Task B, bike-share bar chart). Only the judge instructions, reference notes, packet, the two task briefs, and the listed images were read. Scores are ordinal rubric judgments, not measurements.

## Score table

| Artifact | T | C | Y | P | L | G | S | raw | gate | gated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| V-A | 24.5 | 14.0 | 12.0 | 14.0 | 12.5 | 14.5 | 5.0 | 96.5 | none | 96.5 |
| V-B | 25.0 | 14.0 | 11.5 | 13.5 | 13.0 | 14.0 | 5.0 | 96.0 | none | 96.0 |

Arithmetic check: V-A 24.5 + 14.0 + 12.0 + 14.0 + 12.5 + 14.5 + 5.0 = 96.5; V-B 25.0 + 14.0 + 11.5 + 13.5 + 13.0 + 14.0 + 5.0 = 96.0. Both gates are `none`, so gated_total equals raw_total in each case.

## Per-artifact scores and evidence

### V-A — Task A (Derivative of x²: secant becomes tangent)

- Scores: T=24.5/25, C=14.0/15, Y=12.0/12, P=14.0/15, L=12.5/13, G=14.5/15, S=5.0/5
- raw_total: 96.5/100
- gate: none
- gated_total: 96.5/100
- gate_evidence: n/a — no material falsehood or misleading encoding found. Checked against the reference notes: t=7.7 s (h=0.50, slope=4.50, Q=(2.5, 6.25) on y=x², gold secant through P=(2,4) and Q, green dashed tangent through (1,0), (2,4), (4,12) i.e. y=4x−4); t=14.3 s (h=0.01, slope=4.01, table rows 6.00/5.00/4.50/4.25/4.10/4.01 all equal 4+h, secant visually coincident with tangent); t=20.9 s (tangent at (2,4) slope 4, y=4x−4, d/dx x²=2x, 2x=2·2=4). Contact-sheet intermediates h=1.96→5.96 and h=0.44→4.44 are also correct.

Evidence notes:

1. Every sampled state is truthful against the reference geometry: at t=7.7 s (key 2) h=0.50 and slope=4.50, Q=(2.5, 6.25) sits on y=x², the gold secant runs through P=(2,4) and Q with slope 4.5, and the dashed green tangent passes through (1,0), (2,4) and (4,12), i.e. y=4x−4; at t=14.3 s (key 3) h=0.01 and slope=4.01 with the secant visually coincident with the tangent; at t=20.9 s (key 4) the tangent at (2,4) is y=4x−4 with slope 4, d/dx x²=2x is stated, and 2x=2·2=4 is correct.
2. The table rows 2.00→6.00, 1.00→5.00, 0.50→4.50, 0.25→4.25, 0.10→4.10, 0.01→4.01 all satisfy 4+h, and the contact-sheet in-between readouts h=1.96→5.96 (row 1, col 4) and h=0.44→4.44 (row 2, col 3) are likewise correct and match the plotted points; the only imperfection is that the table lists milestones only, so these transient values briefly appear without a matching row.
3. Nothing required is omitted: the title, labeled x/y axes, y=x², P and Q with coordinates, the h bracket (clear at h=2.00–0.50; at h=0.01 a tiny tick with the h label), the slope readout, the tangent equation, "As h → 0, the slope 4 + h heads to 4", "The tangent is the limit of the secants", and the boxed final rule are all present.
4. From the ordered contact sheet, the axes hold at 0 s, the curve arrives by the second tile (~1.5 s), and the full h=2.00 panel (formula, readout, table, P/Q/secant/tangent) is on screen by the third tile (~2.9 s); h then decreases through 2.00 → (1.96) → 1.00 → 0.50 → (0.44) → 0.25 → 0.10 → 0.01 with roughly 1.5 s between visible changes, the h=0.01 state is held for three tiles (through ~16 s; key 3 at 14.3 s), a dimmed cross-fade tile follows, and the final limit panel is complete from ~17.5 s and unchanged at the last three sampled times (key 4 at 20.9 s).
5. Legibility is high in the 1080p keys: the gold h/slope readout dominates the right panel, the plot's cyan curve, gold secant, green tangent and white P each carry a text label, and no text overlaps or clips, though the right panel is dense (worked fraction + readout + table + two caption lines) and all of it appears in a single reveal at ~2.9 s.
6. It teaches the intended point explicitly: the worked fraction ((2+h)²−4)/h = 4+h and the live readout show why the slope is 4+h, the accumulating table and shrinking h show it heading to 4, and the closing "at x=2: 2x = 2·2 = 4" plus "The 4 is 2x evaluated at x=2" tie the tangent's slope to d/dx x²=2x.

Strengths:
- Geometry and algebra agree at every sampled state, including the in-between readouts (t=4.4 s and ~8.8 s states on the sheet).
- Explicit derivation, live value pair (h, slope), and an accumulating table make "slope = 4 + h → 4" visible, not asserted.
- Clear dwell on h=0.01 (~3 s) and a ~4.4 s final hold; key 4 at 20.9 s is a clean, fully readable end state.
- Consistent semantic colouring (cyan curve, gold secant/Q/slope, green tangent/rule, white P) and a clear climax at "THE LIMIT".

Weaknesses:
- Table rows lag the transient readouts (1.96 and 0.44 appear with no row); cosmetic only.
- The tangent is already drawn as a dashed target from the first plotted state, so the "becoming" reads as approach-to-target rather than a discovery; labelled and logically ordered, but less dramatic.
- At h=0.01 the h bracket degenerates to a tick; the numeric readout carries the gap.
- Dense single reveal of the whole formula/legend/table block at ~2.9 s; it works only because the panel then persists for ~13 s.

leakage_notes: No author, tool, watermark, or condition identifier appears in any frame. The dark-navy palette and LaTeX-style math are stylistically reminiscent of common programmatic explainer tooling, but this impression was ignored and had no effect on scoring.

### V-B — Task B (Animated bar chart: North Pier Bike Share)

- Scores: T=25.0/25, C=14.0/15, Y=11.5/12, P=13.5/15, L=13.0/13, G=14.0/15, S=5.0/5
- raw_total: 96.0/100
- gate: none
- gated_total: 96.0/100
- gate_evidence: n/a — no material falsehood or misleading encoding found. Zero baseline and proportional heights verified against the 0/8/16/24/32 grid in key 4 (t=17.1 s); all eight values (6.8, 7.4, 11.2, 16.5, 22.9, 26.4, 28.7, 25.1) match the CSV; total 145.0, peak July 28.7, and August dip 28.7−25.1=3.6 are all correct; units are consistent ("Trips (thousands)"); hypothetical status is prominently labeled.

Evidence notes:

1. All data claims are true: the eight bars sit on a true zero baseline and scale correctly against the 0/8/16/24/32 grid (about 15 px per unit), with measured tops matching 6.8, 7.4, 11.2, 16.5, 22.9, 26.4, 28.7 and 25.1 within roughly a pixel, and July is the tallest and gold-highlighted.
2. Units and framing are honest: the y-axis is "Trips (thousands)", the x-axis "Month" with Jan–Aug, the title "Trips climbed to a July peak, then dipped in August" matches the data (strict climb Jan→Jul, then 28.7→25.1), and the hypothetical status is prominent in the subtitle ("Hypothetical monthly trips for the fictional North Pier Bike Share · Jan–Aug 2025") and repeated in the footer.
3. The final 17.1 s key frame states "Jan–Aug total: 145.0 thousand trips" (sum = 145.0), "August dip: 3.6 thousand fewer trips than July" (28.7 − 25.1 = 3.6) and "July peak: 28.7 thousand trips" with a gold callout and arrow to the July bar — all true and consistent with the bars, with no false or loose annotation.
4. The reveal is month-by-month in chronological order: key frames show one bar at 0.9 s, four bars (Jan–Apr) at 6.3 s, seven bars (Jan–Jul, July already gold) at 11.7 s, and the fully annotated chart at 17.1 s; the contact sheet confirms the one-bar-at-a-time build and shows the annotations fading in only after the eighth bar (a dim "Jan–Aug total" box appears one tile before the other callouts), with the complete chart repeated across the closing tiles.
5. Pacing is steady rather than rushed (~1.7–1.8 s per bar) and the data-before-annotation order is logical, but the three callouts arrive late: at 65% (11.7 s) none is visible yet, so reading the total and the August-dip sentence depends on the final seconds, which is the main pacing question that stills cannot fully settle.
6. Clarity and legibility are excellent at 1080p: clear title → subtitle → plot → annotations hierarchy, bold white values above the bars, gold used only for the July highlight/callout, strong cyan/gold-on-navy contrast, and no overlap in any key frame; the smallest text (footer and the grey "August dip" line, roughly 22–26 px) remains readable, and the only mild weaknesses are the coarse 8-unit y ticks (exact magnitudes come from the value labels) and the lower visual weight of the August-dip line relative to the total box.

Strengths:
- Every value, axis, highlight, and annotation is true; zero baseline and bar heights verified in full-resolution key 4 (t=17.1 s).
- Excellent chart legibility: bold value labels on every bar, a clear zero baseline, July distinguished by colour, value colour, callout box, and arrow (redundant, not colour-only).
- Orderly month-by-month reveal in chronological order makes the winter→July climb and August dip visible as they happen; July turns gold as soon as it becomes the peak.
- Prominent "hypothetical" labelling in both subtitle and footer; clean held final composition at t=17.1 s with no overlap or clipping.

Weaknesses:
- Annotation reveal is late: no callout is visible at 65% (11.7 s); the total box first appears dimly, then the August-dip line and July callout, leaving a relatively short window for reading everything (complete by 17.1 s; held through the closing tiles).
- Y ticks only every 8 units, so intermediate magnitudes are read from labels rather than the axis.
- Footer and the August-dip sentence are small and low-emphasis; the key "then dipped" turn is visually subordinate to the total box.
- Early frames are top-heavy (large empty plot/annotation area while only one or two bars exist).

leakage_notes: None observed — no names, logos, watermarks, or tool identifiers in any frame; generic chart styling only.

## Summary table

| Artifact ID | Task | Raw /100 | Gate | Gated /100 |
|---|---|---:|---|---:|
| V-A | A — Derivative of x² | 96.5 | none | 96.5 |
| V-B | B — North Pier Bike Share bar chart | 96.0 | none | 96.0 |

## Judge notes

- **Still-frame timing limitation.** I could not play, scrub, or hear the videos (silent by design), and no audio was scored. Pacing scores rest only on the 16-tile ordered contact sheet and the four full-resolution key frames at 0.9 / 6.3 / 11.7 / 17.1 s (V-B) and 1.1 / 7.7 / 14.3 / 20.9 s (V-A). The contact-sheet tile timestamp labels were too small to read reliably at the supplied sheet resolution, so I did not assign exact per-tile times; tile positions below are described by row/column order. Easing, motion smoothness, per-frame jitter, and the exact durations of holds and fades (A's dimmed cross-fade tile; B's annotation fade-in) could not be measured. Where tile ordering and key-frame times were hard to reconcile, I anchored timing on the labelled key frames and scored pacing conservatively (V-B P=13.5). This limitation is the main reason neither artifact receives full marks on P.
- **Omissions.** No brief-required element is missing from either artifact: V-A shows all required labels, the secant-to-tangent geometry, slope readout, tangent equation, and general rule; V-B shows all eight months with values, zero baseline, labeled axes, hypothetical note, July peak callout, and two further true observations (total and August dip) plus a held final frame.
- **Rubric ambiguity.** V-A's tangent is introduced as a dashed target line from the first plotted state rather than only after the secant animation. The brief allows design freedom and the reference notes only require a logical reveal; I treated this as a legitimate choice and reflected it as a minor pacing/teaching nuance only, not a truth or spec issue. V-A's slope formula is displayed at h=0.01, never at h=0, so no undefined-at-zero claim is made.
- **Suspected defects.** None material. Cosmetic only: V-A's table rows lag transient readouts (1.96, 0.44) and its h bracket nearly vanishes at 0.01; V-B's y ticks are coarse and its secondary text is small. No gate conditions are triggered: V-A T=24.5 > 14, V-B T=25.0 > 14.

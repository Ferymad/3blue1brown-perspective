# Visual judge report — J-V1 (session 2)

- Judge: independent blind visual judge `vis-ds-2` (J-V1, session 2)
- Packet: `judging/visual-packet-2.md`
- Artifacts judged: **V-C** (Task C, matrix on grid) and **V-D** (Task D, Fourier epicycles)
- Scope: read only the judge instructions, the visual reference notes, the packet, the two task briefs, and the listed contact sheets / key frames. No source, logs, manifests, keys, other judge reports, other artifacts or candidate files were opened; no web or other tools were used beyond reading the listed images and writing this report.
- Basis: 16-frame contact sheets plus four full-resolution key frames per artifact (1080p). Silent by design; no audio, playback or source was available or used.

## Score table

| Artifact | T /25 | C /15 | Y /12 | P /15 | L /13 | G /15 | S /5 | raw /100 | gate | gated /100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| V-C (Task C) | 25.0 | 14.0 | 11.5 | 13.5 | 12.0 | 14.0 | 5.0 | 95.0 | none | 95.0 |
| V-D (Task D) | 22.5 | 12.0 | 11.5 | 14.0 | 11.5 | 14.5 | 5.0 | 91.0 | none | 91.0 |

Arithmetic double-check: V-C 25.0+14.0+11.5+13.5+12.0+14.0+5.0 = **95.0**; V-D 22.5+12.0+11.5+14.0+11.5+14.5+5.0 = **91.0**. Both truthfulness scores are above the 14-point gate threshold, so `gate = none` and `gated_total = raw_total` for both.

---

### V-C — Task C

- Scores: T=25.0/25, C=14.0/15, Y=11.5/12, P=13.5/15, L=12.0/13, G=14.0/15, S=5.0/5
- raw_total: 95.0/100
- gate: none
- gated_total: 95.0/100
- gate_evidence: n/a — no wrong claim, wrong geometry, wrong arithmetic, or misleading encoding found in any frame. T = 25 is above the cap threshold.
- Evidence notes:
  1. **Truthfulness / geometry.** At 6.01 s the original picture is exact: the integer grid is square (about 133 px per unit), the cyan unit square fills exactly one cell with its corner at the origin, î=(1,0) and ĵ=(0,1) sit on the axes, and the right card shows M=[[3,1],[2,2]] with the first column green and the second orange, tagged Mî and Mĵ beneath. At 16.31 s the green arrow ends at Mî=(3,2) and the orange arrow at Mĵ=(1,2), both on grid intersections; the fourth vertex is (4,4), the origin and the cyan original square have not moved, and the thin transformed grid is the image lattice (steep lines parallel to (1,2), shallow lines parallel to (3,2)); the whole-grid motion between these states is consistent with a single linear map.
  2. **Truthfulness / arithmetic and annotations.** Every quantitative claim checks out: Mî=(3,2), Mĵ=(1,2), "det M = 3·2 − 1·2 = 4", "unit square: area 1", "image: area 4", "area = 4" inside the brown parallelogram, "area scale = 4", and the closing caption "The columns tell you where the basis vectors go." is true for this matrix. No label contradicts another or the drawing.
  3. **Pacing.** The 17.17 s runtime is in spec and the overall arc is logical, but the opening is slow: the 0.86 s key frame is almost empty (title plus barely visible axes), and contact-sheet row 1 tiles 2–3 (~1.6–2.7 s, estimated) show only a faint empty grid; the full original scene is readable by row 1 tile 4 (~3.8 s) and held through ~6.5 s. The morph occupies roughly 6.5–9 s (row 2 tiles 7–8: first a slightly tilted, still-small image square, then the full tilted grid and parallelogram), after which the image arrows, Mî/Mĵ tags and area labels are already present at ~9.1 s (row 3 tile 1), the det formula, legend and closing caption fade in around ~10.5–11.5 s, and the complete state is held from about ~12 s to the end (last four tiles plus the 16.31 s key frame).
  4. **Transient blemish.** At 11.16 s the grid and parallelogram are already final, but "det M = 3·2 − 1·2 = 4", the two legend lines and the "area scale = 4" box are still semi-transparent, so this key frame looks washed out. This is an intentional fade-in (the same elements are solid at 16.31 s), not an inconsistency, but it is the least legible moment of the video.
  5. **Clarity, labels and legibility.** The two-panel hierarchy (large title; grid left; matrix card right) is clear, labels do not collide, and the main text is large and high-contrast at 1080p; the original vectors are cyan/yellow and the image vectors green/orange, with the same colours carried by the matrix columns and the mapping rows, and each arrow is also named on-canvas. Minor gaps: the integer grid has no numeric tick labels or axis names (the labelled unit vectors and unit square fix the scale), the cyan unit-square fill is mostly covered by the brown image fill in the final state so the original cell is carried mostly by its outline and its left-hand label, and the small gray closing caption is the dimmest text.
  6. **Teaching and polish.** The reveal order follows the idea (grid and unit square first, then matrix and column-to-image mapping, then the deformation, then the area/determinant readout and takeaway), and the final composition lets a newcomer see that the columns are where the basis vectors land and that the unit area 1 becomes area 4 while det M = 4; the link to |det M| is shown numerically and by the geometry rather than derived, which is a teaching ceiling, not an error. Styling is cohesive (serif math, sans UI, restrained navy/cyan/amber/green/orange palette), transitions are clean, and no element is clipped, glitched or left messy in the last frame.

- strengths:
  - Exact, column-correct linear algebra with the drawing to match (6.01 s and 16.31 s key frames); the image grid is the genuine image of the integer grid.
  - Whole-grid deformation (contact-sheet row 2 tiles 7–8) makes the linear map visible, and the final state is held roughly five seconds with all labels readable.
  - Strong redundant encoding: colour, position, Mî/Mĵ tags under the columns, the mapping rows, the det computation, the area tags and the boxed "area scale = 4" all agree.
- weaknesses:
  - Slow start (~2.7 s of title and faint empty grid; 0.86 s key frame nearly blank).
  - Mid-fade at 11.16 s leaves the determinant/legend/area-scale text washed out; the final cyan unit square is partly overpainted by the image fill.
  - Grid is unnumbered and the area-scale/determinant equality is asserted rather than explained (minor clarity/teaching nits only).
- leakage_notes: none — no tool name, watermark, author or condition identifier appears in any frame; generic dark-theme math-explainer styling was ignored for scoring.

---

### V-D — Task D

- Scores: T=22.5/25, C=12.0/15, Y=11.5/12, P=14.0/15, L=11.5/13, G=14.5/15, S=5.0/5
- raw_total: 91.0/100
- gate: none
- gated_total: 91.0/100
- gate_evidence: n/a for the gate (T = 22.5 is above the 14-point threshold). The one correctness blemish is a notation mismatch, not a material misrepresentation: the header writes the truncation as "k odd, k ≤ N", while the headline and stage labels use N as a count of terms — at 17.1 s and 24.98 s the screen reads "N = 5 terms" with "k = 1, 3, 5, 7, 9", and at 9.21 s it reads "N = 3 terms" with "k = 1, 3, 5". Read literally with N=5, "k ≤ N" would keep only k=1,3,5; the explicit k-lists, the drawn circles, the trace and the quoted peaks all correspond to the listed terms, and the stated series, radii law, speeds, target and convergence claims are true. A viewer would not walk away with a false belief or a wrong method, so this is recorded as minor imprecision in T, not material.
- Evidence notes:
  1. **Truthfulness / numerics.** The mathematics on screen checks out against the reference notes: the top formula is the correct odd-harmonic partial sum S_N(θ) = (4/π) Σ_{k odd} sin(kθ)/k; each stage's k-list matches the circles drawn, and at 24.98 s the radii are right (k=1,3,5,7,9 with r=4/(kπ) ≈ 1.273, 0.424, 0.255, 0.182, 0.141; the first yellow vector is ≈170 px against a ≈134 px/unit vertical scale, and the circles shrink geometrically). The quoted peaks are accurate: N=3 peak ≈1.188 (+0.188), N=4 peak ≈1.184 (+0.184), N=5 peak ≈1.182 (+0.182) agree with direct evaluation (1.1884, 1.1842, 1.1823), and the final blue trace genuinely overshoots the +1 dashed line and undershoots −1 by that amount.
  2. **Honesty / projection.** The chain's vertical projection is shown explicitly rather than merely asserted: at 9.21 s and 17.1 s the white chain-tip dot sits at the same height as the white dot on the plotted partial-sum curve with a horizontal connector, and a short cyan vertical segment at the left of the plot marks the projected height; at 24.98 s the chain is horizontal (θ=2π), the tip is at the sum of the radii, and the curve ends at (2π, 0). The final caption says "Finite N: close, but not the square wave", "Gibbs overshoot persists: +0.182 above +1", "At jumps S_N → 0 (the midpoint), never ±1" and "Not the 2D tip path: only the projection converges", while the lower-left legend says "Blue trace: tip height vs θ (vertical projection)"; the target is dashed, +1 on (0,π) and −1 on (π,2π), with jumps at 0, π, 2π. The N=1 caption correctly derives the odd-only rule from s(θ+π)=−s(θ) and s(−θ)=−s(θ).
  3. **The error (notation).** The only false note is the header's truncation label: "k ≤ N" conflicts with "N = 5 terms" listing k=1,3,5,7,9 (the same clash is present at "N = 3 terms", k=1,3,5 at 9.21 s, and "N = 4 terms", k=1,3,5,7 in the row-3 contact tiles). The correct bound for a count N would be k ≤ 2N−1; the animation clearly uses N as the number of terms everywhere else. Because the terms, radii, speeds, trace and every stated numerical value are correct and the k-list is explicit, this does not mislead about the series or its convergence and I score it as a small labelling inconsistency inside the "truthful, minor imprecision" band (T=22.5), not as a material error.
  4. **Pacing.** The 26.3 s runtime is in spec, and the five-stage escalation is well timed: N=1 from the start to ~4 s (chain at angle 0 at 1.32 s; the blue sine is already rising in contact-sheet row 1 tile 2, ~2.5 s), N=2 through ~8 s (row 1 tile 4 and row 2 tile 1, ~5.8–7.4 s, where the caption adds the 1/k explanation), N=3 through ~13 s, N=4 through ~16.5 s, and N=5 from ~17 s to the end. Each stage re-sweeps θ from 0 while the completed lower-N traces stay as pale ghosts, so the improvement is cumulative and directly comparable; the complete N=5 trace with the yellow "peak ≈ 1.182" dot and label is on screen from roughly 20.5–22 s and is held to 26.3 s (last three to four row-4 tiles and the 24.98 s key frame), long enough to read.
  5. **Clarity and legibility.** The bold cyan partial sum dominates the plot and the yellow peak marker on the first positive hump is easy to find, but the final frame is busy: four pale ghost curves cross the dashed target and each other around ±1, and the Gibbs excess is only about 24 px above the +1 line at 1080p, so the "peak ≈ 1.182" annotation is doing essential work. The frame also carries a lot of small secondary text: the lower-left three-line explanation is gray/dim, the N=2 stage adds two dim lines beneath "Amplitudes shrink like 1/k." — a Fourier-coefficient integral for b_k and a line attributing the 1/k decay to integrating sin(kθ) (visible in contact row 2 tile 1, ~7.4 s; as legible as the downscaled sheet allows me to read) — and the pale ghosts and those lines are the lowest-contrast elements. Main captions, axis labels (S_N(θ), θ, +1, 0, −1, π/2, π, 3π/2, 2π) and the two-column harmonic legend are large, crisp and readable at 1080p.
  6. **Teaching fit and omissions.** This is a genuinely instructional artifact: it states and partly justifies the odd-only rule, ties the 1/k amplitude decay to the coefficient integral and to visibly shrinking radii, and builds N=1→5 so the viewer watches the flat tops flatten, the jumps steepen and the overshoot persist and shrink only slightly (0.188→0.184→0.182) while never reaching ±1 at the jumps; the final caption crystallises the honest takeaway including the projection-versus-2D-path point. The main omissions are that the "why 1/k" integral is shown only briefly and dimly during one stage (no held recap) and that the N-count/truncation notation clash slightly blurs what N means. Presentation is cohesive and glitch-free: dark navy ground, serif math with sans captions, a purposeful five-colour harmonic palette that matches circles to legend bullets, and no clipped elements.

- strengths:
  - True, verifiable and honest content: correct series, radii, speeds, target and peak values; the projection is physically drawn (9.21 s, 17.1 s, 24.98 s) and the "not the 2D tip path / not the square wave / overshoot persists / midpoint 0 at jumps" statements are all explicitly on screen.
  - The staged N=1→5 build with ghost overlays and per-stage peak numbers makes convergence and persistent Gibbs overshoot visible, not just claimed.
  - Long final hold with the annotated peak; systematic labels (current N and k-list, harmonic radii with approximations, axes and ticks, trace/target legend).
- weaknesses:
  - "k ≤ N" in the header formula conflicts with "N = n terms" and a k-list running to 2N−1 (minor but real notation slip; T docked, gate stays none).
  - Dense final frame: four pale ghost curves tangle with the target and each other; low-contrast, small gray text for the lower-left explanation, the brief N=2 derivation and the ghosts.
  - The reason for the 1/k amplitudes gets only a short, dim appearance during the N=2 stage.
- leakage_notes: none — no tool name, watermark, author or condition identifier appears in any frame; dark-theme math-explainer styling was ignored for scoring.

---

## Timing limitation, gate and leakage notes

- **Still-frame limitation.** Both artifacts are silent by design and were judged from 16 evenly spaced tiles plus four 1080p key frames at roughly 5%, 35%, 65% and 95% of duration. The timestamps printed on the contact-sheet tiles were not legible in the supplied contact-sheet image, so tile times quoted above are estimates from even spacing — approximately `(i − 0.5) × duration / 16` — and are marked "~"; exact times are cited only for the key frames (V-C: 0.86, 6.01, 11.16, 16.31 s; V-D: 1.32, 9.21, 17.1, 24.98 s). I could not observe rotation smoothness, fade rates, exact stage boundaries, or whether V-D's sweeps run at constant angular speed; in particular the exact length of the final holds is bracketed from the sampled tiles (V-C ~12→17.17 s; V-D ~20.5/22→26.3 s), not measured. Pacing scores are therefore inferences from state changes and holds, as the rubric requires.
- **Gate handling.** V-C T=25.0 and V-D T=22.5, both > 14, so `gate = none` and no cap applies; `gated_total` equals `raw_total`. The V-D `k ≤ N` versus "N = n terms" mismatch was checked against the material-error list in the reference notes (radius law, speeds, phase, target, trace fidelity, honesty about the finite sum): it is none of those and does not change any conclusion, so it is scored as minor imprecision, not `material` and not `uncertain`.
- **Leakage.** No frame exposed a tool, template, author, watermark, or condition label. Both artifacts use a competent dark-theme math-explainer idiom (serif equations, bright accents on navy), and V-C adds a slide-like card; these are generic design choices, had no influence on any score, and no attempt was made to guess the producer or condition.
- **Evidence limitation on the N=2 derivation lines.** The Fourier-coefficient integral and the "integrating sin(kθ) gives 1/k" line in V-D were read only from the downscaled contact sheet (row 2 tile 1); the text is dim there. I am confident of its presence and gist (coefficient integral; 1/k from integrating the sine), and it is not used as a load-bearing truth claim; the G and L scores only credit it as a brief, low-contrast explanation.

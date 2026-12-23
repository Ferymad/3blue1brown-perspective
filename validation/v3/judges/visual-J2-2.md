# Visual judge report — J-V2 (session 2, judge "vis-glm-2")

Blind judging from contact sheets and key frames only. Artifacts V-C (Task C, 17.167 s) and V-D (Task D, 26.300 s). Arithmetic double-checked.

## Per-artifact scores

### V-C — Task C (matrix on grid and unit square)
- Scores: T=24/25, C=14/15, Y=11/12, P=13/15, L=10/13, G=14/15, S=5/5
- raw_total: 91/100
- gate: none
- gated_total: 91/100
- gate_evidence: n/a — no material falsehood found
- strengths:
  - Basis-image mapping is correct and unambiguous: key_2 (6.01 s) shows î=(1,0) ↦ Mî=(3,2) and ĵ=(0,1) ↦ Mĵ=(1,2), with the matrix columns color-matched (green column 1, orange column 2); no row/column swap.
  - Geometry checks out in the key frames: at 11.16 s the green arrow tip sits at ~(3,2) and the orange tip at ~(1,2) on the plotted grid, the parallelogram apex is at (4,4), and det M = 3·2 − 1·2 = 4 with "area scale = 4" and legend "unit square: area 1 / image: area 4" (16.31 s).
  - Reveal order is logical (grid → unit square + basis vectors → matrix → column mapping → grid transform → area/determinant) and the full final state is held from roughly 11 s to 17.17 s, visible across contact tiles 11–16.
  - The takeaway caption "The columns tell you where the basis vectors go." (key_3/key_4) crystallizes the core insight, and the origin stays fixed with the transformed lattice visibly spanning both column directions.
- weaknesses:
  - Axes carry no tick numerals or x/y names (key_2–key_4); coordinates are only inferable from the arrow labels, a modest accessibility/labels gap.
  - The opening ~1–1.5 s is nearly blank (key_1 at 0.86 s shows only the title) — minor dead air at the start.
  - Eigen-directions (brief-optional) are not shown, so the "why area 4" story relies on the determinant formula alone.
  - In key_3/key_4 the original grid, transformed grid, arrows, and labels share one panel; a pause-level reader can parse it but a few lines and labels sit close together (e.g. "area = 4" on the parallelogram edge).
- leakage_notes: none — no tool/author watermark or identifying UI visible in any sampled frame.

### V-D — Task D (Fourier epicycles → square wave)
- Scores: T=24/25, C=11/15, Y=10/12, P=13/15, L=11/13, G=14/15, S=4/5
- raw_total: 87/100
- gate: none
- gated_total: 87/100
- gate_evidence: n/a — no material falsehood found
- strengths:
  - The series and coefficient law are correct and prominently displayed: S_N(θ) = (4/π)Σ_{k odd ≤ N} sin(kθ)/k (key frames 1–4), harmonic list r_1 = 4/π ≈ 1.273, r_3 = 4/(3π) ≈ 0.424, r_5 ≈ 0.255, r_7 ≈ 0.182, r_9 ≈ 0.141, "Harmonics (odd k only): r_k = 4/(kπ) ∝ 1/k"; I re-derived the quoted peak values and they check (N=3: max at θ=5π/6 gives 1.1884; N=4: θ=π/8 gives 1.1844; N=5: θ=π/10 gives 1.1825).
  - Chain radii match the stated law: in key_2 (N=3) the teal and green circles are ≈0.33× and ≈0.20× the yellow one, exactly 0.424/1.273 and 0.255/1.273; key_3/key_4 (N=5) add the two smallest circles in the legend's purple/orange colors.
  - The honesty narration is exemplary: "Finite N: close, but not the square wave. Gibbs overshoot persists: +0.182 above +1. At jumps S_N → 0 (the midpoint), never ±1. Not the 2D tip path: only the projection converges." (key_3/key_4, 17.1 s and 24.98 s), plus the odd-only reasoning s(θ+π) = −s(θ) and the integral derivation b_k = (2/π)∫₀^π sin(kθ)dθ = 4/(kπ) (contact tiles 5–8).
  - The target square wave (dashed, +1 on (0,π), −1 on (π,2π), jump at π) is present from the start (key_1, 1.32 s), axes are labeled S_N(θ) and θ with tick values 0, π/2, π, 3π/2, 2π, and the final N=5 state is held ~7–8 s with a "peak ≈ 1.182" marker on the first overshoot bump (key_4).
- weaknesses:
  - During mid stages the plot is crowded with several dim, unlabeled curves (previous-stage partial sums) while the active cyan trace spans only 0..θ — at key_2 (9.21 s) the legend's cyan "partial sum" is a tiny segment and the dominant curves are not identified, so a viewer must guess which curve is S_N.
  - The full-range ghost traces are low-contrast slate on the dark background (key_2/key_3); they are legible but faint, and the active-vs-ghost distinction is color-only.
  - I cannot verify relative rotation speeds (vector k at speed k) from stills; one sampled still (key_1, t=1.32 s) shows the vector parked horizontally with an empty trace, which is consistent with an intro hold at θ=0 but makes the rotation-clock cannot be confirmed from frames alone.
  - Contact tile 1 (≈0.8 s) and key_1 both show the N=1 stage essentially untraced; the very first beat is a static setup rather than motion.
- leakage_notes: none — no tool/author watermark or identifying UI visible in any sampled frame.

## Summary table

| Artifact | Task | T | C | Y | P | L | G | S | raw /100 | gate | gated /100 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| V-C | C — matrix on grid/unit square | 24 | 14 | 11 | 13 | 10 | 14 | 5 | 91 | none | 91 |
| V-D | D — Fourier epicycles | 24 | 11 | 10 | 13 | 11 | 14 | 4 | 87 | none | 87 |

## Judge notes

- Still-frame timing limitation: pacing was inferred only from the 16-frame contact sheets and 4 key frames per artifact. Frame spacing establishes stage boundaries and hold lengths (V-C: final state held ≈6 s; V-D: N=1 ≈0–5 s, N=2 ≈5.5–9 s, N=3 ≈9–13 s, N=4 ≈13.5–17 s, N=5 with hold ≈17.5–26.3 s), but within-stage motion (vector rotation speeds, transform easing, exact holds of intermediate beats) cannot be confirmed from stills. Rotation speed k for each epicycle vector and the h/morph dynamics are therefore unverifiable and were scored conservatively rather than assumed.
- V-D rotation note: at key_1 (t=1.32 s) the chain is parked horizontal with an empty trace, which is consistent with an intro hold at θ=0 (a documented phase convention), and the final parked state at key_4 matches θ=2π with S_5(2π)=0 and the connector meeting the plot at the axis — but continuous in-between angles were not sampled densely enough to prove the k× speed law; no sampled frame contradicts it.
- V-C grid note: the transformed lattice is drawn schematically (some lattice lines sparse near panel edges); the reference notes explicitly allow a schematic grid, so this was not treated as truth-relevant.
- No gate triggered on either artifact: all mathematical claims visible in frames (basis images, det/area, parallelogram vertices; radii, odd-only harmonics, peak overshoot values, midpoint convergence, projection honesty) were independently checked and are correct. No programmatic or cross-artifact assumptions were made.
- Leakage: no frame reveals a tool, author, watermark, or condition; no condition inferences were made.

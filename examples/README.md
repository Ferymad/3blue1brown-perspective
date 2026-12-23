# Rendered examples

These are artifacts from the v1.2 visual toolkit, rendered on this Mac (macOS arm64) on 2026-12-22/23 with the pinned environment in `toolkit/requirements.txt` and TinyTeX v2026.12.04. They are **examples of what the toolkit produces**, not claims that Grant Sanderson made or endorsed them. The look is this project's house style (near-black background, blue/yellow emphasis, sans text, silent 1080p30), informed by 3b1b conventions but not a pixel copy of his videos.

Every video was produced by `toolkit/render.py` or a chart script, checked by `verify_render.py` (H.264, 1920×1080, 30 fps, duration, frames, silent), and inspected as a contact sheet; every image was checked at 1920×1080. The `.verification.json` files are the machine checks. The contact sheets are the visual record; they are compiled from actual frames.

## Gallery

| Artifact | What it teaches | Length | Contact sheet / still |
|---|---|---:|---|
| [derivative_secant_to_tangent.mp4](renders/derivative_secant_to_tangent.mp4) | At `x=2` on `y=x²`, the secant slope `4+h` tends to the tangent slope `4`; tangent `y=4x−4`; `d/dx x²=2x` | 16.2 s | [sheet](renders/derivative_secant_to_tangent-contact-sheet.jpg) |
| [riemann.mp4](renders/riemann.mp4) | Right Riemann sums for `x²` on `[0,2]`: `n=4→8→16→32→64`, overshoot shrinking toward `8/3` | 16.7 s | [sheet](renders/riemann-contact-sheet.jpg) |
| [linear.mp4](renders/linear.mp4) | The shear `[[1,1],[0,1]]` moves the grid and unit square; columns are the new basis; `det=1`, area stays 1 | 12.6 s | [sheet](renders/linear-contact-sheet.jpg) |
| [fourier.mp4](renders/fourier.mp4) | Five odd harmonics (`k=1,3,5,7,9`, `r_k=4/(kπ)`, speed `k`) trace a square-wave partial sum; dashed target; Gibbs ringing | 20.2 s | [sheet](renders/fourier-contact-sheet.jpg) |
| [bayes.mp4](renders/bayes.mp4) | 1,000 dots, 1% prevalence, 90% sensitivity/specificity → 9 true positives vs 99 false positives → `1/12≈8.3%` | 14.3 s | [sheet](renders/bayes-contact-sheet.jpg) |
| [attention.mp4](renders/attention.mp4) | Labelled toy attention: Q/K/V, scaled scores, actual softmax weights `[0.09,0.63,0.23,0.05]`, blended value output | 15.9 s | [sheet](renders/attention-contact-sheet.jpg) |
| [sorting.mp4](renders/sorting.mp4) | Bubble sort on `[5,2,9,1,7,3,8,4]`: 28 comparisons, 13 swaps, settled suffix turns green | 22.6 s | [sheet](renders/sorting-contact-sheet.jpg) |
| [bar_race.mp4](renders/bar_race.mp4) | Ranked bar race on **illustrative** language-share data, 2021–2026; exact values held at each period | 12.0 s | [sheet](renders/bar_race-contact-sheet.jpg) |
| [monthly_revenue_animated.mp4](renders/monthly_revenue_animated.mp4) | Ordered monthly bars on **illustrative** revenue data; zero baseline, values, June callout, total 735; December high | 16.0 s | [sheet](renders/monthly_revenue_animated-contact-sheet.jpg) |
| [monthly_revenue_annotated.png](renders/monthly_revenue_annotated.png) | Annotated line chart: illustrative revenue rises from 42 to 94; June launch highlight with note | still | itself |
| [monthly_revenue_bars.png](renders/monthly_revenue_bars.png) | Bar chart from zero; June highlighted; values labelled; title states the 42→94 change | still | itself |
| [study_hours_scatter.png](renders/study_hours_scatter.png) | Scatter with explicit illustrative/correlation caveat; units and source shown | still | itself |
| [score_histogram.png](renders/score_histogram.png) | Histogram of 36 illustrative scores; nine bins; source note | still | itself |

The `sample_monthly_sales.csv`, `sample_developer_share.csv` and `sample_study_hours.csv` data are invented for these examples and labelled illustrative in each artifact. They are not real companies, surveys or students. The Bayes, attention and Fourier examples use fixed teaching values; the attention scene is explicitly a toy, and the Bayes numbers are a standard prevalence/sensitivity/specificity illustration.

Not included: audio, synthesized voice, music, a 4K render, or any copied 3b1b art/Pi creatures. The videos are silent by design. The `hello` scene is a smoke test, not a gallery piece.

## Regenerate

From the repo root, after `bash skills/3blue1brown-perspective/toolkit/setup.sh`:

```bash
bash examples/regenerate.sh
```

See `regenerate.sh` for the exact commands. They take roughly two minutes warm on this machine and write into `examples/renders/`. The long-form validation artifacts (Task A–D builds and their evaluator-generated 16-frame sheets) are separate, under `validation/v3/artifacts/`, and were produced by fresh evaluation builders against the frozen candidate.


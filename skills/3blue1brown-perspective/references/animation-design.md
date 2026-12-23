# Designing an explanation animation or chart

Use this after `explain.md` has chosen the idea and the spine. It turns the spine into a storyboard before any scene code is written. `toolkit.md` has the commands; this file is the design and review standard.

**What this is.** A house style and working method for this skill, informed by Grant's documented practice and by the public conventions of his videos. It is not a recovered private style guide. The palette, examples and timings here are ours unless marked as documented.

## 1. Decide whether motion or data is the medium

| What carries the explanation | Use | Why |
|---|---|---|
| A mathematical object changing over time or a representation shift | **Manim CE** recipe or new scene | The motion itself is the argument: secant → tangent, rectangles filling area, a grid transform, epicycles tracing a wave, a queue changing. |
| Real data with values and units | **Matplotlib chart template** (static PNG/SVG) or `animated_bar.py` (MP4) | Accurate axes, labels, units, geospatial layout heuristics and zero baselines are easier to guarantee than in a hand-built Manim chart. Do not force data into Manim. |
| A mechanism made of boxes, tokens, vectors or states | Manim diagram or a paused animated build-up | Reveal the mechanism one arrow at a time; keep the reader's attention on the current relation. |
| A table of values, a short list, a static proof | Text, table or small ASCII sketch | Not every idea needs an artifact. Say why and give the text version. |

If the artifact would be decoration, skip it. A short, correct explanation with one good diagram is better than a 20-second video with four unrelated effects.

## 2. Storyboard before code

Fill this in for yourself or in the response before building. Keep it to one screen. A copy is in `toolkit/style/storyboard-template.md`.

```text
TITLE (the claim, not the topic):
ONE-SENTENCE SPINE:
LEARNER / LEVEL:
LENGTH / FORMAT:       e.g. 18 s, 1920x1080, 30 fps, silent MP4
WHAT MUST BE TRUE:     the mathematical or data check the viewer should leave with

BEATS
#  time      on screen (picture / motion)        labels / equation        viewer action or honesty note
0  0.0-1.5   title fades in                       short claim              none
1  1.5-5.0   concrete object appears              2-3 labels only          predict: ...
2  ...

WHAT STAYS STILL / HOLDS:     ...
WHAT IS PROVED VS MOTIVATED:  ...
SOURCE / UNITS / CAVEATS:     ...
VERIFY:                       ffprobe + frames + math/data check
```

Rules for the beats:

- **One spine.** The motion should show one quantity, relationship or representation changing. Other objects can enter, but they serve that change.
- **Title states the claim.** "The derivative is the slope the secant settles on", not "Derivatives". A chart title states what the data says, with the caveat if needed.
- **Concrete first.** Put the object, data or example on screen before the general formula. Formulas are annotations to something already visible.
- **Predict before reveal.** Give the viewer one moment to guess: before the secant collapses, before the bars reorder, before the wave lands. In a silent video, use a brief held title or on-screen prompt such as "Guess: does the slope rise or fall?"; keep it to one line and at most a few seconds. If there is no narration, the title and labels must carry the question.
- **Reveal order equals causal order.** Animate what causes the change before or with the number that changes. For data, show the values, then the comparison, then the takeaway.
- **Hold the result.** After each reveal, hold the final state long enough to read: 2–4 s for a key frame, at least 3 s for the last frame. Silent viewers have to read labels; do not rush past the answer.
- **Show the exact values.** In animated data charts, animate easing between labelled periods, then hold frames that show the exact figures. A chart that only ever shows interpolated in-between values is misleading.
- **End on the consequence or a question.** A short closing formula or a "next: ..." cue; no logo sting, no decorative explosion.

## 3. Visual honesty checklist

Run this before rendering and again while inspecting frames.

- [ ] **Mathematical truth.** Every equation, sign, limit, label, count and theorem statement is correct. An animation cannot prove a false claim.
- [ ] **Finite vs limiting.** A finite secant is not yet the tangent; a finite partial sum is not the infinite series; a finite rectangle count is an approximation. Say "as h → 0", "5 harmonics", "n = 64", or show the exact value. Do not let motion imply exactness where the picture only approaches.
- [ ] **Rates of change.** If the rate is the point, use a linear rate function. Smooth easing can falsify the mathematics; use it for transitions that are not themselves the quantity being studied.
- [ ] **Axes and baselines.** Bar charts start at zero. Line charts may zoom, but label the axis and say so rather than cropping silently. No non-uniform scales unless the distortion is labelled and intentional.
- [ ] **Units and labels.** Every data chart has a title, x label, y label with units, and a source note. Do not use a title that overclaims causality from correlation.
- [ ] **No invented data.** Sample data is labelled illustrative. Never present synthetic numbers as survey results, real companies or real people. Cite the user's source when supplied.
- [ ] **Toy models are labelled.** A toy attention diagram is not a trained model; its scores and weights are illustrative and consistent with each other. State the toy inputs.
- [ ] **Heatmaps are not eyes.** Attention weights are not a full explanation of what a transformer does and do not establish causality. Any attention graphic needs that caveat; this skill's recipe is explicitly a toy.
- [ ] **Smoothing and interpolation.** Do not draw a smooth curve through noisy data as if it were measured. Do not interpolate beyond the data range without saying so.
- [ ] **Summary statistics hide distribution.** A mean line or bar can conceal spread; show points or a distribution when the spread matters.
- [ ] **Visual proofs are checked.** A diagram that suggests a general proof needs an argument or an explicit "this is intuition, not proof" label. Remember the misleading pictures in "How to lie using visual proofs."

If any box cannot be ticked, fix the artifact or change the label and the claim. Do not ship the strong claim.

## 4. House style

### Documented reference vs our choices

Grant's published `3b1b/videos` config sets 3840×2160 at 30 fps, `#000000` background, `CMU Serif` for text, and a saturation of 1.5. Those are recorded facts about that repo, not a universal style law. Our house style is a lighter, portable equivalent:

| Element | Grant's documented config (where public) | Our house default | Why |
|---|---|---|---|
| Background | `#000000` | `#0B0E13` near-black | Slightly softer for charts while keeping dark-room contrast; still close to the look. |
| Canvas | 4K UHD, 30 fps | 1920×1080, 30 fps | Faster, smaller, readable; 4K rendering was not tested here. |
| Accent palette | Manim constants (`BLUE_C #58C4DD`, `GREEN_C #83C167`, `RED_C #FC6255`, `YELLOW_C` etc.) | Blue `#58C4DD`, yellow `#F4D345`, teal `#5CD0B3`, green `#83C167`, red `#FC6255`, purple `#B189C6`, gold `#F0AC5F` on `#0B0E13` | Uses the classic Manim hues, with a warm yellow for dark backgrounds. Hex literals are pinned so a library update does not silently change the look. |
| Math | LaTeX / Computer Modern | LaTeX via TinyTeX and Manim `MathTex`; Computer Modern | Same family of typesetting; TeX is installed by `setup.sh`. |
| Plain text | CMU Serif / Consolas in scenes | Avenir Next (Manim; fallback chain) and DejaVu Sans (Matplotlib) | Available here and portable; the house look is sans-clean rather than serif-exact. Override with `THREEB1B_FONT`. |
| Motion | 2D blackboard by default; deliberate motion; linear when rate matters | Same principle; 2D; static camera; lagged fades, transforms and one changing object | Follows the documented pedagogy. |
| Finish | Saturation 1.5 in writer; no heavy glows; sparse labels | No saturation boost; soft under-glow only on traces; no shadows/bevels | Our palette is already chosen for contrast; extra saturation would distort chart colours. |

Do not claim these outputs are pixel-for-pixel 3b1b. They are a tested, openly documented equivalent.

### Palette roles

| Role | Hex | Use |
|---|---|---|
| Background | `#0B0E13` | All frames, charts, contact sheets |
| Panel | `#131A23` | Cards, output panels, annotation boxes |
| Main ink | `#F3F1EA` | Titles, key text, neutral objects |
| Muted ink | `#9AA7B8` | Captions, labels, ticks, secondary text. Contrast on background is strong enough for 22 px+ text. |
| Grid / axes | `#26313E` / `#66758A` | Grids stay quiet; axes are visible but not dominant |
| Blue | `#58C4DD` | The main object or first data series |
| Yellow | `#F4D345` | Attention, current focus, key result, second series, highlighted bar |
| Teal / Green | `#5CD0B3` / `#83C167` | A third role (settled, sorted, target) or third series; avoid red–green as the only contrast |
| Red | `#FC6255` | Error, negative, or a fourth series; never paired with green as the sole distinguishing code |
| Purple / Gold | `#B189C6` / `#F0AC5F` | Additional series; use sparingly |

Rules:

- Blue and yellow are the primary contrast pair; they remain distinguishable under the common forms of red–green colour blindness. Every colour-coded meaning must also be carried by a label, position, dash or shape. Do not rely on hue alone.
- One or two accents per beat. A rainbow of series colours is a failure; if a chart needs more than five series, direct-label the lines or use small multiples.
- Keep semantic colours consistent: in a Manim scene, the blue object stays blue in the formula, the arrow and the label. In charts, the highlighted bar uses the same yellow as its annotation.
- Do not put bright accents on white; the palette is designed for the dark background.
- Contrast: body text and labels should meet at least 4.5:1 against their background for normal-sized text. The muted grey is for secondary text, not disabled illegible text. Our palette helper exposes `contrast()` if you need to check a new colour.

### Typography and layout

- **One title** at the top or top-left, 26–42 pt in Manim terms (roughly 50–80 px at 1080p), weight medium/bold. Do not use all-caps for whole sentences.
- **Formula size**: large enough to read at 1080p; do not let a long equation run to the frame edge. Split it across two lines or reduce to 30–34 pt; measure width. Our own render bugs came from one long equation touching the edge.
- **Labels**: short noun phrases, usually 22–28 pt in Manim (about 38–52 px at 1080p). Tick labels at least 22 pt. A chart's smallest source note may be 10.5 pt in Matplotlib at 150 dpi (about 20 px), but it is metadata, not the argument.
- **Margins**: keep at least ~0.45 frame units inside each edge in Manim; use the built-in `to_edge(..., buff=...)` and then inspect the result. Matplotlib charts use explicit axes rectangles; title at x=0.07 and source at the bottom.
- **Safe areas**: keep all meaningful text away from the extreme 5% of the frame. If captions are added later, reserve the lower ~15–18% of the screen; our layouts already keep footers near the bottom edge and main content above.
- **Density**: one heading and a few labels visible at a time; on-screen prose is a caption, not a paragraph. Split a crowded diagram into beats instead of shrinking the type.
- **No brand cosplay.** Do not draw the 3b1b logo, Pi creatures or copied video art. The goal is clarity and the documented spirit, not trademark imitation.

### Motion and camera

- **Every movement answers:** "This movement shows ___ by ___." If the blank is "looks cool", cut it or make it a tiny non-competing accent.
- **Default to a still camera.** Move the camera only to follow a moving object, to zoom into the structure being discussed, or to reorient (for example a change of basis). Hold before and after the move. Do not drift or float for production value.
- **Entrances**: `FadeIn(..., shift=0.1–0.2*UP)`, `Write` for an equation, `GrowFromCenter` for a dot, `LaggedStart` with `lag_ratio` around 0.05–0.2 for a row of objects. Keep entrances short (0.6–1.2 s) and let the viewer read.
- **Transformations**: when A becomes B, use `Transform`/`ReplacementTransform`/`FadeTransform` so the identity persists. Do not cross-fade unrelated shapes and call it a transformation.
- **Rate functions**: default `smooth` for fades and layout; `linear` for a continuous flow whose speed is meaningful (rotating vectors, flow along a path, elapsed time on a wave); `there_and_back` only for a single emphasis pulse. Do not ease a geometric quantity whose rate is the lesson.
- **Beat rhythm**: enter 0.6–1.4 s → hold 1.5–4 s → next. Silent videos need longer holds than narrated ones. The final frame holds at least 2.5 s; our recipes hold roughly 2–4.8 s.
- **Lagged reveals** for related items (tags, bars, grid) should finish quickly (under 2 s) so the viewer does not lose the relation.
- **No particle storms, no random blooms, no bounce, no spinning for its own sake.** A small under-glow on a traced curve is acceptable because it helps the eye follow the active path; it is not a substitute for clarity.

### Silent by default

The toolkit renders silent MP4s. This is deliberate:

- No cloned or synthetic Grant voice. The skill writes in a reconstructed first-person register; it does not impersonate his voice.
- No unlicensed music. Vincent Rubinetti's music is commissioned by 3Blue1Brown and is not ours to redistribute. If a user supplies a licensed track, it can be mixed in later with their own tools; the built-in renderer does not add audio.
- On-screen labels and titles carry the meaning for a silent viewer. If narration is needed, write the script in the answer or as a separate text file; do not fake audio.

## 5. Chart-specific rules

Use `toolkit/charts/chart.py` for static charts and `toolkit/charts/animated_bar.py` for bar grow-ins or a bar race.

- **Title = claim + scope.** "Revenue accelerated after the June launch" with subtitle "Illustrative monthly figures, not a real company" is better than "Revenue chart" and safer than an unqualified causal claim. State what the data can support.
- **Axes**: y label carries the unit in parentheses if `--unit` is supplied; x label names the categories or time. Zero baseline for bars; line charts may start above zero only when the variation warrants it, and a note should say so.
- **Source**: always present. For illustrative sample data, say so (`--subtitle` and `--source`). For user data, name the file or the supplied source.
- **Annotation**: highlight one point or period with a thin dashed guide, a yellow marker and a short note. Do not label every point; values are already on bars and axes.
- **Bar race**: labels move with their bars; rank order changes; units and scale stay fixed across frames; values are interpolated only briefly and exact figures are held for most of each period; the period is displayed top-right. A note explains the easing.
- **Accessibility**: direct labels on bars, values printed at bar ends when there is room, no reliance on red vs green, no 3D pie charts, no dual y-axes unless unavoidable and explicitly labelled.
- **What not to plot**: don't aggregate away a relevant distribution to make a cleaner line; don't compare counts with different denominators without saying so; don't use area for values in a way that exaggerates; don't call correlation causation.

## 6. Accessibility and captions

- Every color-coded distinction has a text, position, shape or line-style redundancy.
- Text is large enough to read on a phone; the smallest labels in our 1080p renders are ~24–30 px and metadata ~20 px. If a label cannot be read at 50% scale, enlarge it or cut words.
- Titles and labels state the point; a hearing-impaired viewer without narration should still follow the main argument.
- For spoken delivery, write a transcript or caption file alongside the artifact. The toolkit does not bundle speech recognition; captions are the author's responsibility. Do not claim a caption track exists unless a file exists and was checked.
- Avoid flashing more than three times per second; our recipes do not flash.

## 7. Build, verify, inspect, report

The loop is not optional if the answer claims an artifact.

1. **Render** with the toolkit wrapper (or the chart script). Capture the exit code and the output path. A timeout or failure is a failure; report it.
2. **Verify programmatically** with `verify_render.py`: the file exists and is non-empty; codec is H.264; dimensions, frame rate and duration match; there is an audio stream only if intended; the video decodes and frames extract. Charts: dimensions and non-empty. This is necessary, not sufficient.
3. **Make a contact sheet and full-resolution key frames**, then actually look at them. Check for clipped equations or labels, overlaps, missing readouts, unreadable contrast, inconsistent colours, titles colliding with period labels, wrong values, missing units/sources, bars that do not start at zero, and frames that show intermediate values as if final.
4. **Check the mathematics/data independently** of the animation: recompute the numbers, compare the plotted values with the source CSV or formula, check the final state. For the derivative recipe, check slope = 2a + h and tangent y = 2ax − a²; for Riemann sums, compare R_n with the closed form; for the linear recipe, check the determinant and column images; for Fourier, check amplitudes 4/(kπ) and the harmonic speeds; for Bayes, check the counts; for sorting, check the sorted order and comparison/swap counts; for attention, check the softmax weights and that they sum to 1.
5. **Report the real artifacts.** Give file paths, resolution, duration and what was checked. If a render failed, say what failed and what you did instead. Never say "here is the animation" when you only wrote code. Never claim visual quality you did not inspect.

### Common defects found in this toolkit's own development

These are worth checking first because they actually happened:

- a readout value drawn in the middle of the plot because a dynamic mobject's position was reset by `always_redraw`;
- a trace computed correctly but never added to the scene (no `FadeIn(curve)`), leaving empty target axes;
- captions accumulating on top of each other after repeated `Transform` reassignment;
- a long equation touching the right frame edge;
- counter labels colliding with their numbers;
- a bar moving vertically because `move_to(point)` moved the whole bar-plus-label group instead of shifting horizontally;
- chart tick labels showing `6.80` where the source had `6.8`.

Render at low quality first, inspect, fix, then render the final.

## 8. A worked storyboard shape (not a transcript)

**Concept:** why binary search needs about log₂ n comparisons. **Length:** 20 s silent. **Spine:** the interval of possible answers halves at every probe.

```text
0.0-2.0   Title: "Each guess can delete half the list."        no other text
2.0-5.0   A row of 16 squares, one highlighted; a bracket spans all 16.   label: "16 candidates"
          Hold. Prompt: "How many guesses?"
5.0-8.5   One probe: bracket splits; the right half fades; bracket shrinks over left half.
          label: "16 → 8"; a small "1 guess" appears.
8.5-12.0  Repeat: 8 → 4 → 2 → 1. Each shrink uses the same visual move, with labels.
12.0-15.0 Counter column: 16→8→4→2→1; equation 16/2^k < 1 → k=4.
15.0-18.0 Check: n=8 took 4, n=1024 takes 11; reveal final formula floor(log2 n)+1.
18.0-20.0 Hold. Footer: "One remaining candidate is still confirmed by the standard loop."
```

The motion is the same operation repeated on a shrinking object; the numbers update with the object; the formula arrives after the pattern. A static picture of a decision tree would also work, but then the slot is a still diagram, not an animation.

## 9. Pre-render checklist

- [ ] One sentence: "This animation shows ___ by ___." No answer means no animation.
- [ ] Spine and beats chosen; every beat has a reason to exist.
- [ ] Math/data checked independently; exact values and labels written down.
- [ ] Honesty checklist passed; toy data labelled; finite vs limiting clear.
- [ ] Palette roles and typography consistent with the house style.
- [ ] Silent artifact; no fake voice, no unlicensed music, no copied art.
- [ ] Renderer/verifier commands known; output directory clean.
- [ ] Plan for reading the contact sheet and key frames, not just checking exit code.
- [ ] If dependencies are missing: say so and use the fallback; do not fabricate an artifact.


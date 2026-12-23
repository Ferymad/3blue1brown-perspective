# Visual toolkit — what runs here, and how to use it

The toolkit is optional runnable code attached to this skill. Reading the skill never requires installing anything. When someone asks for a chart, diagram or animation, use the runnable recipes; do not describe a visual you did not render.

**What it is:** a tested local equivalent of the *kind* of programmatic visual work Grant does, built on Manim Community Edition and Matplotlib. **What it is not:** Grant's stack. His own videos are coded by hand against his own ManimGL fork (`3b1b/manim`), from Sublime with a custom interactive loop, and edited in Final Cut. See `craft.md` for the documented record and `research/09-craft-and-toolkit.md` for sources.

## 1. Documented stack vs our equivalent

| Job | Grant's documented setup | Our toolkit | Status |
|---|---|---|---|
| Animation engine | ManimGL (`3b1b/manim`, imported as `manimlib`); 2026 master uses wgpu; PyPI `manimgl` is older | Manim Community Edition `manim==0.19.0` | Different library; CE is the community fork Grant recommends to newcomers. Not his exact version. |
| Language | Python 3.10+ (ManimGL) | Python 3.12.16 (venv) | Pin tested |
| Editor / live loop | Sublime Text + Terminus + custom keybindings + `checkpoint_paste()` + `manimgl -se` | Edit files directly; render with `render.py`; low-quality previews, contact sheets and frame extraction | Simpler; no interactive checkpoint-paste. |
| Typesetting | LaTeX (`Tex` in ManimGL; `MathTex` in CE); MathPix for OCR in the demo | LaTeX via `MathTex` / `Tex`; TinyTeX v2026.12.04 installed into the toolkit cache with `dvisvgm` | Same LaTeX → DVI → SVG pipeline; pinned local TeX. |
| Plain text | Pango via manimpango; repo config uses CMU Serif, some scenes use Consolas | Pango via manimpango; Avenir Next on this Mac (override with `THREEB1B_FONT`), DejaVu Sans in Matplotlib | Our house style; sans-clean, not serif-exact. |
| Data charts | Mostly Manim scenes; Matplotlib appears in a generated snippet but is not his renderer | Matplotlib `3.10.8` for real data; Manim for mathematical motion | Deliberate choice for accurate axes, units and labels. |
| Output | 4K 3840×2160, 30 fps, black `#000000`, saturation 1.5 in repo config; MP4 | 1920×1080, 30 fps, H.264/yuv420p, `#0B0E13` background, silent MP4 | Lighter and portable; 4K not tested here. |
| Editing | Final Cut | No editor included; renders are finished silent clips | You edit/annotate further in your own tools. |
| Music | Vincent Rubinetti; some piano by Grant | None. Silent videos; do not add unlicensed music | Deliberate. |
| AI use in production | Research/literature search, agentic infra, small data tables/logistics; animation hand-coded; no AI music/art/translations | The agent writes/adapts the scene code with this toolkit | We are explicitly building the agent-assisted equivalent Grant does *not* use for animation. Do not claim otherwise. |
| Verification | No formal testing framework; visual preview and rendering | `verify_render.py`: ffprobe codec/resolution/fps/duration/frames, optional audio check, contact sheet, full frames; `doctor.py` checks the env | Stronger formal check than Grant's repo; still needs human/agent frame inspection. |

**Versions matter.** The current public Manim CE stable at research time was `0.22.1` (2026-10-27). Our recipe code was built and verified end-to-end on `manim==0.19.0`; that is the pinned version in `requirements.txt`. Do not combine `manimgl`/`manimlib` with this CE environment. Do not install ManimGL into the same venv.

## 2. Install once

Requirements: Python 3.10+ available to `uv` (setup asks `uv` for 3.12), `uv`, `ffmpeg`, `ffprobe`, `curl`, `tar`, `xz`, network access for the first install. No sudo.

```bash
bash <kit>/setup.sh
```

`<kit>` is `skills/3blue1brown-perspective/toolkit` in this repo, or `~/.agents/skills/3blue1brown-perspective/toolkit` after a normal install.

What `setup.sh` does:

1. Creates `~/.cache/3b1b-toolkit/venv` (or `$THREEB1B_TOOLKIT_HOME/venv`) with Python 3.12.
2. Installs the pinned Python packages from `requirements.txt` (`manim==0.19.0`, `matplotlib==3.10.8`, NumPy/SciPy/Pillow/Pango/Cairo bindings and minimal Manim deps).
3. Downloads the pinned TinyTeX `v2026.12.04` bundle for macOS or Linux into `~/.cache/3b1b-toolkit/TinyTeX`, extracts it, updates `tlmgr` and installs `dvisvgm`, `babel-english`, `standalone`, `preview`, `amsmath`, `amsfonts`. About 67 MB compressed.
4. Runs `doctor.py`.

Overrides:

- `THREEB1B_TOOLKIT_HOME` — cache location (default `~/.cache/3b1b-toolkit`).
- `THREEB1B_SKIP_TINYTEX=1` — skip LaTeX. Charts and `hello` still work; MathTex scenes will fail with a clear message.
- `THREEB1B_PYTHON` — use another Python environment that already has the requirements.
- `THREEB1B_TINYTEX_HOME` — use another TinyTeX/TeX root whose `bin/*` has `pdflatex` and `dvisvgm`.

Tested: macOS arm64, 2026-12-22, Python 3.12.16, Manim CE 0.19.0, Matplotlib 3.10.8, NumPy 2.5.5, SciPy 1.18.1, Pillow 13.0.0, pycairo 1.29.2, manimpango 0.7.1, FFmpeg/ffprobe 9.1, TinyTeX v2026.12.04 (TeX Live 2026, dvisvgm 3.6). Linux install paths are included but **not exercised** in this release. Windows is not supported by `setup.sh`.

Check the environment any time:

```bash
python3 <kit>/doctor.py            # core + LaTeX status; exit 0 if core usable
python3 <kit>/doctor.py --strict   # also require LaTeX
python3 <kit>/doctor.py --json
```

`doctor.py` uses only the standard library so it can diagnose a missing venv. It runs a real `MathTex` compile probe, not just a binary lookup.

## 3. Render a tested math/CS recipe

From the repo root (or any working directory):

```bash
python3 <kit>/render.py derivative --quality high --out ./3b1b-output
python3 <kit>/render.py riemann    --quality high --out ./3b1b-output
python3 <kit>/render.py linear     --quality high --out ./3b1b-output
python3 <kit>/render.py fourier    --quality high --out ./3b1b-output
python3 <kit>/render.py bayes      --quality high --out ./3b1b-output
python3 <kit>/render.py attention  --quality high --out ./3b1b-output
python3 <kit>/render.py sorting    --quality high --out ./3b1b-output
python3 <kit>/render.py hello      --quality low  --out ./3b1b-output   # no-LaTeX smoke test
```

`render.py` is a standard-library launcher: it finds the toolkit venv, adds TinyTeX to `PATH`, runs `manim` with `--fps` set explicitly (CE's `-qh` default is 60 fps; our contract is 30), copies the finished MP4 to `--out`, invokes `verify_render.py`, and prints the artifact paths. It never leaves a "success" without a verified file.

Outputs in `--out`:

- `<name>.mp4` — H.264, yuv420p, 1920×1080, 30 fps, no audio.
- `<name>-contact-sheet.jpg` — six evenly spaced frames in a 3×2 sheet (use `--no-sheet` to skip).
- `<name>.verification.json` — ffprobe results and every check.
- `<frames-dir DIR>` optionally writes six full-resolution frames.

Flags: `--quality low|medium|high` (480p15 / 720p30 / 1080p30), `--name`, `--out`, `--no-sheet`, `--keep-build`, `--timeout`.

### Recipe index

| Recipe | Scene / file | Teaches | Duration* | Parameter |
|---|---|---|---|---|
| `derivative` | `SecantToTangent` / `scenes/derivative.py` | Secant slope `(f(a+h)-f(a))/h` closes in on `f'(a)=2a` for `y=x²`; tangent `y=2ax-a²`; readout and geometry share the same `h` tracker | 16.2 s | `THREEB1B_DERIV_A` (default 1; `2` gives `4+h`, tangent `y=4x-4`) |
| `riemann` | `RiemannSum` / `scenes/riemann.py` | Right Riemann sums for `x²` on `[0,2]` as `n: 4→8→16→32→64` approach `8/3`; overshoot shrinks | 16.7 s | none |
| `linear` | `MatrixTransform` / `scenes/linear_transform.py` | Columns are the new basis; grid and unit square follow the matrix; determinant gives area scaling | 12.6 s | `THREEB1B_MATRIX="a,b,c,d"` row-major (default `1,1,0,1`) |
| `fourier` | `SquareWaveEpicycles` / `scenes/fourier.py` | Five odd harmonics `4/(kπ)`, speed `k`, rotate as epicycles and trace a square-wave partial sum with Gibbs overshoot vs dashed ideal target | 20.2 s | none |
| `bayes` | `BayesCounting` / `scenes/bayes.py` | 1,000 dots: 1% prevalence, 90% sensitivity/specificity → 9 true positives vs 99 false positives among 108 positives → `P(sick|+)=1/12≈8.3%` | 14.3 s | none (fixed teaching example) |
| `attention` | `AttentionBlock` / `scenes/attention.py` | Toy attention: Q/K/V tags, scaled scores `[1,3,2,0.5]`, actual softmax weights `[0.09,0.63,0.23,0.05]`, blended value output; explicitly labelled toy, `d=4` | 15.9 s | none (fixed toy) |
| `sorting` | `BubbleSort` / `scenes/sorting.py` | Bubble sort compares neighbours, swaps, counts comparisons/swaps and settles the suffix; sorted bars turn green | 22.6 s | `THREEB1B_SORT_DATA="5,2,9,1,7,3,8,4"` (3–12 non-negative numbers) |
| `hello` | `HelloVisual` / `scenes/hello.py` | No-LaTeX smoke test and title card; uses only Text and basic shapes | 7.5 s | none |

\*Durations at high quality on this machine; video length is independent of quality preset. High-quality render times measured here: derivative 9.3 s, riemann 10.2 s, linear 4.8 s, fourier 6.6 s, bayes 6.8 s, attention 6.2 s, sorting 10.8 s (wall clock, warm cache). Your machine will differ.

Example parameterized render:

```bash
THREEB1B_MATRIX="3,1,2,2" python3 <kit>/render.py linear --out ./3b1b-output --name matrix_area_4
# columns -> (3,2), (1,2); determinant 4; unit square area 1 -> 4
THREEB1B_SORT_DATA="8,3,7,1,9,2" python3 <kit>/render.py sorting --out ./3b1b-output --name my_sort
```

**Adapting a recipe.** Read its scene file; copy it into your workspace, change the concrete content, keep the shared helpers and honest labels, then render the copy. `render.py` only knows the built-in recipes. For a new scene file run Manim in the toolkit environment, or add it to `RECIPES`. Keep the math check in the answer: an edited scene is new code and needs its own verification and frame inspection.

## 4. Make a data chart

Use Matplotlib for real data. The scripts self-bootstrap into the toolkit venv when invoked with plain `python3`.

### Static chart

```bash
python3 <kit>/charts/chart.py --kind annotated \
  --data <kit>/charts/data/sample_monthly_sales.csv --x month --y revenue \
  --title "Revenue accelerated after the June launch" \
  --subtitle "Illustrative monthly figures, not a real company" \
  --xlabel Month --ylabel Revenue --unit "USD thousands" \
  --highlight Jun --note "June launch" \
  --source "Illustrative data: sample_monthly_sales.csv" \
  --out ./3b1b-output/monthly_revenue.png
```

Kinds:

- `line` — line plus markers for small series; optional `--highlight Jun --note "..."`.
- `annotated` — line with a highlighted point, vertical guide and a callout box. Best for one claim about a trend.
- `bar` — vertical bars from zero; optional `--highlight Jun`, `--sort desc|asc`; values printed on bars when ≤14 categories.
- `scatter` — two numeric columns; optional `--highlight x --note "..."`.
- `histogram` — one numeric column; `--x score --bins 9`; y label defaults to "Count".

Required: `--kind`, `--data`, `--title`; `--x`/`--y` default to the first two columns. `--xlabel`/`--ylabel` default to column names; `--unit` is appended to the y label when not already present. `--source` defaults to the data filename. Provide `--subtitle` for illustrative data or a caveat. `--spec chart.json` can supply options (CLI overrides for common values). `--json-out summary.json` records the plotted points.

Outputs are 1920×1080 PNG by default (`--out chart.svg` writes SVG; `--width/--height` change pixels). The design: near-black background, left-aligned title/subtitle, muted axes and ticks, y-only grid, blue data, yellow highlight, source footnote, explicit units.

Verify a still:

```bash
python3 <kit>/verify_render.py ./3b1b-output/monthly_revenue.png --expect-width 1920 --expect-height 1080
```

### Animated bar chart / bar race

```bash
python3 <kit>/charts/animated_bar.py \
  --data <kit>/charts/data/sample_developer_share.csv \
  --title "Illustrative developer language share" \
  --subtitle "Made-up figures for a bar-race demo, not survey data" \
  --xlabel "Share of respondents" --unit "%" --top 6 --duration 12 \
  --source "Illustrative figures only; replace with real data." \
  --out ./3b1b-output/bar_race.mp4
```

Accepted CSV shapes (column names matched case-insensitively):

- **long**: `period,label,value` — one row per label per period; every period must contain every label.
- **wide**: `label,2021,2022,...` — first column labels, remaining columns numeric periods.
- **snapshot**: `label,value` — one period; bars grow in and hold.

`--duration` seconds (default 12; use 15–25 for a full clip), `--fps 30`, `--top 8`, `--width/--height`, `--keep-frames`, `--json-out`. The script writes the MP4, runs `verify_render.py`, creates `<name>-contact-sheet.jpg` and `<name>.verification.json`, and prints the paths. Encoding uses ffmpeg: `libx264`, `-crf 18`, `yuv420p`, `+faststart`. A 12-second race takes roughly half a minute and ~0.3–1 MB here.

Truthfulness rules built in:

- bars start at zero; rank order is sorted by current value; the x scale is fixed across the whole race;
- a period label appears top-right; values ease to the new period during the first 38% of its slot and hold the exact labelled values for the rest;
- the footer states the easing/hold convention; source and subtitle are always drawn; `--source` defaults to the data filename;
- for illustrative data, say so in subtitle/source (as the samples do).

### Animated vertical bars (ordered categories)

For month-by-month or category snapshots where order matters, use `animated_bars.py`. It grows bars in input order from a zero baseline, prints values above the bars, highlights chosen bars, and holds the final chart. It can annotate the highlighted bar and show the total.

```bash
python3 <kit>/charts/animated_bars.py \
  --data <kit>/charts/data/sample_monthly_sales.csv \
  --x month --y revenue --title "Revenue climbed to a December high" \
  --subtitle "Illustrative monthly figures, not a real company" \
  --xlabel Month --ylabel Revenue --unit "USD thousands" \
  --highlight Jun --note "June launch" --show-total --total-unit "USD thousands" \
  --source "Illustrative data: sample_monthly_sales.csv" \
  --duration 16 --out ./3b1b-output/monthly_bars.mp4
```

Flags: `--x`/`--y` (default first two columns), `--highlight` comma-separated categories, `--note` callout for the first highlighted bar, `--show-total` and `--total-unit` for a summary chip (sum is computed from the data), `--source`, `--duration` (default 15; use 15–25 for a full clip), `--fps 30`, `--json-out` (rows, total, peak, annotations, y-axis minimum). It expects non-negative finite values and unique categories; it rejects otherwise. The first 38% of each slot is growth; the final frame holds the exact chart. The total chip and peak callout appear once the bars are complete. Outputs are verified the same way as the bar race.

## 5. Verify and inspect

```bash
python3 <kit>/verify_render.py <video-or-image> \
  [--expect-width 1920 --expect-height 1080 --expect-fps 30 --expect-codec h264] \
  [--min-duration 15 --max-duration 25] \
  [--contact-sheet sheet.jpg] [--frames-dir frames/] [--frame-count 6] \
  [--json-out report.json]
```

- Video: file exists/non-empty, ffprobe reports video stream, codec, dimensions, fps, duration, frame count; H.264 expected; silent by default (`--allow-audio` to permit); optional range checks; extraction of six frames; contact sheet.
- Image: non-empty; PNG/JPEG dimensions or SVG width/height; optional expected dimensions.
- Exit 0 only if every check passes. JSON is printed and optionally saved.

**The verifier cannot see a clipped label or a misleading axis.** After it passes, open the contact sheet and at least two full-size frames. Check every item in `animation-design.md` §3 and §7. The agent should state what it inspected; a green ffprobe is not a visual review.

For high-quality inspection when the agent has image reading: use `--frames-dir` to extract frames and read at least the first, middle and last; read the contact sheet for pacing. On this machine/contact sheets were read with the image tool; no GUI video player was required.

## 6. Fallbacks when something is missing

| Situation | What still works | What to tell the user |
|---|---|---|
| Toolkit not installed | Markdown skill, explanation workflow, ASCII/table sketches | Run `bash <kit>/setup.sh` (needs network). If they only want an explanation, no install is needed. |
| Venv present, no LaTeX | `hello` renders; charts work; `doctor` warns | Math scenes need `bash <kit>/setup.sh` (or a system TeX with `pdflatex` + `dvisvgm`). Do not silently switch to a caption-only "math animation". |
| No Manim but Matplotlib works | Static and animated data charts (run their script via an env that has matplotlib) | Use a chart for data; for math motion, deliver the tested scene source and exact install steps only if asked; do not claim it was rendered. |
| Render fails or times out | Source code and storyboard exist | Report the failure plainly and the fallback you used. A failed render is not an artifact. |
| No toolkit at all and offline | Explanation + text/ASCII sketch + copy-pasteable Manim script marked untested | Say clearly it is untested here; do not present a file path you did not create. |

Never downgrade silently and call it the same thing. A Matplotlib chart is not a substitute for a Manim animation; a prose description is not a rendered video.

## 7. Contracts and limits

- **No artifact, no claim.** Only say "I made a video/chart" after the file exists, `verify_render.py` passed, and frames were inspected. Give the path, dimensions, duration and what was checked.
- **Silent outputs.** No TTS, no cloned voice, no music. If narration is needed, write the script as text.
- **No copied 3b1b assets.** Do not copy scene code, Pi creatures, logo or video frames from `3b1b/videos`; that repo is CC BY-NC-SA 4.0. This toolkit's code is original for this project; palette hex values are public constants. The 3b1b name/logo are not used as our branding.
- **Not tested:** Linux/Windows end-to-end; Manim CE 0.22.1; ManimGL; 4K output; audio; captions burning; interactive checkpoint-paste; GUI playback. macOS arm64 only in this release.
- **No guarantee of "Grant quality".** The recipes render clean, legible, verified clips and charts. Whether a particular explanation is excellent is judged by the craft validation and by looking at the frames, not by the toolkit's existence.

## 8. Rebuild the gallery

The tracked gallery is in `examples/renders/` at the repo root; regeneration commands are in `examples/README.md`. `scripts/test_toolkit.sh` runs the lightweight smoke path (doctor, no-LaTeX hello, one static chart, one snapshot bar, verifier); it does not re-render the full gallery.

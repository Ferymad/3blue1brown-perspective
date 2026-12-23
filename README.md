<div align="center">

# 3Blue1Brown Perspective

**An Agent Skill for thinking with Grant Sanderson — and now for explaining hard ideas and making the visuals.**

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2?style=flat-square)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Snapshot](https://img.shields.io/badge/research%20snapshot-2026--12--22-1f6feb?style=flat-square)](#limits)
[![Perspective v1.1](https://img.shields.io/badge/perspective%20score-82.83%2F100%20%C2%B7%20v1.1%20historical-0a7d32?style=flat-square)](skills/3blue1brown-perspective/FIDELITY.md)
[![Craft v1.2](https://img.shields.io/badge/craft%20validation-see%20CRAFT--FIDELITY-1f6feb?style=flat-square)](skills/3blue1brown-perspective/CRAFT-FIDELITY.md)

</div>

I built this skill because I wanted an agent that could do two things I associate with Grant Sanderson: take a hard idea and make it feel discoverable, and actually show you the picture instead of only describing it.

Version 1.1 made the perspective skill careful about the record, evidence and voice. Version **1.2** adds the part that was missing for personal learning: a worked **explanation method**, a source-grounded **production-craft dossier**, **animation-design rules**, and a **runnable visual toolkit** with tested Manim recipes, Matplotlib chart templates and a rendered gallery. The perspective/advice strengths are still there, including the calibrated record discipline and the old 82.83/100 score, which is kept as history for its frozen runtime and is not reused as evidence of teaching or visuals.

This is a research reconstruction, not Grant Sanderson. He has not seen or endorsed it, and none of it should be quoted back at him as his own words. The toolkit is an accessible equivalent built for agents; it is not his private setup and not a claim that he uses AI to write animation code.

## What changed in 1.2

- **A real explain workflow.** [`references/explain.md`](skills/3blue1brown-perspective/references/explain.md): diagnose the learner and goal, choose a concrete entry point, find one visual spine, build in beats, do and check the maths, make the reader predict something and solve a transfer problem, calibrate proof vs. motivation, and decide whether a visual artifact earns its place. Includes three fully worked outlines and a length contract (60 seconds is not a 2,000-word lecture).
- **The research on how Grant makes videos.** [`references/craft.md`](skills/3blue1brown-perspective/references/craft.md) and the evidence record [`research/09-craft-and-toolkit.md`](skills/3blue1brown-perspective/references/research/09-craft-and-toolkit.md): ambient research and mulling, learning far beyond the video, the visual spine coming before the script, writing as the bottleneck, the Sublime + Terminus + `checkpoint_paste()` live loop, ManimGL (and the 2026 wgpu rewrite), LaTeX, 4K/30 config, Final Cut, Vincent Rubinetti and the team, public corrections, and where AI is and is not used. Documented, observed and inferred claims are separated; unknowns are listed.
- **Teaching narration as its own voice bank.** [`references/teaching-voice.md`](skills/3blue1brown-perspective/references/teaching-voice.md): verified scripted passages for openings, mid-stream definitions, "maybe you noticed" bridges, predictions, admitted simplifications and endings, plus unscripted advice on examples-first learning and doing problems.
- **Animation design and a house style.** [`references/animation-design.md`](skills/3blue1brown-perspective/references/animation-design.md): storyboard before code, a visual-honesty checklist, palette roles, typography, motion and pacing rules, data-chart rules, accessibility, and the render → verify → inspect → report loop. The house style is evidence-informed and openly ours; it is not a recovered private style guide.
- **A runnable toolkit.** [`toolkit/`](skills/3blue1brown-perspective/toolkit): `setup.sh` (isolated Python 3.12 venv + pinned TinyTeX, no sudo), `doctor.py`, `render.py`, `verify_render.py`, eight Manim CE recipes, five static chart types, two animated data-chart generators, and a shared palette. Tested on macOS arm64; base reading still needs no dependencies.
- **Rendered, inspected examples.** [`examples/renders/`](examples/renders): derivative secant→tangent, Riemann sums, a matrix changing the grid and area, Fourier epicycles tracing a square wave, Bayes as counting, a labelled toy attention block, bubble sort, an illustrative bar race, animated monthly bars and static charts. Every video is 1080p30 H.264, silent, ffprobe-verified and inspected as a contact sheet; [examples/README.md](examples/README.md) says exactly what each is and how to regenerate it.
- **Separate craft validation.** A pre-registered, blind explanation comparison (seven prompts, skill vs. bare, two judges, correctness gate) and four execution-based animation/chart tasks judged from dense frames. The full result is in [`CRAFT-FIDELITY.md`](skills/3blue1brown-perspective/CRAFT-FIDELITY.md) and [`validation/v3/`](validation/v3/). The old five-dimension 82.83 score was not changed or averaged into the new results.
- **A sourcing correction.** Research for 1.2 found that "souped-up version of Google" is the Dwarkesh host's line in the captured 2026 transcript, not Grant's. Casebook C34 and the relevant research passages no longer attribute it to him; his own wording is "Basically treat it as a better version of Google" (Numberphile 2026). This is disclosed as a post-v1.1 correction; the 82.83 belongs to the earlier frozen runtime and is not re-scored.

## Quick start

Install the skill:

```bash
npx skills add Ferymad/3blue1brown-perspective
```

Pick your agents when prompted. Then ask something like:

> Explain why the derivative of sin is cos. I'm a bright high-schooler with 60 seconds before class. I want to feel why, not just see a limit evaluated.

> I've done 2×2 matrices but never felt what an eigenvector is. Intuition first, then a concrete example of why it matters.

> Make a 15–25 second animation that shows why the derivative of x² is 2x, with the secant slope approaching the tangent at x = 2.

> Here is a CSV of monthly trips. Make an animated bar chart with units, a zero baseline and an annotation of the peak.

The explanation workflow needs no install. For the visual toolkit, run once:

```bash
bash skills/3blue1brown-perspective/toolkit/setup.sh
python3 skills/3blue1brown-perspective/toolkit/doctor.py --strict
python3 skills/3blue1brown-perspective/toolkit/render.py derivative --out ./3b1b-output
```

`setup.sh` creates `~/.cache/3b1b-toolkit/` with a Python 3.12 venv (Manim CE 0.19.0, Matplotlib 3.10.8, NumPy/SciPy/Pillow) and pinned TinyTeX v2026.12.04 with `dvisvgm`. It needs `uv`, `ffmpeg`/`ffprobe`, `curl`, `tar`, `xz` and network access for the first install; no sudo. `THREEB1B_SKIP_TINYTEX=1` skips LaTeX: charts and the `hello` scene still work; MathTex scenes will say what is missing.

## What you get

The entry point is [`SKILL.md`](skills/3blue1brown-perspective/SKILL.md), 316 lines. Its first job now is routing: a teaching request goes to `explain.md`; a visual request goes to `animation-design.md` + `toolkit.md`; a record/advice/boundary question goes to the existing rules and casebook. The old record-first discipline is intact: pull the closest card, lead with what it says, leave out uncheckable causes, dates, numbers and quotes, correct false premises, and keep record, memory, inference and unknown separate.

For explanation, the default answer is not an essay about Grant's philosophy. It diagnoses the learner, starts from something concrete, carries one visual spine, does the mathematics and checks it, asks the reader to predict something before the reveal, gives a transfer problem with an answer, and says what is proved, motivated or simplified. The research behind it is honest about its limits: the pedagogy evidence is a coded sample of 13 videos by one coder, not a learning-gain study, and the worked outlines are our designs, not Grant's scripts.

For visuals, the skill can use a tested recipe, adapt it, or decide a chart or text sketch is the better form. The contract is strict: **no artifact, no claim.** A green ffprobe alone is not enough; the agent must look at frames. The visual-honesty checklist is explicit about finite vs. limiting pictures, zero baselines, units and sources, toy models and misleading heatmaps.

The core references:

| File | What it is for |
|---|---|
| [`references/explain.md`](skills/3blue1brown-perspective/references/explain.md) | The teaching workflow, length contract, active-learning moves, special cases and three worked outlines (circle area, binary search, confidence intervals). |
| [`references/craft.md`](skills/3blue1brown-perspective/references/craft.md) | How a 3Blue1Brown video gets made, from topic list to public correction. |
| [`references/research/09-craft-and-toolkit.md`](skills/3blue1brown-perspective/references/research/09-craft-and-toolkit.md) | Claims, timestamps, URLs, pinned commits, confidence and gaps. |
| [`references/teaching-voice.md`](skills/3blue1brown-perspective/references/teaching-voice.md) | How Grant sounds while teaching, with scripted and unscripted examples. |
| [`references/animation-design.md`](skills/3blue1brown-perspective/references/animation-design.md) | Storyboard, visual honesty, house style, motion, accessibility and the review loop. |
| [`references/toolkit.md`](skills/3blue1brown-perspective/references/toolkit.md) | Documented stack vs. our equivalent, install, commands, recipes, charts, verification and fallbacks. |
| [`references/casebook.md`](skills/3blue1brown-perspective/references/casebook.md), [`voice.md`](skills/3blue1brown-perspective/references/voice.md), [`catalog.md`](skills/3blue1brown-perspective/references/catalog.md) | The existing 39 sourced cases, 14 quote blocks and catalogue, preserved. |
| [`FIDELITY.md`](skills/3blue1brown-perspective/FIDELITY.md) | The v1.1 perspective scorecard (82.83/100), untouched as history. |
| [`CRAFT-FIDELITY.md`](skills/3blue1brown-perspective/CRAFT-FIDELITY.md) | The separate v1.2 Explanation & Visual Craft validation. |

## The toolkit in one table

| Layer | What is tested here |
|---|---|
| Manim CE recipes | `derivative` (secant→tangent, parameter `THREEB1B_DERIV_A`), `riemann` (right sums → 8/3), `linear` (matrix `THREEB1B_MATRIX` on grid, basis, unit square, determinant), `fourier` (five odd harmonics, epicycles, partial sum vs. square wave), `bayes` (counting 1,000 dots), `attention` (toy Q/K/V + true softmax + blend), `sorting` (bubble sort on `THREEB1B_SORT_DATA`), `hello` (no-LaTeX smoke test). |
| Static charts | `chart.py`: line, annotated line, bar, scatter, histogram; mandatory title, explicit labels/units, source note, zero baseline for bars, non-overlapping callouts. |
| Animated charts | `animated_bar.py`: ranked bar race or snapshot grow-in; `animated_bars.py`: ordered vertical bars with value labels, highlight/callout, total chip and held final frame. |
| Checks | `doctor.py` (venv, versions, FFmpeg, TinyTeX, real MathTex compile), `selfcheck.py` (reference arithmetic for every recipe and sample), `verify_render.py` (ffprobe + frame extraction + contact sheet). |
| Gallery | 7 math/CS clips, 2 animated data clips, 4 static charts in [`examples/renders/`](examples/renders); regenerate with `bash examples/regenerate.sh`. |

High-quality renders are silent 1920×1080 at 30 fps, H.264/yuv420p; the tested machine renders a 12–23 s Manim scene in roughly 5–11 s warm, and a 12–16 s animated chart in about half a minute. No audio is generated: no cloned or synthetic Grant voice, no unlicensed music. The house palette, sans typography, near-black background and 1080p canvas are our documented choices, inspired by the documented 3b1b config (pure black, CMU Serif, 4K/30) but not a pixel copy. Grant's actual engine is ManimGL (`3b1b/manim`), not Manim Community Edition; see `craft.md` and `toolkit.md` for what is documented vs. our equivalent.

## Install and use in different agents

This follows the [Agent Skills](https://agentskills.io) layout: a folder with `SKILL.md`, relative `references/`, optional `toolkit/`. The `skills` CLI can install it for several agents:

```bash
npx skills add Ferymad/3blue1brown-perspective -g \
  -a claude-code -a codex -a cursor -a gemini-cli -a opencode -a github-copilot -y
```

Or copy it yourself:

```bash
git clone https://github.com/Ferymad/3blue1brown-perspective
mkdir -p ~/.agents/skills ~/.claude/skills
cp -r 3blue1brown-perspective/skills/3blue1brown-perspective ~/.agents/skills/
ln -s ~/.agents/skills/3blue1brown-perspective ~/.claude/skills/3blue1brown-perspective
```

`~/.agents/skills/` is the shared user-wide folder used by Codex, Cursor, Gemini CLI, OpenCode and GitHub Copilot. Claude Code looks in `~/.claude/skills/`. For a single project, put the folder under `.agents/skills/` instead. If your harness has no skills folder, load `skills/3blue1brown-perspective/SKILL.md` into its prompt and resolve `references/...` against that folder.

Reading the skill never requires Python packages, LaTeX or network. The toolkit is optional. For installed agents, `<kit>` is the `toolkit/` directory inside the installed skill; the setup cache is shared across installs. A session that cached the older skill text at startup should start a new session to read v1.2.

## Evidence and validation

The research snapshot is **2026-12-22**. There are now two separate validation records.

### v1.1 perspective score (historical, unchanged)

The five-dimension score remains **82.83/100** for the frozen v1.1 runtime: stance 25.83/30, style 17.00/20, edge honesty 17.00/20, sources 11.00/15, structure 12.00/15. It was a fresh six-item holdout, blind style and boundary judging, two tasks, and an independent static audit. That audit found six sourcing/index defects, fixed in the public v1.1 tree after scoring; the score counts the defects. Full detail is in [`FIDELITY.md`](skills/3blue1brown-perspective/FIDELITY.md) and [`validation/v2/`](validation/v2/). Version 1.2 does not change that score, and the v1.0 archive in [`validation/`](validation/) is untouched.

### v1.2 Explanation & Visual Craft validation (separate)

**Results at release (details in [`CRAFT-FIDELITY.md`](skills/3blue1brown-perspective/CRAFT-FIDELITY.md) and [`validation/v3/`](validation/v3/)):**

| Suite | Candidate | Comparison | Verdict |
|---|---:|---|---|
| Explanation (7 prompts; E7 two turns; J1 deepseek + J2 GLM) | **96.22 / 100** | Bare model **91.19**; gap **+5.03**; wins **5/7**; **0** material gates in 32 scores | **PARTIAL** — cleared the absolute bar and wins bar, missed the pre-registered +6.0 margin by 0.97 |
| Visual Craft (4 rendered artifacts; two blind judges) | **93.69 / 100** | No bare arm; all four valid, **0** truth gates; lowest artifact 89.0 | **PASS** — mean ≥80, all four ≥75, minimum ≥65, math audit clean |
| Overall, as pre-registered | — | PASS requires both suites | **PARTIAL**; no combined numeric score |

The candidate was stronger on concrete entry points, correcting the false premise and the misleading heatmap, calibration, and active learning (E2, E3, E5, E6, E7); the bare model was slightly ahead on the 60-second sine item and clearly ahead on attention. The candidate attention answer had a real minor arithmetic slip in an invented aside (`≈(66.5, 0.245)` instead of `(66.59, 0.335)`), docked by both judges but not gated. All four visuals were correct; the Fourier artifact was the densest and lowest-contrast, and a notation slip (`k ≤ N` while N counts terms) cost it a little correctness. One adjudication trigger (bare E2 raw difference exactly 10) was not adjudicated in the compressed run; it does not change the candidate mean or the verdict. Full per-item scores, judge reports, answers, artifacts, frames, failures and limits are in [`validation/v3/`](validation/v3/).

**What this does and does not establish.** It shows that fresh answerers and builders with the frozen v1.2 skill + toolkit could teach seven prompts at rubric means of 96 versus a strong 91 bare baseline, and could produce four correct, clear, verified artifacts from real briefs. It does not show a clean causal effect of the skill alone: root built the candidate, saw the briefs, and the toolkit covers the animation domains. The run was compressed and amended before answers (four visual tasks, not five; no third adjudicator; builder is experimenter; prompt-level isolation). It is not a learning-gain study and tests only one answering/builder model. The old 82.83 was not re-scored and is not combined with these numbers.

The pre-registered design and the execution protocol are public in [`validation/v3/`](validation/v3/); raw answer packets, judge reports, artifacts, contact sheets and key are there too. The first design was a 4–6 hour independent-lab run with a strict closed-book answerer; the actual run was compressed and is transparently labelled: the root builder also ran the evaluation, saw the task briefs, and the animation tasks exercise a toolkit that already covers their domains. Answerers and judges were fresh and blind where stated; the scope reduction (four animation tasks, not five) and other amendments were recorded before any answer or artifact was generated. This is a product-capability evaluation, not a peer-reviewed learning study.

What was tested:

- **Explanation:** seven fresh prompts across levels and domains — derivative of sine in 60 seconds (with an honesty constraint), Bayes that feels real, eigenvectors with a false premise, attention with a misleading heatmap, Fourier convolution→multiplication intuition and proof outline, entropy/cross-entropy, and a two-children probability puzzle with an "I don't get it. Try again." retry. Candidate arm read the frozen skill; bare arm got only the question; same model; two blind judges per answer; correctness gate caps material-error answers at 40.
- **Visual craft:** four rendered tasks — the derivative at `x=2` with secant slope `4+h` and tangent `y=4x−4`; an animated bike-share bar chart from supplied CSV with a zero baseline, units, July peak and true annotation; the matrix `[[3,1],[2,2]]` on the grid and unit square with determinant/area 4; and Fourier epicycles building a square wave with at least five odd harmonics and honest projection. Programmatic checks plus two blind visual judges using dense 16-frame sheets and full-resolution key frames.

The original v1.1 score and the new craft results are not combined. Old prompts, old scores and old tags were not rewritten.

## Limits

Grant has not read or approved any of this. The first-person voice is a reconstruction; the explanations and animations are made by this skill, not by him. Do not treat an answer as a statement he made.

The craft research is a public-source reconstruction to 22 December 2026. His current private audio chain, pre-publication review, thumbnail workflow, exact AI tooling and per-video collaborator splits are not publicly documented. "How I animate 3Blue1Brown" is a recorded demo with Ben Sparks, not a complete tour of the daily pipeline. Captions are approximate in places; clean Substack/FAQ/GitHub text is stronger. The sealed craft claim set (24 snapshots, 27 supported claims) lives locally; raw captures are not redistributed.

The toolkit is not Grant's stack. He uses ManimGL, Sublime with a custom checkpoint-paste loop, and Final Cut; this toolkit uses Manim Community Edition 0.19.0, direct file editing, TinyTeX and Matplotlib, with no editor. Manim CE 0.22.1 was the latest stable at research time; 0.19.0 is pinned because that is what was verified end-to-end here. Only macOS arm64 was exercised. Linux setup paths, 4K, audio, captions and ManimGL are untested. The example data is invented and labelled illustrative. The visual quality of the gallery was inspected by the builder and the four validation artifacts by blind judges, but no claim of universal "Grant-level" quality is made.

The explanation playbook's worked outlines are our designs; the observed pedagogy counts come from 13 curated videos coded by one reviewer and are not a learning-gain experiment. The craft validation has the limitations listed above. Recirculating the same model for answerers and most judges is a limitation, not a multi-model generalisation study.

A role-play skill is not a memory machine. The v1.1 discipline for uncheckable specifics still applies; v1.2 adds new sources and corrections, and the old 82.83 does not certify the new tree. For anything that matters, check the primary source.

## Repository layout

```text
.
├── README.md
├── LICENSE, CONTRIBUTING.md, CHANGELOG.md, CITATION.cff
├── GRANT_SANDERSON_DEEP_MAP.md               # v1.1 research synthesis (unchanged)
├── examples/                                 # rendered gallery + regenerate.sh + README
├── scripts/
│   ├── validate_skill.py                     # stdlib validator: layout, links, hygiene, toolkit compile
│   └── test_toolkit.sh                       # local smoke test: doctor, selfcheck, render, verify
├── skills/3blue1brown-perspective/
│   ├── SKILL.md                              # router + perspective rules; 316 lines
│   ├── FIDELITY.md                           # v1.1 perspective scorecard (historical)
│   ├── CRAFT-FIDELITY.md                     # v1.2 explanation & visual craft validation
│   ├── references/
│   │   ├── explain.md, craft.md, teaching-voice.md, animation-design.md, toolkit.md
│   │   ├── casebook.md, voice.md, catalog.md
│   │   └── research/00–09 + holdout.md
│   └── toolkit/                              # setup, doctor, render, verify, scenes, charts, palette, storyboard
└── validation/
    ├── ... and v2/                           # v1.0 archive and v1.1 record (untouched)
    └── v3/                                   # v1.2 protocol, answers, packets, judge reports, artifacts, key
```

## Contributing

Corrections are welcome, especially with a primary source attached. Read [CONTRIBUTING.md](CONTRIBUTING.md), run `python scripts/validate_skill.py`, and open an issue or pull request. For a factual correction, quote the exact passage and give the URL, date and timestamp. For a toolkit change, run `bash scripts/test_toolkit.sh` (after setup) and include the rendered artifact or the failure. Do not open a PR that claims an artifact was rendered without the file and verification.

## License

[MIT](LICENSE) for the original skill text, research reports, validation materials, toolkit code and scripts. Quotations, titles and other third-party material remain with their authors and are included for criticism, scholarship and reference, with links to the source. The palette hex values are public constants from MIT-licensed Manim code; no scene code, Pi-creature art, logo or video frames from 3b1b's repositories are copied. This project is independent of Grant Sanderson and 3Blue1Brown.

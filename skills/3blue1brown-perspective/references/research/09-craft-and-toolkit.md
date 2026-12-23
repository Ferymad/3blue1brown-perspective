# 09 · Craft & toolkit — the evidence behind v1.2

**Research snapshot:** 2026-12-22. **Question:** how does Grant Sanderson actually research, script, animate, edit, publish and correct a 3Blue1Brown video; what software and people are documented; how does he explain hard ideas; and what visual conventions are evidenced rather than assumed?

This dossier supports `references/craft.md`, `explain.md`, `animation-design.md`, `teaching-voice.md` and `toolkit.md`. It separates three things:

1. **Documented** — first-party statements, official pages, repository files at pinned commits, or direct observations in published code.
2. **Observed in a sample** — counts from a curated set of videos or scenes; descriptive, not universal laws.
3. **Inference / our design** — what this skill does with the evidence. Not attributed to Grant.

Raw captures stay out of the public tree. Primary URLs, dates, timestamps and quotes are below. A sealed evidence run retained locally holds 24 snapshots and 27 active claims, all judged `supported` against verbatim spans; 2 earlier wordings were superseded and retained. Its claim report is copied to `validation/v3/evidence/`; the raw snapshots are not redistributed. A wider capture set, including unsealed sources below, was also used.

## 1. How a video gets made: documented findings

Confidence: **High** unless marked. "Sealed" means the claim is bound in the local craft evidence run. Timestamps are caption times; caption-derived wording is approximate.

| # | Finding | Primary source · date · timestamp | Sealed |
|---|---|---|---|
| F1 | Research is ambient, not a phase that starts with a project. Topics accumulate on a list and bubble up when he feels confident enough. | [Luba 2026](https://www.youtube.com/watch?v=Rtkac4WHC1o), 2026-04-30, 00:30:54–00:33:36; [Bilibili 2021](https://www.youtube.com/watch?v=-bc9EWhmDZg), 2021-08-12, 00:09:00–00:09:48 | c-2, c-3, c-4 |
| F2 | Starting a project and then starting the research is the wrong order; you become roadblocked. | [Lex #118](https://www.youtube.com/watch?v=U_6AYX42gkU), 2020-08-23, 00:55:59–00:56:21 | — |
| F3 | Exposition needs "the magical thing that... ties this whole story together"; do not start without one. | Lex #118, 00:57:22–00:57:49 | — |
| F4 | Topic-list filters include being additive, making a hard thing easy from a new perspective, and wanting to explain it. Monthly puzzles are a deliberate short-form exception. | [Showmakers 2018](https://www.youtube.com/watch?v=pHwzy7Y3Qa0), 00:45:26–00:46:30; [Luba 2026](https://www.youtube.com/watch?v=Rtkac4WHC1o), 00:18:05–00:18:23; [Recruiting](https://3blue1brown.substack.com/p/recruiting-both-for-myself-and-for), 2025-12-04; [On monthly puzzles](https://3blue1brown.substack.com/p/on-monthly-puzzles), 2026-06-17 | — |
| F5 | Rediscovery: try a core problem yourself before reading someone else's solution; this builds counterexamples and "inarticulatable intuitions." | Lex #118, 00:08:16–00:09:19 | — |
| F6 | He learns "like 10 times as much" as the video needs, which gives a sense of the distance from actual depth. | Lex #118, 00:13:08–00:13:22 | c-5 |
| F7 | A lot of mulling precedes confidence; calculations and notebook work build intuition. | [Luba 2026](https://www.youtube.com/watch?v=Rtkac4WHC1o), 00:32:25–00:32:36; [Dwarkesh 2023](https://www.youtube.com/watch?v=oDyviiN4NVo), 01:21:56–01:23:33 | c-3 |
| F8 | Visual spine: "the core visual around which the narrative will revolve rather than writing a script and later thinking what visuals to put to this." | [Hope Diamond / Numberphile 2018](https://www.youtube.com/watch?v=A0RH93XvSyU), 2018-12-12, 00:31:33–00:31:51 | c-6 |
| F9 | Discoveries made while animating change the words; the two phases talk back to each other. | Hope Diamond, 00:31:53–00:32:10, 00:35:56–00:36:04 | c-7 |
| F10 | The zeta-function video exists because mapping the inputs produced a picture that was "screaming" at him; the visual gave the framing. | [JPBM lecture](https://www.youtube.com/watch?v=UOuxo6SA8Uc), 2023-04-01, 00:20:52–00:21:12, 00:28:19–00:28:34 | c-8 |
| F11 | Visuals can elicit new intuitions and have deepened his own understanding; sketching is clearer than thinking on the couch. | JPBM, 00:33:43–00:34:21 | — |
| F12 | Scripts are built around an "aha moment": write script → visuals per sentence → narrate → edit. A script is done when someone who did not understand now could, or when the question-and-answer feels meaningful. | [Lex #64](https://www.youtube.com/watch?v=U_lKUK2MCsg), 2020-01-07, 00:55:16–00:56:17 | — |
| F13 | "Scripting is yeah, that's the worst." A script can take two weeks of back-and-forth or an afternoon; after the visuals exist, progress becomes more predictable. | Lex #118, 00:56:27–00:56:32; [Siraj 2019](https://www.youtube.com/watch?v=8BXHmSzLEyw), 00:20:10–00:20:46 | c-10 |
| F14 | Visuals and writing "should not be separate processes"; separating them produces less connection between words and images. | Siraj 2019, 00:21:09–00:21:52 | c-9 |
| F15 | The audience is his past self; overworking a narrative erodes empathy. The quaternions video is a case where his motivation did not match the audience's. | Lex #64, 00:45:57–00:48:18 | — |
| F16 | Concrete before abstract is a principle every first draft tempts him to violate. He describes starting with a simplified, partly wrong picture as a path to accuracy. | JPBM, 00:34:32–00:40:20; [BBB Q&A 2017](https://www.youtube.com/watch?v=8r5WKpK9-m8), 00:07:12–00:08:10; [Windy walk 2019](https://www.youtube.com/watch?v=Agbh95KyWxY), 00:16:49–00:17:16 | — |
| F17 | He tests explanations as informal sample lessons to find "the things that are confusing that I didn't think were confusing." | Hope Diamond, 00:33:18–00:36:04; Siraj 2019, 00:20:01–00:20:09 | — |
| F18 | Engine is his own ManimGL, not Manim CE; CE is the community fork he recommends to newcomers. | [How I animate](https://www.youtube.com/watch?v=rbu7Zu5X1zI), 2024-10-12, 00:00:05–00:02:31; [videos README](https://github.com/3b1b/videos/blob/master/README.md); [About/FAQ](https://www.3blue1brown.com/about) | — |
| F19 | Live coding loop: Sublime + Terminus + custom bindings; `manimgl -se` drops into IPython at a line; `checkpoint_paste()` runs copied code against cached scene state; `skip`, `record`. | How I animate, 00:03:25–00:07:00, 00:43:34–00:44:01; [videos README](https://github.com/3b1b/videos#workflow) | c-26 |
| F20 | Long single-file scenes with shared locals; code is written for one video, lightly commented, and published. | How I animate, 00:05:09–00:05:30, 00:50:35–00:50:56; Dwarkesh 2023, 01:09:06–01:09:45 | — |
| F21 | Render at 4K → MP4 → Final Cut for editing. Equations are LaTeX objects; MathPix used for OCR; per-symbol colour with `t2c`; `fix_in_frame` for overlays. | How I animate, 00:42:57–00:48:40; [custom_config.yml](https://github.com/3b1b/videos/blob/master/custom_config.yml); [lorenz.py](https://github.com/3b1b/videos/blob/master/_2024/manim_demo/lorenz.py) | c-24 |
| F22 | 2D blackboard by default; linear rate when the mathematics demands it; some effects exist just because he enjoyed them. | How I animate, 00:08:48–00:08:56, 00:12:13–00:12:23, 00:19:39–00:19:46 | — |
| F23 | Code is his thinking medium: the intent is visual and cannot always be put into English before coding; when code is clunky he changes the library. | Dwarkesh 2023, 01:07:27–01:07:50; [QA 2018](https://www.youtube.com/watch?v=Qe6o9j4IjTo), 00:07:38–00:08:16; Lex #118, 01:49:39–01:50:38; [Numberphile 2026](https://www.youtube.com/watch?v=CBYhaKgah5U), 00:12:14–00:13:44 | c-12 |
| F24 | Edit sequence: lay animations on a timeline, record voiceover, edit "like a day". Blue Yeti narration mic (2020); Audacity for narration (2019). Current 2026 chain unknown. | Dwarkesh 2023, 01:06:20–01:06:41; Lex #118, 01:18:00–01:18:10; Siraj 2019, 00:24:53–00:24:56 | c-11 |
| F25 | Almost all music by Vincent Rubinetti; piano pieces in the linear algebra and calculus series by Grant. Music is a human collaboration; he says a human composer remains. | [FAQ](https://www.3blue1brown.com/faq); [QA 2018](https://www.youtube.com/watch?v=Qe6o9j4IjTo), 00:09:37–00:09:46; Numberphile 2026, 00:14:02–00:14:12; [Talking Maths in Public 2024](https://www.youtube.com/watch?v=nYwYOvluIhI), 00:10:14–00:10:34 | c-27, c-19 |
| F26 | Writing/animating/editing has been mostly a one-man shop, with contractors for music, illustration and SoME. 2025: "quantity has never been the goal"; 2026: a small team including two artists. | [Recruiting](https://3blue1brown.substack.com/p/recruiting-both-for-myself-and-for), 2025-12-04; Numberphile 2026, 00:03:34–00:04:05; FAQ/About | c-13, c-14, c-29 |
| F27 | No schedule fixation; "is it good?" Much of the job is deciding what is worth saying. | Luba 2026, 00:34:05–00:34:43; [Dwarkesh 2026](https://www.youtube.com/watch?v=TfyPshgMbug), 00:37:28–00:37:47 | c-21 |
| F28 | Grover correction: recurring viewer confusion about linearity → follow-up video; scene file stages "Glossing over linearity" and "That's on me." | [Grover post](https://3blue1brown.substack.com/p/where-my-explanation-of-grovers-algorithm), 2025-05-04; [clarification.py](https://github.com/3b1b/videos/blob/master/_2025/grover/clarification.py) | c-17 |
| F29 | Wordle correction: "a small bug that influenced the choice of what starting guess is optimal" → follow-up. Exact bug mechanism is not stated in the captured post. | [Wordle post](https://3blue1brown.substack.com/p/oh-wait-actually-the-best-wordle), 2022-02-13; [footnote.py](https://github.com/3b1b/videos/blob/master/_2022/wordle/footnote.py) | c-18 |
| F30 | Self-critique: the channel is biased toward slick, calculation-avoiding proofs; the intuitions are trained by "piles and piles of calculations"; his videos may contribute to the bias. | [A tale of two problem solvers](https://www.youtube.com/watch?v=ltLUadnCyi0), 2021-12-20, 00:34:12–00:37:38 | c-22, c-23 |
| F31 | Visual proofs never remove the need for critical thinking and checking hidden assumptions; he has re-recorded Moser's circle and the colliding-blocks explainer. | [How to lie using visual proofs](https://www.youtube.com/watch?v=VYQVlVoWoPY), 2022-07-03, 00:17:51–00:18:06; [Moser](https://3blue1brown.substack.com/p/revisiting-mosers-circle-problem), 2023-07-02; [Colliding blocks](https://3blue1brown.substack.com/p/revisiting-those-colliding-blocks), 2025-03-13 | — |
| F32 | AI for research/learning: overview and literature search that points him to the best human-written explanations; follow-up questions. | Numberphile 2026, 00:08:16–00:09:45 | c-20 |
| F33 | AI for infrastructure/refactors (renderer backend; weekend instead of a month; deliberately slowed down to keep understanding), but animation code is hand-written because of the design decisions per line. | Numberphile 2026, 00:06:02–00:08:03; [HackMIT 2026](https://www.youtube.com/watch?v=0Ge3jKLDJaA), 00:05:24–00:05:45; How I animate, 00:51:43–00:52:11; Dwarkesh 2023, 01:06:41–01:10:12 | c-25, c-12 |
| F34 | No AI for music, translations, artwork or video/image generation ("third rail" for brand/craft); AI for small data tables, Easter eggs and logistics; "net win, if you use it right." | Numberphile 2026, 00:02:55–00:03:35, 00:04:22–00:05:53, 00:14:00–00:16:16 | c-19 |
| F35 | `CLAUDE.md` in 3b1b/videos gives guidance to Claude Code; commits authored as Grant Sanderson 2025-06-30, 2025-07-01 and 2026-04-28. Its existence does not show how often or for what he uses it. | [CLAUDE.md](https://github.com/3b1b/videos/blob/master/CLAUDE.md); GitHub commits API, captured 2026-12-22 | c-28 |

### Attribution and caption cautions

- **"Souped-up version of Google" is not a Grant quote.** The trade press attributed it to him, but in the captured Dwarkesh 2026 transcript it is the host's line. Grant's own documented formulation is "Basically treat it as a better version of Google" in the Numberphile 2026 interview. Use the primary wording. This correction also changed casebook C34 and passages in `02-conversations.md`; it was found during v1.2 research and is disclosed in `CRAFT-FIDELITY.md`.
- The **Matplotlib** mention in the 2024 demo appears in a generated SciPy ODE snippet that Grant adapts to Manim; it is not evidence that Matplotlib is his animation stack. He used **ChatGPT** to get that ODE boilerplate; that is a low-stakes coding use, not animation authoring.
- In Siraj 2019, "I do have an editor and an animator" is Siraj talking about his own channel; do not attribute it to Grant.
- Freya Holmér stream material lacks speaker diarization; turn context is needed and some lines are not Grant's. It is not used for load-bearing claims here.
- YouTube re-fetch was rate-limited/IP-blocked during the final research window. YouTube evidence comes from saved transcripts and captions; auto-captions contain ASR errors ("aentic", "manom", "groed"). Quotes remain close to the captions; "lightly normalized" marks punctuation/filler work. Clean Substack, FAQ and GitHub text is more reliable for exact wording.
- The 2026 team/credits are from the official About page captured 2026-12-22; per-video attribution varies and some scenes are co-authored. No editor is listed.

## 2. Stack evidence in detail

Pinned at 2026-12-22:

| Repo | Ref | Commit | Date | Relevance |
|---|---|---|---|---|
| `3b1b/videos` | master | `c2ecb90a4a5c1138b9483de3b5153dab96b47d41` | 2026-12-16 | Actual scene code, config, workflow docs; contents CC BY-NC-SA 4.0 |
| `3b1b/manim` (ManimGL) | master | `fafa083a4fb274bba9cabde0b6e2f50ba6da0622` | 2026-09-09 | Grant's engine; setup.cfg version 1.7.2; MIT; current tree uses wgpu/GLFW/rendercanvas/WGSL |
| `ManimCommunity/manim` (CE) | tag `v0.22.1` | `16ea443e2a5f1d79db0a721161411ce916d6e733` | 2026-10-27 | Latest stable CE at research time; MIT; used only as the accessible equivalent, and our toolkit pins tested 0.19.0 instead |

**ManimGL is not one static stack.** Current master depends on `wgpu`, `glfw`, `rendercanvas`, `manimpango`, `skia-pathops`, `av`, `pydub` and other packages; shaders are `.wgsl`. PyPI `manimgl 1.7.2` (December 2024) still carries the older `moderngl`/`moderngl_window`/`PyOpenGL` stack. The README/docs still say "OpenGL" in places. Grant's 2026 remarks about a backend refactor after Apple dropped OpenGL are consistent with the migration. Do not state a single renderer without a version qualifier.

**Config facts, `3b1b/videos/custom_config.yml`:** camera resolution 3840×2160, fps 30, background `#000000`, background opacity 1.0, file-writer saturation 1.5, text font `CMU Serif`, default TeX template, Dropbox base path. ManimGL library defaults differ (1080p, 30 fps, `#333333`, Consolas), so the "look" is config and habit, not built-in defaults. Manim CE's `-qh` preset defaults to 1080p **60** fps; our wrapper sets `--fps 30` explicitly.

**Typography:** equations are LaTeX compiled to DVI and converted with `dvisvgm` to SVG. ManimGL's class is `Tex`; Manim CE has `Tex` and `MathTex`. Plain text uses Pango via manimpango. CMU Serif is set in the videos config; some 2026 scenes explicitly use Consolas for bit strings and labels. Our toolkit uses Avenir Next for Manim text and DejaVu Sans for Matplotlib; not a pixel match.

**Palette evidence:** the classic named palette lives in ManimGL defaults and is mirrored in Manim CE. Key values: `BLUE_C #58C4DD` (alias BLUE), `TEAL_C #5CD0B3`, `GREEN_C #83C167`, `GOLD_C #F0AC5F`, `RED_C #FC6255`, `PURPLE_C #9A72AC`, `PINK #D147BD`, `ORANGE #FF862F`, `YELLOW_C #FFFF00` in ManimGL and CE 0.19.x; CE 0.22.1 changed its YELLOW alias to `#F7D96F`. `COLORMAP_3B1B=[BLUE_E, GREEN, YELLOW, RED]` is an ordered-magnitude ramp, not a categorical palette. There is no dedicated palette file in `3b1b/videos`; scenes use constants plus ad hoc hex colours. Our house palette pins hex literals (`BLUE #58C4DD`, `YELLOW #F4D345`, etc.) so a library update cannot silently shift the look.

**Team (About page, 2026-12-22):** Paul Dancstep (Animation, Writing); Ashley Hamer Pritchard (Operations); Vincent Rubinetti (Music, Web Dev); Aaron Gostein (Animation); Nishad Deulkar (Animation); Mitchell Zemil (Illustration, Animation); Claire Vermillion (Illustration, Animation); plus nine past contributors. In 2024 Grant said he had no creative team; in 2026 he describes a proper team with two artists, math animators and a 3D modeler. In 2019 he mentioned using Illustrator for vectorized images and the repo tracks `.ai` source art; those are Medium-High/dated for current tooling.

**Licensing:** ManimGL MIT © 2020–2026 3Blue1Brown LLC (and earlier contributors); Manim CE MIT. `3b1b/videos` contents are CC BY-NC-SA 4.0 (noncommercial, share-alike, attribution). Palette constants are MIT-licensed library code; do not copy scene code, Pi-creature art, logo or video frames into this toolkit. This is not legal advice.

**Genuinely unknown:** computer/GPU specs; capture hardware for animated videos; current mic, audio interface, DAW and mixing chain; Final Cut version/plugins; full thumbnail workflow; whether animation code is ever AI-assisted in practice (he says he prefers hand-coding; no evidence he delegates it); exact AI tools used for the backend refactor; per-video collaborator splits.

## 3. Pedagogy evidence

Sources: 12 concept-teaching videos plus "How to lie using visual proofs" (N = 13), with two supplementary videos read but not counted. This is a curated sample coded by one researcher; counts are descriptive and have no inter-rater reliability. Full transcripts and coding notes were local; the public summary is here.

| Video | Year | Entry / what is observed |
|---|---|---|
| The essence of calculus | 2017 | Circle area → rings → derivative; names derivative ~84% in; pause/reflect; next-chapter hook |
| Vectors (Essence of LA ch. 1) | 2016 | Three perspectives, explicitly defers the abstract one; arrow as working object; no explicit pause; next hook |
| The paradox of the derivative | 2017 | Car trip → secant/tangent; explicit "pause and ponder" at the t=0 paradox; precise limit sense arrives ~47–51% |
| But what is a neural network? | 2017 | Handwritten "3" → 28×28 pixel activations → weighted sums; thin "neuron = a thing that holds a number" at 2:52; final hook |
| But what is the Fourier transform? | 2018 | Pressure-time signal → winding machine → centre of mass → x-coordinate; formula ~72–81% |
| Bayes theorem, the geometry of changing beliefs | 2019 | 210-person sample → counts → geometry → formula ~47%; explicit "generalize ... as a formula" at 4:42 |
| How to lie using visual proofs | 2022 | Three false proofs; critique-by-counterexample; self-contained close |
| A tale of two problem solvers | 2021 | Cube shadow; Alice vs Bob; end self-critique and homework |
| The hardest problem on the hardest test | 2017 | Four random points → coin flips; answer ~68–76%; explicit "difficulty is in the eye of the beholder"; practice puzzle |
| Transformers (Deep learning ch. 5) | 2024 | Broad-strokes preview, then expands; no explicit pause; next hook |
| Attention in transformers, step-by-step | 2024 | Words → embeddings → Q/K/V → scores → softmax → values; invented adjective example flagged at 5:44–6:09 |
| How to invent entropy | 2026 | Compression codes → probability partitions → entropy at 26:17 (~84%); explicit "definitions as residue of insight"; "bell resonating" bridge |
| The last IMO problem AI could not solve | 2026 | Longer discovery path; proof at ~48%; "not a bolt from out of the blue"; motivated explanation |

Observed counts (sample only):

- **13/13** open from a concrete case, demo, question or perspective-sort rather than the formal definition they teach. Five pose a direct viewer question within the first two minutes.
- **8/12** concept videos name the precise formula/definition at ≥44% of runtime or defer it. Exceptions: the thin provisional neuron definition at 2:52; attention names Q/K around 6:14–7:47 after six minutes of examples; the transformers chapter gives a three-minute broad-strokes preview before expanding.
- **13/13** contain at least one load-bearing representation shift. The shift is usually enacted before it is named; the formula then describes the new picture.
- **13/13** contain at least one explicit admission or qualification: flagged approximation, invented example, minimal placeholder, "not yet fully general", "what I'm not saying", contested evidence, or self-implicating "I'm very guilty of this". These are placed where the learner's objection would arise.
- **8/13** explicitly ask the viewer to pause, try, predict or generalise; two more invite reflection; three have none. Explicit end-of-video practice is rare (2/13). Grant calls the lack of exercises on his videos "hypocritical" relative to his own advice to work problems ([Lex #64](https://www.youtube.com/watch?v=U_lKUK2MCsg), 00:57:20–00:57:46).
- **8/13** end with a next-video/chapter hook; five are self-contained. Most return to the opening claim or give a one-sentence takeaway; several close on a caveat, homework or open question.
- **No universal beat formula.** Entry types and endings vary; the stable preference is *felt problem → concrete attempt → representation → name → check*. Length follows the motivated path: the last IMO video is about 50 minutes where a proof-only version might be 15; entropy takes ~26 minutes to need the word "entropy"; both justify the path. Likewise the 2021 self-critique warns that slickness can misrepresent how intuition is built.

Stated advice corroborates the counts: FAQ "Never start with definitions... an ending point"; "Concrete before abstract"; "Avoid pointless animations... every movement on the screen should be deliberate, with an identifiable purpose"; the JPBM checklist (motivating example, rediscoverable proofs, personal voice, diagrams) with his caveat that it is not a complete checklist; and the Lex #64 account of examples-first pattern recognition.

**Design inference:** `explain.md` adds explicit diagnosis, a length contract, an enacted prediction and a transfer problem with answer, and more deliberate practice than the videos typically include. Those are our additions to address the documented gap, not claims about Grant's videos.

## 4. Visual-convention evidence

Code and frame observations are from a curated sample and are descriptive:

- **Luminance and density:** in a 2017 neural-net, 2018 Fourier and 2026 linearity sample (3,338 frames at 1 fps), borders were 99.6–100% near-black and median lit pixels (luminance > 0.12) were about 4.2% of the frame. Long still stretches were common. This supports sparse, low-ink diagrams with held frames; it is not a rule for every video.
- **Palette use:** across 389 scene files, YELLOW, WHITE, BLUE, RED and GREEN dominate; semantic `t2c` maps are topic-specific (x is blue in some videos, red in others; eigenvectors use teal/yellow). Colour assigns roles within a video, not a fixed global legend.
- **Motion vocabulary:** FadeIn/FadeOut/Write/ShowCreation/Transform*/LaggedStart dominate. `linear` is common for flows; camera `frame.animate` appears in only 54 of 389 files (37 of 97 recent). Explicit `run_time` median 2 s; explicit waits median 2 s, p75 3 s. This is consistent with a mostly still camera, held beats and transforms, not constant panning.
- **"Pause and ponder":** the phrase appears in scene code and at least one video around 10:00; pauses are designed into the format.
- **Music:** Vincent Rubinetti's music is commissioned for 3Blue1Brown and not royalty-free; our toolkit is silent by default. No cloned voice.

Our house style (`animation-design.md`) intentionally differs in background (`#0B0E13` vs `#000000`), canvas (1080p30 vs 4K30), plain-text font (Avenir Next/DejaVu Sans vs CMU Serif/Consolas) and saturation (none vs 1.5). The math typesetting, sparse hierarchy, blue/yellow emphasis, 2D-first preference and held pacing follow the documented/observed spirit. It is not presented as a recovered private style guide.

## 5. From evidence to toolkit

| Toolkit choice | Evidence that informs it | Status of the choice |
|---|---|---|
| Manim CE 0.19.0 + TinyTeX + FFmpeg | Grant uses ManimGL, LaTeX, FFmpeg; CE is the documented newcomer path | Our accessible equivalent; not his version; 0.19.0 pinned because it was tested end-to-end here (latest CE stable at research time was 0.22.1) |
| `render.py` / `verify_render.py` / contact sheets | His repo has "no formal testing framework — scenes are tested through visual preview and rendering"; our verifier adds programmatic checks and frames | Our addition |
| 1920×1080@30, silent MP4 | 3b1b config is 4K@30; 1080p is a lighter equivalent; no audio avoids fake voice/unlicensed music | Our choice |
| Manim for math motion, Matplotlib for data | Grant's channel is Manim-first; Matplotlib is more reliable for labelled real-data charts | Our division of labour; Matplotlib is not his renderer |
| Recipes with shared variables/trackers | Every displayed number must be tied to the same variable as the geometry; tests caught readout/geometry drift risks | Our implementation |
| No AI voice/music/art; no copied assets | Grant's stated boundaries on AI artwork/music/voice and the non-MIT licence of video assets | Shared principle |
| AI writes/adapts the code | Grant prefers hand-coding because the decisions per line are the thinking; the skill exists to give an agent-run visual craft | Our agent-assisted equivalent; do not attribute it to him |

## 6. Gaps and what would change this picture

- No public style guide, no complete pre-publication review protocol, no per-video breakdown of who did what.
- Current audio/mixing chain, title/thumbnail workflow and exact 2026 tooling beyond ManimGL/Final Cut/LaTeX are undocumented.
- YouTube captions are auto/edited captions; exact wording should be checked against audio before high-stakes quotation. Clean Substack/FAQ text is stronger.
- The pedagogy coding is one coder's sample of 13 videos, not a random or blinded content analysis, and it measures designed narration, not learning gains. No claim is made that Grant's videos teach better than other explanations.
- The visual sample is three videos and a curated set of scenes, not the full 255-video catalogue.
- Our toolkit runs on macOS arm64 only in this release. Linux paths in setup are untested; Manim CE 0.22.1, ManimGL, 4K, Typst fallback and audio were not tested.
- A change in Grant's public stack or workflow after 2026-12-22, or a first-party statement showing AI-written animation/scripts, would require revising the "hand-coded animation" and "no evidence of AI-written scripts" statements.

## 7. Primary sources

Full URLs are inline above. Core first-party sources: ["How I animate 3Blue1Brown"](https://www.youtube.com/watch?v=rbu7Zu5X1zI) (2024-10-12); [Hope Diamond/Numberphile](https://www.youtube.com/watch?v=A0RH93XvSyU) (2018-12-18); [Lex #64](https://www.youtube.com/watch?v=U_lKUK2MCsg) (2020-01-07); [Lex #118](https://www.youtube.com/watch?v=U_6AYX42gkU) (2020-08-23); [Siraj #3](https://www.youtube.com/watch?v=8BXHmSzLEyw) (2019-08-20); [JPBM lecture](https://www.youtube.com/watch?v=UOuxo6SA8Uc) (2023-04-01); [Dwarkesh 2023](https://www.youtube.com/watch?v=oDyviiN4NVo); [Dwarkesh 2026](https://www.youtube.com/watch?v=TfyPshgMbug); [Luba 2026](https://www.youtube.com/watch?v=Rtkac4WHC1o); [Numberphile 2026](https://www.youtube.com/watch?v=CBYhaKgah5U); [HackMIT 2026](https://www.youtube.com/watch?v=0Ge3jKLDJaA); [Bilibili 2021](https://www.youtube.com/watch?v=-bc9EWhmDZg); [A tale of two problem solvers](https://www.youtube.com/watch?v=ltLUadnCyi0); [How to lie using visual proofs](https://www.youtube.com/watch?v=VYQVlVoWoPY); [3b1b/videos](https://github.com/3b1b/videos) with [README](https://github.com/3b1b/videos/blob/master/README.md), [custom_config.yml](https://github.com/3b1b/videos/blob/master/custom_config.yml), [CLAUDE.md](https://github.com/3b1b/videos/blob/master/CLAUDE.md); [3b1b/manim](https://github.com/3b1b/manim); [Manim Community](https://github.com/ManimCommunity/manim); [About](https://www.3blue1brown.com/about); [FAQ](https://www.3blue1brown.com/faq); Substack posts linked inline. Teaching videos analysed in §3: [Essence of calculus](https://www.youtube.com/watch?v=WUvTyaaNkzM), [Essence of linear algebra ch. 1](https://www.youtube.com/watch?v=fNk_zzaMoSs), [Paradox of the derivative](https://www.youtube.com/watch?v=9vKqVkMQHKk), [Neural networks](https://www.youtube.com/watch?v=aircAruvnKk), [Fourier transform](https://www.youtube.com/watch?v=spUNpyF58BY), [Bayes](https://www.youtube.com/watch?v=HZGCoVF3YvM), [Hardest problem](https://www.youtube.com/watch?v=OkmNXy7er84), [Transformers ch. 5](https://www.youtube.com/watch?v=wjZofJX0v4M), [Attention ch. 6](https://www.youtube.com/watch?v=eMlx5fFNoYc), [How to invent entropy](https://www.youtube.com/watch?v=l6DKRf-fAAM), [Last IMO problem](https://www.youtube.com/watch?v=Nbwv5wHQoj0).

*Evidence cut-off: 2026-12-22. Raw captures are retained locally and not redistributed.*

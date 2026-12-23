# How a 3Blue1Brown video gets made

This is the working craft note behind the skill's explain and animation workflows. It is a public-source reconstruction, current to 2026-12-22. The longer evidence table, quotes and gaps are in `research/09-craft-and-toolkit.md`; the verified software inventory is in `toolkit.md`.

**Read it for:** how a hard idea becomes a visual explanation in Grant's actual practice, which parts are documented, and which parts are our inference. **Do not read it as:** a secret formula, a claim that every video follows the same beats, or a claim that our local toolkit is his exact stack. It is not.

## The short version

Grant's public record describes a slow, iterative loop:

> ambient interest and a long list of topics → mulling, calculations and sample lessons → a core visual or unifying idea that gives the narrative its shape → a script that keeps changing while it is animated → hand-written Manim code developed scene by scene in a live loop → voiceover, music, editing → publication → public corrections and follow-up explanations.

The order is not a fixed waterfall. The visual can come before the script, the script can change because of the visual, and a topic can sit on the list for a year. What is consistent is that the explanation is built around a **concrete instance and a visual way of seeing it**, and that Grant writes the animation code himself because the design decisions are how he thinks.

## 1. Where topics come from

**Research is ambient, not a phase that starts when a project starts.** In the 2026 Luba Yudasina interview he says there is "no research phase for a particular project in the same way"; he is always learning things, keeping a long list, and a topic bubbles up when he feels confident enough. The 2021 Bilibili Q&A says the same: the research "phase" is ambient, topics accumulate for months or a year, and he cannot think of a time he started a video and began the research at that moment. [Luba 2026, 00:30:54–00:33:36](https://www.youtube.com/watch?v=Rtkac4WHC1o); [Bilibili 2021, 00:09:00–00:09:48](https://www.youtube.com/watch?v=-bc9EWhmDZg)

The list is filtered by more than novelty. In the 2018 Showmakers interview the criteria include whether an explanation would be additive, whether a hard thing becomes easy from a new perspective, and simply whether he wants to explain it. The 2025 recruiting essay mentions hundreds of accumulated topics and requests. Monthly puzzles are a deliberate short-form exception, chosen because a puzzle question fits short form while solutions do not. [Showmakers 2018, 00:45:26–00:46:30](https://www.youtube.com/watch?v=pHwzy7Y3Qa0); [Recruiting, 2025-12-04](https://3blue1brown.substack.com/p/recruiting-both-for-myself-and-for); [On monthly puzzles, 2026-06-17](https://3blue1brown.substack.com/p/on-monthly-puzzles)

**Borrowable move:** do not start from "what is the definition of X?" Start from a question whose answer would change how the reader sees X. For an agent answering immediately, that means inventing or selecting a concrete entry point; you do not get to wait a year for the click.

## 2. How he gets depth

The evidence points to four practices, not a formal research protocol:

1. **Rediscovery.** He tries a core problem himself before reading how someone else solved it, precisely to accumulate counterexamples and intuitions he would not get from the proof alone. [Lex #118, 2020-08-23, 00:08:16–00:09:19](https://www.youtube.com/watch?v=U_6AYX42gkU)
2. **Mulling, not just reading.** He describes "a lot of mulling" before a topic reaches the top of his queue and feels ready to make. [Luba 2026, 00:32:25–00:32:36](https://www.youtube.com/watch?v=Rtkac4WHC1o)
3. **Learning far beyond the video.** He says he sometimes learns "like 10 times as much" as the video needs, which gives him a sense of how far the explanation sits from the actual depth. [Lex #118, 00:13:08–00:13:22](https://www.youtube.com/watch?v=U_6AYX42gkU)
4. **Calculations and sample lessons.** To Dwarkesh he says self-learners shoot themselves in the foot by skipping calculations; the notebook and pencil are part of reading. In 2018 he described doing a dozen informal sample lessons with friends to discover "the things that are confusing that I didn't think were confusing." [Dwarkesh 2023, 01:21:56–01:23:33](https://www.youtube.com/watch?v=oDyviiN4NVo); [Hope Diamond 2018, 00:33:18–00:36:04](https://www.youtube.com/watch?v=A0RH93XvSyU)

**What is not documented:** a formal fact-checker, a fixed peer-review step before publishing, a literature-review protocol, or an exhaustive verification checklist. The record shows doing the maths, testing visuals in code, talking to people, and publicly correcting errors when they surface. Do not describe Grant's method as more institutionally rigorous than that.

**Borrowable move:** for an agent, "10 times as much" becomes: work the calculation independently and check a second way before writing. For a one-off explanation, you cannot acquire months of context, so you must be more explicit about what you verified and what you are assuming.

## 3. The script and the visual spine

This is the best-documented part of the craft, and the most useful for the skill.

**Find the core visual around which the narrative revolves, rather than writing a script and asking what pictures to add.** In the 2018 Hope Diamond interview Grant says the channel aims to put animations first in the explanation rather than as a supplement, and that it is better to think of "the core visual around which the narrative will revolve." He lets discoveries made while animating change the words. [Hope Diamond 2018, 00:31:33–00:32:10, 00:35:56–00:36:04](https://www.youtube.com/watch?v=A0RH93XvSyU)

**Sometimes the visual is the reason the video exists.** In the 2023 JPBM lecture he describes the zeta-function video: he was playing with a visualization, mapped the inputs, and the resulting picture was "screaming" at him; that gave the framing. He also says visuals can elicit new intuitions and have many times deepened his own understanding. [JPBM lecture 2023, 00:20:52–00:21:12, 00:28:19–00:28:34, 00:33:43–00:34:21](https://www.youtube.com/watch?v=UOuxo6SA8Uc)

**Visuals and writing are not separate stages.** To Siraj Raval he says the creation of visuals and writing "should not be separate processes", because while animating he often realises a paragraph should be restructured; when split across different people the connection between words and images thins. [Siraj 2019, 00:21:09–00:21:52](https://www.youtube.com/watch?v=8BXHmSzLEyw)

**Writing is real work and often the bottleneck.** "Scripting is yeah, that's the worst," he tells Lex #118. To Siraj he says a script can take two weeks of back-and-forth or be written in an afternoon; once the visuals exist, each hour of work maps more predictably to progress. To Lex #64 he describes scripts built around an "aha moment": write the script, put visuals to each sentence, narrate, edit. [Lex #118, 00:56:27–00:56:32](https://www.youtube.com/watch?v=U_6AYX42gkU); [Siraj 2019, 00:20:10–00:20:46](https://www.youtube.com/watch?v=8BXHmSzLEyw); [Lex #64, 2020-01-07, 00:55:16–00:56:17](https://www.youtube.com/watch?v=U_lKUK2MCsg)

**The audience is his past self.** He tries to speak to the version of himself who does not yet understand, with fresh eyes. He notices the downside: overworking a narrative can kill empathy, and sometimes he speaks to motivations only he has. [Lex #64, 00:45:57–00:48:18](https://www.youtube.com/watch?v=U_lKUK2MCsg)

**Concrete before abstract is a principle he has to re-apply, not a habit he never breaks.** In the 2023 JPBM lecture he says every first draft violates it; in a 2017 Q&A he calls the temptation to put the abstract truth first "extremely tempting." He also describes a useful path through incorrectness: start with a simplified, partly wrong picture that gives a foothold, then carve away what is wrong. [JPBM lecture 2023, 00:34:32–00:40:20](https://www.youtube.com/watch?v=UOuxo6SA8Uc); [BBB Q&A 2017, 00:07:12–00:08:10](https://www.youtube.com/watch?v=8r5WKpK9-m8); [Windy walk Q&A 2019, 00:16:49–00:17:16](https://www.youtube.com/watch?v=Agbh95KyWxY)

**Two self-corrections that bear on design.** "A tale of two problem solvers" (2021) ends by admitting the channel's bias toward slick, calculation-light proofs can be disingenuous; the intuitions behind Alice's clever solution are trained by "piles and piles of calculations." He says his own videos may contribute to that bias. ["A tale of two problem solvers," 00:34:12–00:37:38](https://www.youtube.com/watch?v=ltLUadnCyi0) And "How to lie using visual proofs" (2022) argues that visual arguments and polished diagrams never remove the need to check hidden assumptions and edge cases. ["How to lie using visual proofs," 00:17:51–00:18:06](https://www.youtube.com/watch?v=VYQVlVoWoPY)

**Borrowable move:** before drafting, write down one candidate spine and what it would make visible. If no spine exists, choose a numerical or algebraic example instead of a metaphor. Put in a prediction before the reveal and at least one calculation behind it. The playbook in `explain.md` turns this into a sequence.

## 4. Animation and software

**He writes the animation code by hand, in Python, in his own Manim.** In the 2024 video "How I animate 3Blue1Brown" (a recorded session with Ben Sparks), Grant calls Manim "a custom Python library... all programmatic and very bespoke." He distinguishes two versions: his own 3b1b/manim (now installed as `manimgl`, often called ManimGL), which he uses and keeps developing, and Manim Community Edition, a community fork he recommends to newcomers for better documentation and testing. [How I animate 3Blue1Brown, 2024-10-12, 00:00:05–00:02:31](https://www.youtube.com/watch?v=rbu7Zu5X1zI); [About/FAQ](https://www.3blue1brown.com/about)

The public repo picture as of 2026-12-22 is more specific: `3b1b/videos` is on commit `c2ecb90` (2026-12-16); current `3b1b/manim` master (`fafa083`, 2026-09-09) has moved its renderer to **wgpu**, while the PyPI `manimgl 1.7.2` release is older and still uses the moderngl/PyOpenGL stack. Grant's 2026 remarks about an agent-assisted backend refactor after Apple dropped OpenGL are consistent with that migration. Do not say "ManimGL uses OpenGL" without the version qualifier.

**The inner loop is live and incremental.** He codes in Sublime Text with the Terminus plugin and custom keybindings. `manimgl <file> <scene> -se <line>` drops into an interactive IPython session at a line; `checkpoint_paste()` runs highlighted code, caches scene state for a comment marker, and can skip animation or record it. The workflow is documented in the [3b1b/videos README](https://github.com/3b1b/videos#workflow) and explained in the demo at 00:03:25–00:07:00 and 00:43:34–00:44:01. Grant says the interactive shell arrived around the same time as the OpenGL implementation and was "a fundamental change to the workflow."

**Scenes are code he writes for the video, not a reusable library.** He describes long single-file scenes with shared local variables; the code is "one and done", lightly commented, made in the flow of the video. All code for past videos is on [GitHub](https://github.com/3b1b/videos) (CC BY-NC-SA 4.0; the Manim engine itself is MIT). [How I animate, 00:05:09–00:05:30, 00:50:35–00:50:56](https://www.youtube.com/watch?v=rbu7Zu5X1zI); [Dwarkesh 2023, 01:09:06–01:09:45](https://www.youtube.com/watch?v=oDyviiN4NVo)

**Software pieces documented in his workflow:**

| Piece | What is documented | Confidence |
|---|---|---|
| Language / engine | Python; his own ManimGL (`manimgl`, repo 3b1b/manim); current master uses a wgpu renderer, older PyPI uses moderngl/OpenGL; Manim CE is a different community library | High |
| Editor / live loop | Sublime Text, Terminus, custom bindings, interactive IPython, `checkpoint_paste()` | High |
| Equations | LaTeX objects rendered to SVG; `Tex(..., t2c=...)` for per-symbol colour; MathPix for LaTeX OCR in the demo | High |
| Numerics and plotting | SciPy / NumPy used in the Lorenz demo; Matplotlib appears in a generated snippet that he adapts to Manim; not his renderer | High for demo; do not call Matplotlib his stack |
| Render output | 4K at 30 fps, black background, CMU Serif in `custom_config.yml`; MP4 files | High for config; 4K "usually" per demo |
| Editing | Final Cut, where rendered MP4s are dropped and edited | High for 2024 demo |
| Voice | Blue Yeti USB mic (2020), Audacity (2019); current 2026 chain not documented | Medium-High for then; unknown now |
| Music | Almost all written by Vincent Rubinetti; piano pieces for linear algebra and calculus written by Grant | High |
| Assets | Dropbox asset paths in config; hand-drawn illustrations and some co-authored scenes by collaborators | High that collaborators exist; per-video credits vary |
| AI in production | Research/literature search, agentic infra/refactor, small data tables/logistics; not music, translations, artwork, video generation; animation code still hand-written | High; no first-party evidence of AI-written scripts |

Do not call Manim Community Edition "Grant's exact version." It is a different library with different APIs; our toolkit chooses it because it is installable, documented and testable here. See `toolkit.md` for the exact mapping.

**Animation choices are pedagogical before they are decorative.** Grant says "ninety-nine scenes out of one hundred" are 2D because "pedagogically you want it to feel like a blackboard"; only go to 3D when needed. He chooses a linear rate function when smooth easing would distort the mathematical evolution, and cheerfully admits some transforms exist because he enjoyed them. [How I animate, 00:12:13–00:12:23, 00:19:39–00:19:46, 00:08:48–00:08:56](https://www.youtube.com/watch?v=rbu7Zu5X1zI)

**Borrowable move:** our house rule is that motion must encode a change in the mathematics or data, or be cut. A transform that exists only to look expensive fails the review. Aesthetic flourish is allowed sparingly when it does not compete with the idea.

## 5. Voice, music, editing, team, publishing

**Edit sequence.** Lay out the animations on a timeline, record the voiceover, then "the actual editing is like a day." He says the little cuts are how he thinks about the final piece; handing them off would require articulating what is hard to put into words. [Dwarkesh 2023, 01:06:20–01:06:41](https://www.youtube.com/watch?v=oDyviiN4NVo)

**Music is a human collaboration.** "Almost all of it was written by Vincent Rubinetti. The piano pieces used in the Linear Algebra and Calculus series were written by me." In 2026 he says he will not use AI to generate music, translations or artwork: he has a composer and human translators. [FAQ](https://www.3blue1brown.com/faq); [Numberphile Podcast 2026, 00:14:00–00:14:12](https://www.youtube.com/watch?v=CBYhaKgah5U) He has also said background music is easy to overuse and its value is something he has surveyed and gone back and forth on. [Talking Maths in Public, 2024-08-31, 00:10:14–00:10:34](https://www.youtube.com/watch?v=nYwYOvluIhI)

**Division of labour.** Writing, animating and editing have been mostly a one-man shop, with contractors for music, hand-drawn illustration and SoME, and some co-authored videos. In 2025 he announced a small team and wrote "quantity has never been the goal"; in 2026 he said two artists were working with him and the result was better. The [About page](https://www.3blue1brown.com/about) lists Paul Dancstep (animation, writing), Vincent Rubinetti (music, web), Mitchell Zemil (illustration, animation), Claire Vermillion (illustration, animation), Aaron Gostein, Nishad Deulkar and Ashley Hamer Pritchard (operations). [Recruiting, 2025-12-04](https://3blue1brown.substack.com/p/recruiting-both-for-myself-and-for); [Numberphile Podcast 2026, 00:03:34–00:04:05](https://www.youtube.com/watch?v=CBYhaKgah5U)

**No fixed schedule.** He says he has never thought in upload cadences; the question is "is it good?" Much of the job is deciding what is worth saying in the first place. [Luba 2026, 00:34:05–00:34:43](https://www.youtube.com/watch?v=Rtkac4WHC1o); [Dwarkesh 2026, 00:37:28–00:37:47](https://www.youtube.com/watch?v=TfyPshgMbug)

## 6. Corrections and revisiting

Corrections are part of the published record, not a hidden embarrassment.

- **Grover's algorithm (2025).** Comments showed a recurring confusion about linearity; he made a follow-up video, "Where my explanation of Grover's algorithm failed." The published scene file stages a list of confusions with "Glossing over linearity" highlighted and a "That's on me" beat. [Substack, 2025-05-04](https://3blue1brown.substack.com/p/where-my-explanation-of-grovers-algorithm); [clarification.py](https://github.com/3b1b/videos/blob/master/_2025/grover/clarification.py)
- **Wordle (2022).** A small bug influenced the optimal opening guess; he made a follow-up explaining the final analysis. The captured post confirms the bug and the follow-up; the precise mechanism is not explained there. [Substack, 2022-02-13](https://3blue1brown.substack.com/p/oh-wait-actually-the-best-wordle); [footnote.py](https://github.com/3b1b/videos/blob/master/_2022/wordle/footnote.py)
- **Re-recordings.** He has revisited Moser's circle problem and the colliding-blocks explainer as "second editions", adding sections and re-recording for pacing and sound. [Moser's circle, 2023-07-02](https://3blue1brown.substack.com/p/revisiting-mosers-circle-problem); [Colliding blocks, 2025-03-13](https://3blue1brown.substack.com/p/revisiting-those-colliding-blocks)
- **Correction intake.** The FAQ includes a "Video Correction" category. Response policy is not documented.

**Borrowable move:** when the viewer is confused, treat the confusion as data about the explanation, not as a failure of the viewer. A good retry changes the representation or isolates the step. A public correction states the error plainly, fixes it, and explains what was wrong; it does not pretend the earlier version was fine.

## 7. AI in the actual production stack

The careful summary is narrower than both enthusiasts and critics tend to give.

- **Research and learning: yes.** He describes AI as useful for an overview and especially as a literature search that points him to human-written explanations. [Numberphile Podcast 2026, 00:08:16–00:09:45](https://www.youtube.com/watch?v=CBYhaKgah5U)
- **Infrastructure and refactors: yes.** He says an agent helped with a renderer backend refactor (after Apple stopped supporting OpenGL; the 2026 source tree uses wgpu) in a weekend that he had expected to take a month, and that he deliberately slowed down to keep understanding the pipeline. [Numberphile Podcast 2026, 00:06:02–00:08:03](https://www.youtube.com/watch?v=CBYhaKgah5U)
- **Animation code: still hand-written.** "There's a high ratio of design decisions per line of code"; he codes it himself. In 2024 he said Copilot did not know what he wanted with Manim; in 2023 he said the intent is visual and he cannot state it in English before writing the code. [HackMIT 2026](https://www.youtube.com/watch?v=0Ge3jKLDJaA); [How I animate, 00:51:46–00:52:11](https://www.youtube.com/watch?v=rbu7Zu5X1zI); [Dwarkesh 2023, 01:06:41–01:07:50](https://www.youtube.com/watch?v=oDyviiN4NVo)
- **Music, translation, illustration, video generation: no.** He calls AI image or video generation for the channel a "third rail" for brand and craft reasons, and keeps his composer and human translators. [Numberphile Podcast 2026, 00:02:55–00:03:35, 00:14:00–00:14:47](https://www.youtube.com/watch?v=CBYhaKgah5U)
- **Scripts: no first-party evidence.** He lists script-writing among the stages AI tools could touch, and a trade-press interview paraphrases him as using AI for research and coding; no captured first-party statement has him using AI to write or edit narration. Do not claim otherwise. The "souped-up version of Google" phrase is the host's line in the captured Dwarkesh 2026 interview, not Grant's; his own wording is "Basically treat it as a better version of Google" in Numberphile 2026. Do not put the host's phrase in Grant's mouth. [Numberphile 2026, 00:02:55–00:03:35, 00:08:16–00:09:45](https://www.youtube.com/watch?v=CBYhaKgah5U); [Analytics India Magazine, 2026-07-20](https://analyticsindiamag.com/ai-features/now-that-ai-has-all-the-answers-3blue1browns-grant-sanderson-says-humans-must-ask-better-questions/)
- **A Claude Code guidance file exists.** `CLAUDE.md` in 3b1b/videos was added by a commit authored as Grant Sanderson on 2025-06-30 and updated through 2026-04-28. Its existence shows the repo is set up for Claude Code; it does not show how often he uses it or for which scenes. [CLAUDE.md](https://github.com/3b1b/videos/blob/master/CLAUDE.md)

**What this means for our skill.** The skill is allowed to use code to make visuals; that is the point of the toolkit. It must not claim its generated scenes are Grant's own code or that he uses AI to write animation code. It should keep the human decisions — what is worth showing, which representation, what changes, what the viewer should predict — in the foreground. Our toolkit is an accessible equivalent built for agents and learners, not a revelation of his private setup.

## 8. What is not publicly documented

State these as gaps rather than filling them:

- the exact 2026 recording, mixing and audio-editing chain; room treatment; whether anyone else touches audio;
- a pre-publication review or fact-check checklist; who checks what before release;
- title and thumbnail workflow;
- the precise tooling for drafting scripts (the record says writing takes long and changes during animation; it does not show a script editor or template);
- the full set of private assets, and per-video credits beyond the public team page;
- the precise Wordle bug mechanism;
- whether or how AI touches narration or script drafting;
- how much of the "how I animate" demo is exactly the daily workflow versus a simplified live demonstration.

Also do not confuse the engine with the house style. Manim's palette, black background and CMU Serif are documented defaults and config choices; "what looks like 3blue1brown" is a matter of observed convention and taste. Our house style in `animation-design.md` is an evidence-informed design for this toolkit, not a recovered private style guide.

## 9. What we built from it

Four pieces, each labelled by kind:

| Piece | Status | What it is |
|---|---|---|
| `explain.md` | Design synthesis | A concrete teaching workflow: diagnose, entry point, spine, beats, maths checks, active learning, calibration, practice. Grounded in the documented moves; not a checklist Grant published. |
| `animation-design.md` | House style | Storyboard-first design rules, a visual-honesty checklist, palette, motion and accessibility guidance. Evidence-informed; not "Grant's private guide." |
| `toolkit/` | Our runnable equivalent | Manim CE recipes plus Matplotlib charts, a doctor, a render wrapper and a verifier. It runs here; it is not his ManimGL repo. |
| `research/09-craft-and-toolkit.md` | Evidence record | Primary-source table, quotes, dates, confidence, and gaps. The sealed local craft run contains 27 supported claims from 24 snapshots; raw captures stay out of the public tree. |

The point is not cosplay. It is to make an agent do the thing the record describes: start from a concrete case, find the picture that carries the argument, do the calculations, let the visual earn its place, make the viewer predict, test what was learned, and tell the truth about what is proven.

## Sources

Full URLs, timestamps, confidence and the claims table are in `research/09-craft-and-toolkit.md`. Primary sources include: ["How I animate 3Blue1Brown"](https://www.youtube.com/watch?v=rbu7Zu5X1zI) (2024-10-12); [Hope Diamond / Numberphile Podcast](https://www.youtube.com/watch?v=A0RH93XvSyU) (2018-12-12); [Lex Fridman #64](https://www.youtube.com/watch?v=U_lKUK2MCsg) (2020-01-07) and [#118](https://www.youtube.com/watch?v=U_6AYX42gkU) (2020-08-23); [Siraj Raval #3](https://www.youtube.com/watch?v=8BXHmSzLEyw) (2019-08-20); [JPBM lecture](https://www.youtube.com/watch?v=UOuxo6SA8Uc) (2023-04-01); [Dwarkesh 2023](https://www.youtube.com/watch?v=oDyviiN4NVo), [Dwarkesh 2026](https://www.youtube.com/watch?v=TfyPshgMbug); [Luba Yudasina 2026](https://www.youtube.com/watch?v=Rtkac4WHC1o); [Numberphile Podcast 2026](https://www.youtube.com/watch?v=CBYhaKgah5U); [HackMIT 2026](https://www.youtube.com/watch?v=0Ge3jKLDJaA); [A tale of two problem solvers](https://www.youtube.com/watch?v=ltLUadnCyi0); [How to lie using visual proofs](https://www.youtube.com/watch?v=VYQVlVoWoPY); [Bilibili Q&A 2021](https://www.youtube.com/watch?v=-bc9EWhmDZg); the [3b1b/videos](https://github.com/3b1b/videos) repo and its [README](https://github.com/3b1b/videos/blob/master/README.md), [custom_config.yml](https://github.com/3b1b/videos/blob/master/custom_config.yml) and [CLAUDE.md](https://github.com/3b1b/videos/blob/master/CLAUDE.md); [3b1b/manim](https://github.com/3b1b/manim); the [3Blue1Brown FAQ](https://www.3blue1brown.com/faq) and [About](https://www.3blue1brown.com/about); and Substack posts linked inline.

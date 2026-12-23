# How Grant Sanderson actually makes a 3Blue1Brown video — sealed craft claims

**Question.** What can be said with first-party evidence about Grant Sanderson's real idea → research → script/visuals → animation → voice/edit/music → correction pipeline, and about where AI is actually used in it?

**How to read this report.** Every sentence under *Confirmed* is the exact text of an active claim the kit judged `supported` against a verbatim quote in a saved snapshot; citations are the claim ids. The wider dossier (`research/craft-pipeline.md`) cites many additional local-archive sources that are not sealed here. Captions were captured as saved transcript snapshots (YouTube re-fetch was rate-limited/IP-blocked on 2026-12-22); transcript snapshots here are cleaned continuous text with cue timestamps removed and wording unchanged. Auto-captions may contain recognition errors; where a quote reads oddly the dossier flags it.

**Sources in this run.** 24 snapshots: 13 saved interview/lecture/talk transcripts, 6 Substack posts, the 3b1b/videos README, CLAUDE.md and two follow-up scene files, and the 3Blue1Brown FAQ.

## Confirmed · A. Research is ambient, not a discrete phase

- Grant Sanderson says that when he looks at his process, there is no research phase for a particular project in the same way; it is more like he wants to always be learning about stuff. [c-2]

- Grant Sanderson says he does a lot of mulling before it actually gets to the point where the project at the top of his queue is one he feels confident he can make the video about. [c-3]

- Grant Sanderson says the research phase for a particular video would not be concentrated into a short amount of time; instead he has a lot of things he wants to understand and learn about, and every now and then one bubbles up until he feels confident enough that it could be the next month's video. [c-4]

- Grant Sanderson says that when he researches a video he will sometimes learn like 10 times as much as he needs for the video itself, giving him a sense of how far away the material he covers is from the actual depth. [c-5]

- Grant Sanderson says that although people assume a lot of the time for a video goes into the visuals, a lot of it is just deciding what's worth saying in the first place and what's worth putting there. [c-21]


## Confirmed · B. The visual spine comes first and talks back to the script

- Grant Sanderson says that if he is thinking of a topic it is better if he thinks of the core visual around which the narrative will revolve, rather than writing a script and then later thinking what visuals to put to it. [c-6]

- Grant Sanderson says he is a big advocate of letting what he discovers while creating the visuals change what the words will be. [c-7]

- Grant Sanderson says that for one video the reason he made it was the visualizations he was playing around with; instead of writing a script and then adding some kind of cartoon to it, playing around with trying to visualize something and then seeing it in a certain way gave him the framing for how he wanted to describe it to others. [c-8]

- Grant Sanderson says he is pretty adamant that the creation of the visuals and the writing should not be separate processes, because while doing the visuals he often realizes he wants to restructure the script or rephrase part of it. [c-9]

- Grant Sanderson says the writing process takes him a meaningfully long time: people think most of the time goes into the animations, but he can spend two weeks going back and forth on what a script will be, while other times he writes a script in an afternoon. [c-10]

- Grant Sanderson says that at a deeper level he can't put into words what he wants to put on the screen except by doing so in code. [c-12]


## Confirmed · C. Production: tools, editing, division of labour

- Grant Sanderson says his editing process starts with laying out all the animations he wants in a timeline, and then once he records the voiceover the actual editing is like a day. [c-11]

- Grant Sanderson wrote that there have been contractors he worked with along the way, most notably for music and hand-drawn illustrations, and for SoME. [c-13]

- Grant Sanderson wrote that by and large the writing, animating, and editing of a typical 3blue1brown video is a one-man shop. [c-14]

- Grant Sanderson wrote that quantity has never been the goal. [c-29]

- Grant Sanderson says he would drop the rendered video file into Final Cut to do his editing. [c-24]

- Grant Sanderson says he doesn't like using Copilot with Manim because he knows what he wants to do and it doesn't quite know what he wants to do. [c-25]

- The 3b1b/videos README says that running manimgl on a file and scene with -se will drop you into an interactive mode at that line of the file, like a debugger, with an iPython terminal that can be used to interact with the scene. [c-26]

- The 3Blue1Brown FAQ says almost all of the music was written by Vincent Rubinetti, and that the piano pieces used in the Linear Algebra and Calculus series were written by me. [c-27]

- The 3b1b/videos repository contains a CLAUDE.md file that provides guidance to Claude Code when working with code in that repository. [c-28]


## Confirmed · D. Correction loop and self-critique

- Grant Sanderson wrote that a common phrase he uses on the channel is 'I want you to feel like you could have discovered this yourself', because that gets at what deep understanding means to him more closely than simply asking 'what must be true?' [c-16]

- Grant Sanderson wrote that in response to the section on Grover's algorithm in his most recent quantum computing video, he saw many comments expressing a very similar point of confusion, and he made a follow-up video that he hopes may help clarify the issues. [c-17]

- Grant Sanderson wrote that he put together a brief follow-on to the previous week's video, talking about a small bug that influenced the choice of what starting guess is optimal. [c-18]

- Grant Sanderson says there is a bias towards showing slick proofs that let you avoid doing calculations; he says he could just be projecting since he is very guilty of it, and that it feels a lot more attractive to make a video about Alice's approach than Bob's. [c-22]

- Grant Sanderson says the way people often train up the intuitions to find insights in the first place is by doing piles and piles of calculations. [c-23]


## Confirmed · E. AI in the production stack

- Grant Sanderson says he is not going to use AI to generate music, translations or artwork; he says he will use his composer, prefers the human translators he hired this year, and is not going to use it for artwork. [c-19]

- Grant Sanderson says one of the most useful things to do with these AI tools is to use them almost as a kind of literature search and point him to the human-written stuff that will be the best description. [c-20]


## Uncertain

No active claim remains inconclusive or overstated. Two trial bindings were superseded: a broader first version of the 'no research phase' claim (c-1) that the judge found only partly supported by the quote, and a longer wording of the 'quantity has never been the goal' claim (c-15) that was judged supported at low confidence; the narrower active versions (c-2, c-29) passed. Both superseded rows remain in `claims.jsonl`.

## Gaps

- **What AI is not used for in scripting.** Grant lists script-writing among the stages AI tools could touch, and the trade press paraphrases him as using AI for research and coding, but no captured first-party statement has him using AI to write or edit narration. The run makes no claim about AI-written scripts.
- **Wordle bug mechanics.** The 2022-02-13 post confirms 'a small bug that influenced the choice of what starting guess is optimal'; the precise bug is not explained in the captured post. The follow-up scene file `_2022/wordle/footnote.py` (snapshotted, not claim-bound) shows a staged 'Confessions' sequence including 'Bug in the code'.
- **Grover follow-up content.** The 2025-05-04 post confirms the follow-up and names 'linearity' as the central issue. The scene file `_2025/grover/clarification.py` (snapshotted, not claim-bound) shows a 'ListOfConfusions' scene with 'Glossing over linearity' highlighted and a 'That's on me' teacher beat.
- **Current editing/recording/music setup beyond the cited statements.** The 2024 demo shows Final Cut; the 2020 Lex interview names a Blue Yeti for narration; the FAQ credits Vincent Rubinetti and Grant for the music. No public source in this run documents the 2026 mixing/recording chain, title/thumbnail process, or pre-publish review checklist.
- **YouTube re-capture.** Direct transcript capture from this host returned IP-blocked/HTTP 429 on 2026-12-22; all YouTube evidence comes from local saved transcript snapshots, not fresh downloads. Web posts and FAQ were freshly fetched.
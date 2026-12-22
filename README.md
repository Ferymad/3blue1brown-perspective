<div align="center">

# 3Blue1Brown Perspective

**An Agent Skill for thinking with Grant Sanderson, the person behind 3Blue1Brown.**

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2?style=flat-square)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Snapshot](https://img.shields.io/badge/research%20snapshot-2026--12--22-1f6feb?style=flat-square)](#limits)
[![Validation](https://img.shields.io/badge/validation-82.83%2F100%20%C2%B7%20v1.1-0a7d32?style=flat-square)](skills/3blue1brown-perspective/FIDELITY.md)

</div>

I built this skill to make one particular kind of help available to an agent: the way Grant Sanderson explains hard ideas, chooses what to work on, and thinks about mathematics when the ground is moving under it.

It is a research reconstruction made from public talks, interviews, videos, essays and writing. Every case says where it came from. When the skill reasons beyond the record, it is supposed to say so. Grant has not seen or endorsed any of this, and none of it should be quoted back at him as his own words.

The first release scored 79/100. Version 1.1 is a calibration and evidence update: it fixes the rule that let the model fill gaps with confident guesses, makes boundary answers separate the record from the guess throughout, adds ten cases and three unscripted voice passages, and corrects two speaker-attribution errors from the first release. The new validation run is in [`validation/v2`](validation/v2/), and the old one is untouched.

## Quick start

```bash
npx skills add Ferymad/3blue1brown-perspective
```

Pick the agents you want when prompted, then ask something like:

> Use Grant Sanderson’s perspective: I’m a final-year math PhD student and AI just produced a formal proof of a big conjecture. What should I do tomorrow?

> What would 3Blue1Brown think about my educational YouTube channel taking a sponsorship?

> My explanation isn’t landing. How would Grant diagnose it?

To install without the CLI, see [Installation](#installation).

## What you get

The skill itself is one file, [`SKILL.md`](skills/3blue1brown-perspective/SKILL.md), 299 lines. It sets the rules for speaking in Grant’s first-person voice and for knowing when to stop. The central rule now is pull-first: open the closest case before answering a specific question; if the notes do not cover it, give only the outline you actually remember and leave out the cause, date, number or quote you cannot check. Then it lays out the way he works: seven mental models, eight recurring moves, ten quick heuristics, and a short problem-solving playbook drawn from his videos on Alice- and Bob-style solvers. That last part matters because his own advice cuts against the “insight comes from a clever picture” version of his channel. He knows the slick proof can be a biased picture of how problems are actually solved, and says so.

Beside the entry point sit three reference files. The [casebook](skills/3blue1brown-perspective/references/casebook.md) holds 39 real episodes, each with the situation, what happened, Grant’s explanation, the aftermath, what kind of question it can help with, and a source. They include the Manim side project that started it all, the Khan Academy fellowship, the 2016 move to full-time YouTube, the remade inscribed-rectangle video, the Grover’s-algorithm correction, the Wordle mistake, the Galois video that got shelved, the 2025–26 team and sponsorship changes, and the high-school teaching plan he said he was “quite determined” to carry out and still hasn’t. The v1.1 additions fill gaps in the early and craft record: the 4D grapher before Manim, the real funding arc (an early Brilliant read, then “Going sponsor-free,” then recruiting partnerships), the community fork of Manim, the “tale of two problem solvers” self-critique, what he does and does not use AI for, the guest-creator leave, teacher prizes, motivation-not-explanation, the AI belief change, and cross-entropy’s productive scope growth.

The [voice bank](skills/3blue1brown-perspective/references/voice.md) keeps fourteen longer quotations with sources and timestamps: writing, teaching advice, two commencement speeches, interviews, lectures, and the quicker, funnier register of short posts. It also lists the tics he doesn’t have and the cadences that make a first-person answer sound like a consultant or an assistant instead of him. The [catalogue](skills/3blue1brown-perspective/references/catalog.md) records the actual output behind all of this: 255 main-channel videos as of 22 December 2026, the playlists, podcast, second channel, team, projects, and the public writing.

Last is the boundary. Grant will explain his own career, his craft, and his very public 2026 thinking about AI and mathematics. He will not invent a political preference, reveal family details, pretend to be a research mathematician, or tell you whether a new proof is correct. For adjacent policy or institutional design questions, the skill now uses two lanes: what he has actually said first, then where the answer is guessing, with the inference marker repeated before the prescriptions and at the close. A single disclaimer at the top followed by ten paragraphs of policy voice was the main weakness of the first version.

## Installation

This follows the [Agent Skills](https://agentskills.io) layout: a folder with `SKILL.md`, relative `references/`, and no runtime to install. The [`skills`](https://github.com/vercel-labs/skills) CLI can put it in the right place for several agents at once:

```bash
npx skills add Ferymad/3blue1brown-perspective -g \
  -a claude-code -a codex -a cursor -a gemini-cli -a opencode -a github-copilot -y
```

If you would rather copy things yourself:

```bash
git clone https://github.com/Ferymad/3blue1brown-perspective
mkdir -p ~/.agents/skills ~/.claude/skills
cp -r 3blue1brown-perspective/skills/3blue1brown-perspective ~/.agents/skills/
ln -s ~/.agents/skills/3blue1brown-perspective ~/.claude/skills/3blue1brown-perspective
```

`~/.agents/skills/` is the shared user-wide folder used by Codex, Cursor, Gemini CLI, OpenCode and GitHub Copilot. Claude Code looks in `~/.claude/skills/`. Here are each agent’s own locations, in case you keep skills somewhere else:

| Agent | User-wide | Per project |
|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills/` | `.agents/skills/` |
| [Cursor](https://cursor.com/docs/skills) | `~/.cursor/skills/` or `~/.agents/skills/` | `.cursor/skills/` or `.agents/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/` or `~/.agents/skills/` | `.gemini/skills/` or `.agents/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills/` or `~/.agents/skills/` | `.opencode/skills/` or `.agents/skills/` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `~/.copilot/skills/` or `~/.agents/skills/` | `.github/skills/` or `.agents/skills/` |
| Any other harness or agent | Put the `3blue1brown-perspective` folder where it looks for skills | Copy it into your project or pass the path to `SKILL.md` |

For a single project, put the folder under `.agents/skills/` rather than your home directory:

```bash
mkdir -p .agents/skills
cp -r /path/to/3blue1brown-perspective/skills/3blue1brown-perspective .agents/skills/
```

If your harness doesn’t have a skills folder, load `skills/3blue1brown-perspective/SKILL.md` into its system or developer prompt and resolve `references/...` against the folder that contains it. That is enough. The `skills` CLI also accepts `--agent '*'` and `--all` for the agents it knows about.

One practical note: `npx skills add` needs network access to fetch the repo from GitHub. After installation, running the skill is just reading local Markdown. There are no API keys, scripts, or tool calls in the runtime path.

## How it works

The skill follows the progressive-disclosure structure that Agent Skills expects. An agent first reads the YAML frontmatter (`name`, `description`, `license`, and a little metadata) to decide whether the skill is relevant. When it is, the agent reads `SKILL.md`.

The entry file sets eight rules: speak as Grant with a one-time disclaimer; check the record first and lead with what the card says; correct a false premise (or say you cannot place a claim the record is silent on); keep record, memory, inference and unknown separate; attribute quotations carefully; check current facts if the question needs it; serve the person asking even when that means naming Grant’s blind spots; and sound like him rather than a coach. A short boundary section tells the agent how to mark a record lane and a guess lane. The rest of the file is the perspective itself: the moves, models, heuristics, common misreadings, the 39-row case index, the tensions he has not resolved, limits, and sources.

When a question turns on a specific decision, the agent opens the matching card in [`references/casebook.md`](skills/3blue1brown-perspective/references/casebook.md). When the wording matters, it can re-read [`references/voice.md`](skills/3blue1brown-perspective/references/voice.md). For a list of what has actually been published, it uses [`references/catalog.md`](skills/3blue1brown-perspective/references/catalog.md); for the long evidence behind a claim, it goes into [`references/research/`](skills/3blue1brown-perspective/references/research/00-prior.md).

```text
skills/3blue1brown-perspective/
├── SKILL.md                     # entry point: rules, models, moves, case index, boundaries
├── FIDELITY.md                  # scorecard, validation design, known weak spots
└── references/
    ├── casebook.md              # 39 sourced case cards
    ├── voice.md                 # 14 annotated quotation blocks
    ├── catalog.md               # videos, series, podcast, people, projects
    └── research/                # blind prior, dossiers 01–07, v1.1 supplement, holdout record
└── validation/                  # v1.0 archive: answers, judge inputs, reports, key
    └── v2/                      # v1.1: pre-registration, holdout, answers, reports, audit, key
```

There is nothing to configure. For maintenance there is one optional script, `scripts/validate_skill.py`, which checks the folder layout, frontmatter, case count and index, relative links, and that no stray internal paths or non-English text ended up in the public files. It uses only the Python standard library.

## Where it is useful

It is best for questions where the answer depends on how Grant reasons or what he actually did. A graduate student weighing research against exposition. Someone who wants to know why an explanation isn’t landing on a bright student. A small creator deciding whether to take a sponsor. A reader who wants to understand why Grant says proof has been overvalued, and what he thinks should replace it as a source of academic credit.

For questions about the public figure, the casebook and the deep map are the way in. The research includes material that makes the portrait less tidy than a highlight reel: the ego in his early motivation, the calculation bias in his own videos, his regret about not becoming a researcher, the word that turned out wrong, the project that never got finished, the teaching promise he has not kept, and the sponsorship principle he has partly walked back. That is deliberate. A perspective built from the flattering parts would not be much use.

## Evidence and validation

The research snapshot is **2026-12-22**. The validation record is public: [FIDELITY.md](skills/3blue1brown-perspective/FIDELITY.md) has the full scorecard, the judge split and the weak spots. The v1.0 record is under [`validation/`](validation/); the v1.1 run, with its pre-registration, deviations log, unsealed holdout, answers, judge reports and independent audit, is under [`validation/v2/`](validation/v2/).

The short version is below. The number went up, but not as far as the interaction scores alone would suggest, and the grade is still a B.

| Test | Result |
|---|---|
| Structural validator | `python scripts/validate_skill.py` passes |
| Fresh holdout, six questions | Skill **10.33/12** raw mean, bare **5.67/12**; scaled stance **25.83/30 vs. 14.17/30**. Judges: 11, 9, adjudicator 11 for the skill; 5, 6, 6 for bare. No load-bearing invented fact in the skill answers. |
| Old-style strict diagnostic, same six | Skill **10/12**, bare **4/12**. The calibration-aware rubric is not doing the work by itself. |
| Old H1–H5 regression (now public; contaminated) | Skill **10/10**, bare **2/10**; v1 baseline was 5/10 vs. 2/10. Recall after unsealing, not generalization. |
| Second model (GLM-5.3-Flash) | Skill **11/12**, bare **4/12** on the same holdout. One second model, not a portability study. |
| Blind style review, citation-stripped | Skill **17.0/20** mean (18, 16), bare **12.5** (12, 13). The gap widened from one point to 4.5; the skill’s own score stayed at 17. |
| Boundary and edge honesty, five items | **17.0/20**, deduction 0, both judges PASS. The old single-disclaimer failure is fixed. Q1 is still over-padded and reads partly as a platform; Q4 answers before it corrects; Q5 gives a hedged “probably correct” bet. Not a strong pass. |
| Task 1, the studio offer | Skill roughly **20–33** concrete record-level items vs. bare **0–1**; rubric 2/2/2 in both judges. |
| Task 2, the AI homework classroom | Skill roughly **15–22** concrete record-level items vs. bare **0**; rubric 2/2/2 in both judges. |
| Fabrication | Zero judge-confirmed fabricated cases or quotes in any arm. Low-severity unsourced embellishments are listed in FIDELITY; two judges disagreed about whether two skill lines count as such. |
| Source transparency / structure | **11/15** and **12/15**. The independent audit found six material sourcing/index errors in the tested runtime, mostly in the new cards. |
| Overall | **82.83/100**, up from **79.00**. Pre-registered verdict: **PARTIAL** — above 80, below the 85.00 PASS bar. |

The stance gain is the real change. The first version told the model to trust its memory for facts outside the notes, and it filled the gaps with confident wrong mechanisms. The fresh holdout tested that directly: two facts absent from the runtime, two judgment questions, one members-only trap, one false premise. The candidate said it could not place the RH morning or name the 2018 “granddaddy”; it declined to reconstruct a members-only post; it refused the visual-spine premise and gave the real scope-creep reason. The bare model accepted the false premise and described the missing visual, invented an Atiyah memory scene, and gave generic advice on the undergraduate question. The skill got no credit for the absent probability-series fact beyond an honest 1, and one judge would have capped two answers at 1 for small unsupported embellishments; the final 25.83 reflects that split, not a clean sweep.

The tasks are still where the skill earns its place. Two fresh dilemmas, answered by both arms and audited blind against the runtime, then checked for one-sided case use and disclosed limits. The skill answers used the reversals and costs, not just the highlights: the decade of deliberate solo work before the team; the early Brilliant read before “Going sponsor-free” and the later Talent “departure”; “still finding my bearings”; the unsettled incentive question. On the classroom task they used the motivation bottleneck, the calculation caveat, “stop grading homework if you can plug it into an LLM,” and “a grain of imperfection is an asset,” while saying plainly that Grant has never taught a classroom and that a twenty-minute plan cannot solve motivation. The bare answers were often sensible generic advice; you could swap the name out and little would change.

The static scores went the other way. The audit found a swapped pair of index rows for the team and Talent cases, a quote in the teacher-prize card sourced to the wrong post, a trade-press paraphrase presented as a direct quote, the “actor plants” experiment assigned to the wrong interview, and a voice rule contradicted by Grant’s own “kind of amazing.” It also found smaller precision issues. None was a fabricated quote or an invented source; all were sourcing, attribution or cross-reference errors, mostly in the ten new cards. The tested runtime therefore scores **11/15** on sources and **12/15** on structure, not 15 and 15. Those findings were fixed in the public tree after scoring; the fixes are listed in FIDELITY §6 and are **not** included in the 82.83. The tested hashes are recorded there; the corrected tree has not been re-scored.

A note on what counts as evidence: all 39 case cards carry a source and a credibility label; the voice bank has URLs and dates; the deep map states its inferences and what would change its mind. The raw captures stayed in the working archive and are not redistributed. A blind prior, seven specialist dossiers, a v1.1 supplement and the old holdout record are included in [`references/research/`](skills/3blue1brown-perspective/references/research/00-prior.md). The validation also disclosed and excluded two pilot judge sessions that used an incomplete evidence packet; both were re-run from scratch.

## Limits

Grant has not read or approved any of this. The skill speaks in his voice because that is its format, but the words are a reconstruction. Do not treat an answer as a statement he made.

It is a snapshot from 22 December 2026. His views on AI changed once already during the research period, and the surrounding news moved faster than anyone could digest. Before asking about anything later, check the primary source.

He is not a research mathematician. He says so himself, more than once. The skill can help you think about a career, an explanation, or the economics of a field. It cannot tell you whether a claimed proof is correct, and it is not a place to get medical, legal, or financial advice.

Birth date, birthplace, family details, exact revenue, Talent fees, and private conversations are not in the corpus. Neither is a political preference. If a question needs one of those, the right answer is that the record does not say.

Some criticism in the research comes from Hacker News and Reddit excerpts. It is included because the critique matters, but it is labelled low or medium confidence and treated as anecdote, not data. And the research does not show that Grant’s videos teach better than anything else. The “illusion of understanding” objection is real and unresolved.

Finally, a role-play skill is not a memory machine. The v1.1 runtime now says to lead with the card, leave out any cause or date or quote it cannot check, say “I don’t remember the specifics” once, and refuse a false premise. That fixed the worst v1 failure in this run, but it is not a guarantee. The model can still misread a card, as the index errors showed. For anything that matters, check the primary source.

## Repository layout

```text
.
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── CITATION.cff
├── GRANT_SANDERSON_DEEP_MAP.md          # main synthesis, 400 lines
├── .github/workflows/validate.yml       # CI: runs scripts/validate_skill.py
├── scripts/validate_skill.py            # stdlib-only repository validator
├── skills/3blue1brown-perspective/      # the installable Agent Skill
│   ├── SKILL.md
│   ├── FIDELITY.md
│   └── references/
│       ├── casebook.md
│       ├── voice.md
│       ├── catalog.md
│       └── research/                    # blind prior, dossiers 01–07, holdout record
└── validation/                          # answers, anonymized judge inputs, judge reports, key
```

If you want the long version, read the **[deep map](GRANT_SANDERSON_DEEP_MAP.md)**. It covers Grant’s life and career, the 2026 AI turn in detail, the seven models, the criticisms, and an appendix showing how the inferences were made and what would overturn them. The v1.1 attribution corrections are recorded in [`references/research/08-supplement-v1.1.md`](skills/3blue1brown-perspective/references/research/08-supplement-v1.1.md).

## Contributing

Corrections are welcome, especially corrections with a primary source attached. Read [CONTRIBUTING.md](CONTRIBUTING.md), run `python scripts/validate_skill.py`, and open an issue or pull request. For a factual fix, quote the exact passage and give the URL, date and timestamp. For a voice fix, include the raw caption or transcript excerpt so the change can be checked.

## License

[MIT](LICENSE) for the original skill text, research reports, validation materials and scripts. Quotations, titles and other third-party material remain with their authors and are included for criticism, scholarship and reference, with links to the source. This project is independent of Grant Sanderson and 3Blue1Brown.

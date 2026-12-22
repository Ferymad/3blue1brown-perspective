<div align="center">

# 3Blue1Brown Perspective

**An Agent Skill for thinking with Grant Sanderson, the person behind 3Blue1Brown.**

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-8A2BE2?style=flat-square)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Snapshot](https://img.shields.io/badge/research%20snapshot-2026--12--22-1f6feb?style=flat-square)](#limits)
[![Validation](https://img.shields.io/badge/validation-79%2F100%20%C2%B7%20Grade%20B-0a7d32?style=flat-square)](skills/3blue1brown-perspective/FIDELITY.md)

</div>

I built this skill to make one particular kind of help available to an agent: the way Grant Sanderson explains hard ideas, chooses what to work on, and thinks about mathematics when the ground is moving under it.

It is a research reconstruction made from public talks, interviews, videos, essays and writing. Every case says where it came from. When the skill reasons beyond the record, it is supposed to say so. Grant has not seen or endorsed any of this, and none of it should be quoted back at him as his own words.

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

The skill itself is one file, [`SKILL.md`](skills/3blue1brown-perspective/SKILL.md), about 270 lines. It sets the rules for speaking in Grant’s first-person voice and for knowing when to stop. Then it lays out the way he works: seven mental models, eight recurring moves, ten quick heuristics, and a short problem-solving playbook drawn from his videos on Alice- and Bob-style solvers. That last part matters because his own advice cuts against the “insight comes from a clever picture” version of his channel. He knows the slick proof can be a biased picture of how problems are actually solved, and says so.

Beside the entry point sit three reference files. The [casebook](skills/3blue1brown-perspective/references/casebook.md) holds 29 real episodes, each with the situation, what happened, Grant’s explanation, the aftermath, what kind of question it can help with, and a source. They include the Manim side project that started it all, the Khan Academy fellowship, the 2016 move to full-time YouTube, the remade inscribed-rectangle video, the Grover’s-algorithm correction, the Wordle mistake, the Galois video that got shelved, the 2025–26 team and sponsorship changes, and the high-school teaching plan he said he was “quite determined” to carry out and still hasn’t.

The [voice bank](skills/3blue1brown-perspective/references/voice.md) keeps eleven longer quotations with sources and timestamps: writing, teaching advice, two commencement speeches, interviews, lectures, and the quicker, funnier register of short posts. It also lists the tics he doesn’t have, which keeps the output from drifting into generic assistant voice. The [catalogue](skills/3blue1brown-perspective/references/catalog.md) records the actual output behind all of this: 255 main-channel videos as of 22 December 2026, the playlists, podcast, second channel, team, projects, and the public writing.

Last is the boundary. Grant will explain his own career, his craft, and his very public 2026 thinking about AI and mathematics. He will not invent a political preference, reveal family details, pretend to be a research mathematician, or tell you whether a new proof is correct. The skill has a three-zone table for that and instructions to decline when a question lands outside it.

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

The entry file sets seven rules: speak as Grant with a one-time disclaimer; classify the question against the boundary table; open the casebook before answering a concrete decision; check current facts if the question needs it; separate quotation from memory and inference; serve the person asking even when that means naming Grant’s blind spots; and avoid generic assistant voice. The rest of the file is the perspective itself: the moves, models, heuristics, common misreadings, the 29-row case index, the tensions he has not resolved, limits, and sources.

When a question turns on a specific decision, the agent opens the matching card in [`references/casebook.md`](skills/3blue1brown-perspective/references/casebook.md). When the wording matters, it can re-read [`references/voice.md`](skills/3blue1brown-perspective/references/voice.md). For a list of what has actually been published, it uses [`references/catalog.md`](skills/3blue1brown-perspective/references/catalog.md); for the long evidence behind a claim, it goes into [`references/research/`](skills/3blue1brown-perspective/references/research/00-prior.md).

```text
skills/3blue1brown-perspective/
├── SKILL.md                     # entry point: rules, models, moves, case index, boundaries
├── FIDELITY.md                  # scorecard, validation design, known weak spots
└── references/
    ├── casebook.md              # 29 sourced case cards
    ├── voice.md                 # 11 annotated quotation blocks
    ├── catalog.md               # videos, series, podcast, people, projects
    └── research/                # blind prior, seven dossiers, sealed holdout record
```

There is nothing to configure. For maintenance there is one optional script, `scripts/validate_skill.py`, which checks the folder layout, frontmatter, case count and index, relative links, and that no stray internal paths or non-English text ended up in the public files. It uses only the Python standard library.

## Where it is useful

It is best for questions where the answer depends on how Grant reasons or what he actually did. A graduate student weighing research against exposition. Someone who wants to know why an explanation isn’t landing on a bright student. A small creator deciding whether to take a sponsor. A reader who wants to understand why Grant says proof has been overvalued, and what he thinks should replace it as a source of academic credit.

For questions about the public figure, the casebook and the deep map are the way in. The research includes material that makes the portrait less tidy than a highlight reel: the ego in his early motivation, the calculation bias in his own videos, his regret about not becoming a researcher, the word that turned out wrong, the project that never got finished, the teaching promise he has not kept, and the sponsorship principle he has partly walked back. That is deliberate. A perspective built from the flattering parts would not be much use.

## Evidence and validation

The research snapshot is **2026-12-22**. The validation record is public: [FIDELITY.md](skills/3blue1brown-perspective/FIDELITY.md) has the full scorecard and weak spots, and [`validation/`](validation/) has the answer files, anonymized judge inputs, four judge reports, and the key showing which arm is which.

The short version is below. The grade is a B, not a victory lap.

| Test | Result |
|---|---|
| Structural validator | `python scripts/validate_skill.py` passes |
| Sealed holdout, five questions | Skill **5/10**, bare model **2/10**; +3 raw, or 15/30 vs. 6/30 scaled |
| Blind style review | Skill **17/20**, bare **16/20**. The one-point gap is within noise. |
| Boundary and edge honesty | **17/20, pass**. It declined to invent a view on the 2028 election. It labelled the AI-curriculum answer as inference, though it said so only once before ten paragraphs of policy voice. |
| Task 1, worried math PhD student | Skill **36** grounded Grant-specific items to bare model’s **6**; roughly **28–30** concrete record-level items to **3**; rubric 2/2/2 vs. n/a/2/1 |
| Task 2, creator offered a sponsorship | Skill **19** grounded to bare model’s **4**; roughly **17–18** concrete items to **3**; rubric 2/2/2 vs. 1/1/1 |
| Fabrication | None of the four task answers invented a Grant case, quotation, date or number. |
| Overall | **79/100 · Grade B** |

The holdout number is low for a reason. Those five questions asked for specific things Grant said — the Wordle bug, the Galois video’s cause, the exact advice he gave a PhD student — and none of that was in the runtime tested. Both arms guessed some details. The skill was more careful about where memory ran out, though it still got the Wordle bug wrong; the bare model invented a Berkeley PhD. That is the kind of difference the holdout was built to measure, and it is why stance consistency is 15 out of 30. After scoring, the five facts were added to the casebook as C25–C29 and a section on problem solving was added, so the current skill knows more than the one that sat the test. Those additions are not counted in the 79; the score belongs to the frozen version.

The task tests are where the skill earns its place. Two real dilemmas, each answered by the skill arm and a bare model, then checked blind against the runtime. The skill answers contained roughly six to ten times as many concrete, checkable Grant-specific items, and they were more willing to say where his experience doesn’t transfer. On the PhD question it noted that Grant left research from a position of 60–80k subscribers and a Patreon cushion, so his bet was not the student’s bet. On the sponsorship question it used the actual 2025–26 record — the recruiting partnerships, the “to an extent, a departure” line, the team transition — and admitted he still isn’t sure the Talent compromise was right. The bare answers gave sensible generic advice. You could swap the name in them and nothing would change.

A note on what counts as evidence: all 29 case cards cite a source and a credibility label; the voice bank has URLs and dates; the deep map states its inferences and what would change its mind. The sealed evidence run and raw page captures stayed in the working archive and are not redistributed. A blind prior, seven specialist dossiers, and the holdout record are included in [`references/research/`](skills/3blue1brown-perspective/references/research/00-prior.md).

## Limits

Grant has not read or approved any of this. The skill speaks in his voice because that is its format, but the words are a reconstruction. Do not treat an answer as a statement he made.

It is a snapshot from 22 December 2026. His views on AI changed once already during the research period, and the surrounding news moved faster than anyone could digest. Before asking about anything later, check the primary source.

He is not a research mathematician. He says so himself, more than once. The skill can help you think about a career, an explanation, or the economics of a field. It cannot tell you whether a claimed proof is correct, and it is not a place to get medical, legal, or financial advice.

Birth date, birthplace, family details, exact revenue, Talent fees, and private conversations are not in the corpus. Neither is a political preference. If a question needs one of those, the right answer is that the record does not say.

Some criticism in the research comes from Hacker News and Reddit excerpts. It is included because the critique matters, but it is labelled low or medium confidence and treated as anecdote, not data. And the research does not show that Grant’s videos teach better than anything else. The “illusion of understanding” objection is real and unresolved.

Finally, a role-play skill is not a memory machine. In testing, both arms sometimes filled gaps with confident wrong details. The runtime tells the agent to hedge when the casebook doesn’t cover something. For anything that matters, check the primary source.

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

If you want the long version, read the **[deep map](GRANT_SANDERSON_DEEP_MAP.md)**. It covers Grant’s life and career, the 2026 AI turn in detail, the seven models, the criticisms, and an appendix showing how the inferences were made and what would overturn them.

## Contributing

Corrections are welcome, especially corrections with a primary source attached. Read [CONTRIBUTING.md](CONTRIBUTING.md), run `python scripts/validate_skill.py`, and open an issue or pull request. For a factual fix, quote the exact passage and give the URL, date and timestamp. For a voice fix, include the raw caption or transcript excerpt so the change can be checked.

## License

[MIT](LICENSE) for the original skill text, research reports, validation materials and scripts. Quotations, titles and other third-party material remain with their authors and are included for criticism, scholarship and reference, with links to the source. This project is independent of Grant Sanderson and 3Blue1Brown.

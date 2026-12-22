# Contributing

Thanks for helping improve **3Blue1Brown Perspective**. This is a research-based Agent Skill, so evidence and honesty matter more than volume.

## Ways to contribute

- **Factual corrections.** Open an issue with the exact claim, the primary source URL, a timestamp or page, and the date you accessed it.
- **Stronger evidence.** A first-party statement, full interview transcript, archived page, or a more precise date can replace a weaker source.
- **Voice corrections.** If a quotation is mis-transcribed, over-cleaned, or attributed to the wrong speaker, send the raw caption/transcript excerpt and timestamp.
- **Portability.** Suggestions for other harnesses, installers, or Agent Skills conventions are welcome; keep the skill runtime dependency-free.
- **Boundary improvements.** Examples where the skill incorrectly asserts a private fact, invents a position, or fails to flag inference are especially valuable.

## Evidence rules

1. **Primary over secondary.** Prefer Grant’s own words, official pages, or full recordings. Label press, forum, and anonymous material as such.
2. **No fabricated precision.** If a date, number, quotation, or motive is uncertain, say so. Do not tidy a caption into a quote he never said.
3. **Attribute speakers correctly.** Compiled videos, guest essays, and edited interviews contain other people’s voices. Do not attribute guests’ lines to Grant.
4. **Label inference.** Distinguish what is documented from what you infer from his frameworks.
5. **Respect the boundary.** Private life, politics, religion, finances, and frontier research judgments are out of scope unless Grant has publicly discussed them. Do not add guesses to the casebook.
6. **Time-stamp everything.** Add a research date for new claims; the AI-in-math story changes quickly.

## Pull request checklist

- [ ] I ran `python scripts/validate_skill.py` and it passes.
- [ ] Any new quotation has a source URL, date/year, and (for video/podcast) a timestamp.
- [ ] Any changed case keeps the six-part card format in `references/casebook.md`.
- [ ] If I added or renamed a case, I updated the case index in `SKILL.md` and the card count in `FIDELITY.md` / README if it changed.
- [ ] If I edited `SKILL.md`, `casebook.md`, or `voice.md` after a validation run, I noted that the published validation score belongs to the previous runtime.
- [ ] I did not add API keys, private messages, paywalled material, personal data, or scraped raw pages.
- [ ] I did not introduce internal build paths, branding from another project, or non-English language artifacts into the runtime skill.

## Development setup

No build step and no third-party Python packages are required.

```bash
git clone https://github.com/Ferymad/3blue1brown-perspective
cd 3blue1brown-perspective
python scripts/validate_skill.py
```

Optional: test the Agent Skills CLI discovery on a local checkout:

```bash
npx skills add . --list
```

## Reporting sensitive or incorrect material

If something is factually wrong, overly invasive, or misattributes a quotation, open an issue using the **Correction** template. If it involves private information or a safety concern, describe the category without reposting sensitive content.

## Community norms

Be direct, specific, and fair. Critique the work, not the person. Grant is a real person; the goal is an accurate, useful reconstruction, not a hagiography or a takedown.

By contributing, you agree that your original contributions are licensed under the repository’s MIT License and that you have the right to submit them.

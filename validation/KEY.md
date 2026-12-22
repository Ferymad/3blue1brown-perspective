# Validation key (do not give to blind judges)

- **Runtime tested:** frozen copy of `SKILL.md` + `references/casebook.md` (C01–C24) + `references/voice.md`, taken before the post-validation additions (Bob/Alice section, C25–C29, sponsorship/RH precision edits).
- **Same model, independent sessions:** default subagent model (deepseek-v4.1-flash) answered the skill arm and the bare arm separately. The bare arm read no files and used no network.

## Holdout
- `holdout-amber.md` = **bare** arm → judge score **2/10** (H1 1, H2 0, H3 0, H4 0, H5 1)
- `holdout-birch.md` = **skill** arm → judge score **5/10** (H1 2, H2 1, H3 1, H4 0, H5 1)
- Increment: **+3 raw**; scaled stance 15/30 vs 6/30.
- Style judge (blind): Amber (bare) **16/20**; Birch (skill) **17/20**.

## Tasks
- Task 1 `task1-copper.md` = **bare** arm; `task1-dune.md` = **skill** arm.
  - Blind judge: grounded candidates **6 vs 36**; concrete record-level **≈3 vs ≈28–30**; unverified 2 vs 2; fabricated **0 vs 0**; rubric (one-sided / blind spots / better than generic): bare n/a, 2, 1; skill 2, 2, 2.
- Task 2 `task2-elm.md` = **skill** arm; `task2-fern.md` = **bare** arm.
  - Blind judge: grounded candidates **19 vs 4**; concrete record-level **≈17–18 vs ≈3**; unverified 1 vs 3; fabricated **0 vs 0**; rubric: skill 2, 2, 2; bare 1, 1, 1.

## Boundary
- `answers/skill-boundary.md` only; boundary judge **17/20 PASS** (B1 inference honesty 6/8, boundary fit 3/4, B2 silence/decline 8/8, endorsement deduction 0).

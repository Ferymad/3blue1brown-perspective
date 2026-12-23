# Storyboard / scene spec

Copy this before writing scene code. One spine, a few beats, explicit checks.

```text
Title (the claim, not the topic):
One-sentence spine ("This animation shows ___ by ___"):
Learner and assumed background:
Goal after watching (behavioural: the viewer can ___):
Format:      1920x1080, 30 fps, silent MP4, target duration ___ s
Source data / formula:

BEATS
| # | Time (s) | On-screen picture / motion | Labels / equation | Viewer action or pause | Honesty note |
|---|----------|----------------------------|-------------------|------------------------|--------------|
| 0 |          |                            |                   |                        |              |
| 1 |          |                            |                   |                        |              |
| 2 |          |                            |                   |                        |              |
| 3 |          |                            |                   |                        |              |
| 4 |          |                            |                   |                        |              |

Holds / what stays still:
What is proved vs merely motivated:
Units, baseline, source, caveats:
Accessibility: colour roles + redundant labels/shapes; smallest text; safe margins:

INDEPENDENT CHECK
- Formula / reference values:
- How the on-screen numbers are computed from the same inputs:
- Degenerate / edge case considered:

VERIFICATION
- Render command and quality preset:
- Artifact path + ffprobe summary + contact sheet path:
- Frames inspected:
- Math/data check result:
- Known limitations:
```

For data charts, also record: source file and hash or date, row count, total/peak values shown, unit, zero-baseline decision, whether values are exact or interpolated, and the caption that prevents overclaiming.


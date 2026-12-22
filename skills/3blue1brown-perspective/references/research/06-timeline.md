# 06 · Complete Timeline & Recent 12 Months (2025-12-22 → 2026-12-22)

Prepared: 2026-12-22 (UTC evening) by stream-timeline. Write scope: this file + `references/sources/stream6-timeline/`.
Companion raw evidence: `references/sources/stream6-timeline/README.md` and `raw/yt-dlp/` (per-video `yt-dlp --dump-json` captures, compressed as `json-{videos,shorts,streams,grantsanderson,appearances}.tar.gz`; extract to read `<videoId>.json`), `raw/yt-dlp/playlist-*.jsonl`, compact projections in `derived/{videos,shorts,streams}.tsv`, `web/wiki-3blue1brown.wiki`, `web/news/` (Wikipedia raw, Google News RSS captures, alpo.ge remark PDF). Transcripts used are in `references/sources/transcripts/` (lead archive) and `references/sources/stream2-conversations/` (stream-2 archive); Substack dates/bodies from `references/sources/stream3-expression/substack/`. (Below, `json-videos/F_0yfvm0UoU.json` etc. mean the file inside `raw/yt-dlp/json-videos.tar.gz`.)

---

## 1. Confidence legend and method

| Tag | Meaning | Examples here |
|---|---|---|
| **[A] Observed primary** | Machine-readable record captured first-hand on 2026-12-22, or raw primary document. | yt-dlp `upload_date`/`timestamp` for every public upload (156 long-form, 89 shorts, 10 streams, 20 second-channel videos); TranscriptAPI channel RDF snapshot 17:37 UTC; Substack archive dates; raw Wikipedia/Wikidata; alpo.ge PDF; archived transcripts; Grant's own Substack/community-post text. |
| **[B] Reliable secondary** | Reputable secondary source; usually headline + date + snippet, occasionally full article. | Wikipedia references/body (SciAm, Nature, Quanta, BBC, WSJ, NYT, Business Insider), Google News RSS items (`web/news/gnews-*.xml`). Bodies of most news articles were not fully read; treat as corroboration, not exhaustive. |
| **[C] Reported / approximate** | Relative or indirect dating. | YouTube community posts display only "4 days ago", "1 month ago", "1 year ago"; a few dates reconstructed from Substack or cross-references. |
| **[D] Unverified / prior-only** | No reliable source found. Do not state as fact. | Birth date/place, family, current city; exact dates of 1M/3M/5M milestones; a TED talk. |

**Method.**
1. TranscriptAPI `get_channel_info` / `get_channel_latest_videos` / channel playlists / community posts were pulled at 17:37 UTC (saved in `sources/metadata/`); pagination then hit *Insufficient Credits*, so the full catalogue was obtained with **yt-dlp** against the public channel tabs on 2026-12-22. 156 + 89 + 10 = **255**, matching the channel's "255 videos" text exactly — so the catalogue is complete for public content at snapshot time.
2. Per-video JSON gives `upload_date` (YYYYMMDD), Unix `timestamp`, duration, view/like counts and full description. **Caveat:** yt-dlp's `upload_date` is UTC-derived. First videos show `20150305`, while Wikipedia and Grant's own history say **March 4, 2015** — the timestamp is 2015-03-05 05:35 UTC = 2015-03-04 21:35 PST. Dates below are UTC calendar dates unless noted; where Wikipedia uses a local date this is flagged.
3. Substack post timestamps are exact ISO instants from stream-3's archived RSS/archive (`all_posts_archive.json`, 69 posts, 2021-04-22 → 2026-12-16); body text read from `all_posts_text.txt`.
4. Event date vs upload date is distinguished everywhere (Stanford, IAS, RH proof, HackMIT, JPBM, commencements).
5. View counts are as captured on 2026-12-22 (~17:45–18:10 UTC) and move quickly; treat as order-of-magnitude snapshots.
6. No private information was sought. Nothing about marriage, children, health, home address or family is asserted; see Gaps.

---

## 2. Chronology

### 2.1 Pre-2015 · origins and education

| Date | Event | Conf. | Source |
|---|---|---|---|
| n/a | **No birth date or birthplace is publicly documented** in current English Wikipedia (infobox `birth_date`/`birth_place` blank, article in "Year of birth missing") or Wikidata (no P569/P19). Prior's "1994, California" could not be substantiated — treat as unverified. | [A]/[D] | `web/wiki-3blue1brown.wiki`; `web/news/wikidata-3b1b.json`; `wiki-grant-sanderson.wiki` (redirect) |
| c. 2011–2015 | Studies **mathematics and computer science at Stanford**; graduates 2015. Wikipedia says bachelor's in mathematics; Grant's own About page says "studying math and computer science at Stanford" and "wrapping up my time studying math and computer science". | [A]/[B] | 3b1b.com/about (`stream4-external/3b1b-about.txt`); Wikipedia |
| 2015 (early) | Starts **Manim** as a personal Python graphics project while finishing at Stanford, "not intended to be a public-facing, professionally maintained tool". On *Showmakers* (Jan 12, 2018) he says he wanted coding practice, built a Python graphics library, and made a video as a goal for the project. | [A]/[B] | About page; Wikipedia citing Showmakers ep. 14, Jan 12, 2018 (`youtube.com/watch?v=pHwzy7Y3Qa0`) |
| — | Channel/logo name: his **right eye has sectoral heterochromia, "3/4 blue and 1/4 brown"**; a younger him thought "a unique genetic signature might be neat"; the name is "simply a direct reference to the logo". | [A] | 3b1b.com/about FAQ; Wikipedia cites Numberphile "Grant Sanderson The Hope Diamond" (2018-12-12, `A0RH93XvSyU` at 83s) |

### 2.2 2015–2017 · founding, Khan Academy, first series

| Date (UTC) | Event | Conf. | Source |
|---|---|---|---|
| **2015-03-03 23:11:55 UTC** | Channel `UCYO_jab_esuFRV4b17AJtAw` created (15:11 PST, Mar 3). | [A] | TranscriptAPI channel snapshot (`metadata/channel-info-3b1b.md`) |
| **2015-03-04 local / 2015-03-05 05:35 UTC** | First videos published: **"e to the pi i, a nontraditional take (old version)"** (`F_0yfvm0UoU`) and **"Euler's Formula Poem"** (`zLzLxVeqdQg`), timestamps 1425536122/1425536123. Wikipedia's "March 4, 2015" is the PST local date. | [A]/[B] | `json-videos/F_0yfvm0UoU.json`, `zLzLxVeqdQg.json`; Wikipedia |
| 2015-06-21 | "Euler's Formula and Graph Duality" | [A] | yt-dlp |
| 2015-08-14 | "What does it feel like to invent math?" (the "inventing math" framing later cited by Wikipedia) | [A] | yt-dlp |
| 2015-09-18 / 2015-10-04 | "How to count to 1000 on two hands" / "Music And Measure Theory" — end of 2015 with **6 uploads** | [A] | `derived/videos.tsv` |
| 2015–2016 | **Khan Academy content fellowship**: "After graduating, I worked for Khan Academy producing videos, articles and exercises, primarily focussed on multivariable calculus." Wikipedia: 2015–2016; Grant: "Since the end of 2016, my primary focus has been on 3Blue1Brown." | [A]/[B] | About page; Wikipedia |
| 2016-01-17 → 2016-12-09 | 24 uploads in 2016. Highlights: "The Brachistochrone, with Steven Strogatz" (2016-04-01); "Triangle of Power" (2016-06-26); **Essence of linear algebra** preview 2016-08-05, chapters 1–16 released 2016-08-06 → 2016-09-24; "But what is the Riemann hypothesis? Visualizing the zeta function" (2016-12-09) — his first RH explainer, a decade before the 2026 events. | [A] | yt-dlp catalogue |
| 2017-04-28 → 2017-05-07 | **Essence of calculus** chapters 1–12 (plus trailer 2017-04-28) | [A] | yt-dlp |
| 2017-07-07 | "But how does bitcoin actually work?" (currently 18.2M views) | [A] | yt-dlp |
| 2017-10-05 → 2017-11-03 | **Deep learning series**: "But what is a neural network?" (2017-10-05; now **25.85M views, his most-viewed video**), Gradient descent (10-16), Backpropagation intuitively + calculus (11-03). | [A] | yt-dlp |
| 2017-12-08 | "The hardest problem on the hardest test" (16.5M views) | [A] | yt-dlp |

### 2.3 2018–2020 · breakout, Fourier, differential equations, Lockdown Math, MIT

| Date | Event | Conf. | Source |
|---|---|---|---|
| 2018-01-12 | *Showmakers* episode 14: origin story of Manim / 3b1b | [B] | Wikipedia citation (`showmakers.libsyn.com/grant-sanderson-3blue1brown`) |
| 2018-01-26 | "But what is the Fourier Transform? A visual introduction." (12.8M views) | [A] | yt-dlp |
| 2018-12-12 | Numberphile Podcast "The Hope Diamond (with 3blue1brown)" (`A0RH93XvSyU`), source of the eye-colour story | [B] | Wikipedia; stream-2 archive `2018-12-numberphile-hope-diamond` |
| 2019-01-13 | "The most unexpected answer to a counting puzzle" (colliding blocks → π); 2019-02-03 follow-up; 2019-03-31 → 2019-07-07 Differential equations series ("But what is a Fourier series?", 19.1M views) | [A] | yt-dlp |
| 2019-12-22 | Bayes theorem videos | [A] | yt-dlp |
| 2020-03-08 → 2020-04-12 | COVID-19 / epidemic-probability videos ("Exponential growth and epidemics", "Simulating an epidemic", "Why 'probability of 0' does not mean 'impossible'") | [A] | yt-dlp |
| 2020-04-16 | "Lockdown math announcement"; **10 live streams 2020-04-17 → 2020-05-22** (playlist "Lockdown math", 11 videos incl. announcement) | [A] | yt-dlp videos + streams tabs; playlist list |
| 2020 (Fall) | Co-creator/lecturer of **MIT 18.S191 "Introduction to Computational Thinking"** with Alan Edelman, David Sanders, James Schloss, Benoit Forget; Julia-based; uses his animations. | [B] | Wikipedia citing computationalthinking.mit.edu/Fall20 |
| 2020-08 | Lex Fridman Podcast #118 ("Math, Manim, Neural Networks & Teaching"); earlier Lex #64 (2020) | [B] | Wikipedia; stream-2 archive |
| 2020-12-22 | "The medical test paradox, and redesigning Bayes' rule" | [A] | yt-dlp |

### 2.4 2021–2023 · Substack, SoME, original podcast, Wordle, documentary, awards

| Date | Event | Conf. | Source |
|---|---|---|---|
| **2021-04-22** | **Substack launches** (`3blue1brown.substack.com/p/welcome`, "3Blue1Brown"). It becomes the mailing list/early-view channel referenced in every 2026 description. | [A] | stream-3 Substack archive |
| 2021-07-16 | **SoME1 announced** ("Make math videos! | Summer of Math Exposition announcement"); results 2021-10-23. | [A] | yt-dlp |
| 2021-07-16 → 2021-09-25 | **Original "3b1b Podcast" — only 5 episodes, all in 2021** (not 2020–2022): #1 Alex Kontorovich "Improving math" 07-16; #2 Sal Khan "Beyond Khan Academy" 07-22; #3 Steven Strogatz "In and out of love with math" 08-07; #4 Dianna Cowern "From MIT to Physics Girl" 08-31; #5 Tai-Danae Bradley "Where math meets language" 09-25. Published on the `@GrantSanderson` channel (`UC78Ib99EBhMN3NemVjYm3Ig`), then dormant for 5 years. | [A] | `json-grantsanderson/*.json` |
| 2021-08 | SIGGRAPH 2021 featured speaker ("When do programmatic visuals help in understanding math?", uploaded 2021-10-14) | [B] | Wikipedia; `json-grantsanderson` |
| 2021-10-12 / 10-16 | Newton's fractal; holomorphic dynamics | [A] | yt-dlp |
| 2022-02-06 / 02-13 | Wordle information-theory videos ("crane", then correction that the best opener is not crane) | [A] | yt-dlp; Substack |
| 2022-09-26 | Netflix documentary **"A Trip to Infinity"** released; Grant contributed visuals. It won **Outstanding Graphic Design and Art Direction at the 44th News and Documentary Emmy Awards (2023)** — an Emmy for the film's graphic design/art direction, not a personal acting award. | [A]/[B] | About page; `wiki-trip-to-infinity.wiki` (citing THR, 2023-09-28) |
| 2022-10-01 | SoME2 results ("What makes a great math explanation?") | [A] | yt-dlp |
| 2023-01 | **JPBM Communications Award** lecture "Math's pedagogical curse" at Joint Mathematics Meetings (JMM 2023); uploaded on second channel 2023-04-01. | [A]/[B] | `json-grantsanderson/UOuxo6SA8Uc.json`; SIAM/AMS archive files in `stream4-external` |
| 2023-06 | Stanford Math Department commencement speech **"Ego and Math"** (uploaded 2023-06-20) | [A] | `json-grantsanderson/z7GVHB2wiyg.json` |
| 2023-10-07 | SoME3 results ("25 Math explainers you may enjoy") | [A] | yt-dlp |
| 2023 | Uploads total 11 long-form (including 2 shorts-like/live items on main channel) | [A] | yt-dlp |

### 2.5 2024–2025 · Deep Learning chapters, SoME4, guest arc, leave, Laplace, recruiting

| Date | Event | Conf. | Source |
|---|---|---|---|
| 2024-04-01 / 04-07 | "Transformers, the tech behind LLMs" (Deep Learning ch. 5, 12.0M views); "Attention in transformers, step-by-step" (ch. 6) | [A] | yt-dlp |
| 2024-05-18 | Harvey Mudd Commencement speech "What 'Follow Your Dreams' Misses" | [A] | yt-dlp |
| 2024-08-31 | "How might LLMs store facts" (Deep Learning ch. 7) | [A] | yt-dlp |
| 2024-10-05 / 10-12 | "How are holograms possible?" (7.25M); "How I animate 3Blue1Brown | A Manim demo with Ben Sparks" | [A] | yt-dlp |
| 2024-11-20 | "Large Language Models explained briefly" (9.1M); same day TNG Big Tech Day '24 talk "Visualizing transformers and attention" posted on second channel | [A] | yt-dlp; `json-grantsanderson/KJtZARuO3JY.json` |
| 2024-12-24 | "This open problem taught me what topology is" | [A] | yt-dlp |
| 2025-01-17 | Substack: "I'm looking to hire translators to dub videos" (dubbing in Spanish, French, Hindi, Portuguese, Russian, Japanese, Arabic, Korean per About FAQ) | [A] | Substack |
| 2025-02-08 / 02-23 | Terence Tao × Grant, "The cosmic distance ladder" parts 1–2 (6.75M / 1.78M views) | [A] | yt-dlp |
| 2025-03-13 | "Why colliding blocks compute pi" (revisit of 2019 puzzle; 6.75M) | [A] | yt-dlp |
| 2025-04-30 / 05-04 | "But what is quantum computing? (Grover's Algorithm)" (4.56M) and correction/reflection "Where my explanation of Grover's algorithm failed" | [A] | yt-dlp |
| 2025-05-05 | Substack "Summer of Math Exposition #4" — SoME4 begins | [A] | Substack |
| mid-2025 → | **Interviews with mathematicians about AI in math begin**; Grant later: "We had been interviewing mathematicians since mid 2025 about AI in math, with the vague thought that perhaps there was a story brewing there (how quaint those days now feel)." Footage held for a possible documentary. | [A] | Substack 2026-12-10, 2026-11-22; 2026-08-25 |
| summer 2025 | **Grant away on leave**; "I directed Patreon funds towards commissioning pieces from other creators I like, both to fill the airtime while I was away and to help share their work with this audience." He gave editorial oversight. Denied a rumour that the channel had been bought. | [A]/[C] | Community post c. Sep 2025 (`metadata/channel-posts-3b1b.md`, "1 year ago"); guest videos below |
| 2025-07-25 → 2025-09-18 | **Guest-video arc (5 videos)**: Welch Labs "But how do AI images and videos actually work?" (07-25, 2.35M); Aleph0 "The AI that solved IMO Geometry Problems" (08-17); Vilas Winstein "Simulating and understanding phase change" (08-28); Paul Dancstep "Exploration & Epiphany" (09-07); Ben Syversen "What was Euclid really doing?" (09-18, 847k). Grant later hired/interviewed some of these people; Dancstep is now listed in team (Animation, Writing). | [A] | yt-dlp; `json-grantsanderson/JEeM2ABUMoo.json`, `VohYM99j8e0.json` |
| 2025-10-05 → 2025-11-05 | **Laplace transform mini-series**: "The Physics of Euler's Formula | Laplace Transform Prelude" (10-05), "But what is a Laplace Transform?" (10-12, 2.33M), "Why Laplace transforms are so useful" (11-05). | [A] | yt-dlp |
| 2025-11-11 | **Stanford public lecture** "Who cares about high-dimensional spheres?" (MRC + Stanford Math). Uploaded 2026-01-07/08 on Stanford Math channel (`TXRUxgP1jKw`). | [A] | `json-appearances/TXRUxgP1jKw.json` description |
| 2025-12-04 21:46 UTC | **Substack "Recruiting, both for myself and for other companies (potentially yours)"** — the pivot point. Announces: (1) he will "put together a small team" after 10 years of mostly solo work — operations role first, creative roles "in a month or two"; (2) a 2026 experiment, **3b1b Talent**, "a virtual career fair, basically": partner companies featured on a page, light-touch end-of-video mentions; acknowledges this departs from his long-standing refusal of brand integrations/sponsorships and says he is thinking carefully about misaligned incentives; a win-win-win only "done right". Says he still wants the channel to feel like a personal project, "more than a company". | [A] | Substack full text |

### 2.6 2026 month by month (Dec 2025 → Dec 2026)

> 50+ dated entries. Upload dates are UTC dates from yt-dlp; "*event*" dates called out separately.

#### December 2025
- **2025-12-04** — Substack "Recruiting…" (above): team expansion + operations hire + 3b1b Talent experiment announced for 2026. [A]
- **c. 2025-12 (exact day not captured)** — Community post: SoME4 peer-review rankings live at some.3b1b.co; Grant says he is still selecting prize winners and is doing it differently this year — five prizes aimed at entries "most helpful to students" rather than general online appeal. Community metadata shows only "1 year ago". [C]
- **No long-form upload in Dec 2025** — last was 2025-11-05, next 2026-01-31 (87-day gap). [A]

#### January 2026
- **2026-01-07/08** — Stanford Math posts "Who cares about high-dimensional spheres? – Grant Sanderson (3Blue1Brown)"; recorded 2025-11-11. [A]
- **2026-01-16** — Substack "SoME4 Prizes": final selections for the supplementary "helpful for teachers" prize for 2025 SoME; peer-review results had been announced months earlier. [A]
- **2026-01-16** — Short "The ladybug clock puzzle" (`t3jZ2xGOvYg`, 60 s): first of the 2026 monthly puzzle series with MoMath / Peter Winkler. [A]
- **2026-01-31** — "Why you can't comb a hairy ball, and why we care" (`BHdbsHFs2P0`, 29:39; 3.74M views); Substack "The Hairy Ball Theorem". First long-form of 2026. [A]

#### February 2026
- **2026-02-16 / 02-18** — Shorts: "Solution to the ladybug clock puzzle"; "The lattice bacteria puzzle". [A]
- **2026-02-27** — "The most beautiful formula not enough people understand" (`fsLh-NYhOoU`, **60:23**, 1.76M views); Substack "The most underappreciated formula". Longest 2026 upload. [A]

#### March 2026
- **2026-03-12** — *The Daily Cardinal*: "'Mathematicians are just going crazy': YouTuber 3Blue1Brown packs UW lecture hall, talks high-dimensional spheres" — lecture at UW–Madison, high-dimensional spheres. [B headline/date; article body not extracted]
- **2026-03-16** — *UC Santa Cruz News*: "Against all odds, popular math animator Grant Sanderson wooed into the redwoods" — lecture visit to UCSC. [B headline/date; article body not extracted]
- **2026-03-21 / 03-25 / 03-27** — Shorts: "Bacteria Grid Puzzle Solution"; "The subset sum puzzle"; "Escher's most mind-bending piece". [A]
- **2026-03-22** — "How (and why) to take a logarithm of an image" (`ldxFjLJ3rVY`, 44:52; 2.45M views); Substack "Escher's most mathematically interesting piece". [A]

#### April 2026
- **2026-04-16** — Short "Covering 10 points, a surprisingly tricky puzzle." (`QLu_ZsRc_G0`). [A]
- **2026-04-30** — Luba Yudasina interview: "3Blue1Brown's Creator Says AI Won't Fix Education's Real Problem" (`Rtkac4WHC1o`, 1:55:28, ~264k views). [A metadata; content in stream-2 archive `2026-04-luba-yudasina…`]
- No long-form upload on the main channel in April or May 2026. [A]

#### May 2026
- **2026-05-21** — Short "Tie random ends: How many loops?" (`ZHXt0-_gSj4`). [A]

#### June 2026 — "Compression is Intelligence" launches
- **2026-06-07 11:51 UTC** — Substack "Reinventing Entropy"; **2026-06-07** — "How to invent entropy | Compression is Intelligence, part 1" (`l6DKRf-fAAM`, 31:23; 1.91M views). New flagship series: entropy built from compression/encoding rather than thermodynamics. [A]
- **2026-06-10 / 06-12 / 06-16** — Shorts: "What's the perfect encoding? How do you know?"; "Measuring the entropy of English"; "100 random chords, how many intersections?". [A]
- **2026-06-17** — Substack "On monthly puzzles": explains collaboration with MoMath and Peter Winkler; "Puzzles are perhaps the only type of math content where I feel short-form videos are better than long-form"; Jan/Feb had solution shorts, later solutions moved to Peter's MoMath Zoom sessions; he still plans long-form videos on the most beautiful solutions. [A]
- **2026-06-30** — **Dwarkesh Podcast**: "Grant Sanderson (@3blue1brown) – AI disproved a famous math conjecture. Now what?" (`TfyPshgMbug`, 1:33:39, ~496k views). Discussion framed around OpenAI's disproof of the **unit distance conjecture**; Grant's "conjecture generator / definition generator" framing; "good mathematicians prove theorems, great mathematicians come up with conjectures, greatest come up with definitions." **Not October.** [A metadata; stream-2 transcript] (Prior lead said "Dwarkesh Oct 2026" — corrected.)

#### July 2026
- **2026-07-16 12:01 UTC** — Substack "But what is cross-entropy?"; **2026-07-16** — "Cross-entropy: Compression ratios as loss functions | Compression is Intelligence, part 2" (`GlYgs6v2YfU`, 33:51; 1.04M). [A]
- **2026-07-19** (external context) — Levent Alpöge (Anthropic) posts a counterexample to the **Jacobian conjecture**, credited to Claude. [B] Wikipedia "Alpöge's proof of the Riemann hypothesis" (Background → Artificial intelligence).
- **2026-07-20** — *Analytics India Magazine*: "Now That AI Has All the Answers, 3Blue1Brown's Grant Sanderson Says Humans Must Ask Better Questions". [B headline/date only]
- **2026-07-24** — Short "The 64 sugar cubes puzzle" (`6XPlmCDNLNc`). [A]

#### August 2026
- **2026-08-18** — Short "The jumping pegs puzzle" (`rYyJm1tD3d0`). [A]
- **2026-08-25 21:44 UTC** — Substack "Peer review for SoME5" + community post: SoME5 peer review live at some.3b1b.co. Grant writes: "It's been a bit quiet on 3blue1brown in recent months, but ironically I've had more going on than ever… my main change this year has been to take on more of a team, and if I'm honest, I'm still finding my bearings on how best to change my workflows around that." Pipeline: a **collaboration with Welch Labs on reinforcement learning**; **something on what's happening with AI in math** (interviews since mid-2025, possibly a documentary); "lots of specific stories around the pieces of math that LLMs h…". [A]
- **Early August 2026** (external context) — Anthropic staffer Jarred Sumner prompts an unreleased Claude to attack RH; 31M output tokens, 650 ideas, 60 agents; no proof, improved lower bound on zeros on critical line. [B] Wikipedia citing Anthropic research post 2026-08-10, WSJ 2026-08-15.

#### September 2026 — IMO video, HackMIT, Numberphile
- **2026-09-18 17:12 UTC** — **"The last IMO problem AI could not solve"** (`Nbwv5wHQoj0`, 51:55; 3.24M views) + a same-day short version (`bRQEWPA832A`) + Substack. Written "in collaboration with Nishad Dulkhar" (ASR; team lists **Nishad Deulkar**, Animation). About the IMO 2025 problem that AI could not solve. Grant's closing reflections (45:56–51:30):
  - The proof was already known and already on YouTube (e.g. Dedekind Cuts); the contribution is a **"motivated explanation"** — "the narrative by which a viewer can feel like that proof is almost obvious."
  - "I think it even helps to give a name to what this other thing is that's not just a proof… I'm just gonna call it a motivated explanation."
  - With machines able to produce proofs to famous problems, "what you see is a lot of mathematicians stepping back and reflecting on how the purpose of doing mathematics… has always been about furthering human understanding." "What's useful is not the proof or even the result, it's all of that surrounding understanding and the spillover effects."
  - "If you're able to generate proofs that don't necessarily come with human understanding, that kind of completely defeats the point." Proposes formalising "motivated explanation" and giving it the same academic credit as proof.
  - Cites his guest post on **Terry Tao's blog, "If math is more than proof, we need to better celebrate the rest of it" (terrytao.wordpress.com, 2026-09-18)**; Evan Chen IMO 2025 notes; "I am guessing this will be the first of many thoughts I want to express about the whole AI and math matter."
  - Ends with a Patreon commenter's quote: the value of the problem "is human"; note in description says the quoted author asked that the second paragraph read "I believe the value of this question as a mathematical discovery is no less real than that of frontier mathematics, albeit different in nature."
  - Career-fair link at 23:45 (3b1b Talent live by then). [A + transcript]
- **2026-09-24** — "The collie and the pug | HackMIT keynote 2026" — actually published on `@GrantSanderson` (`0Ge3jKLDJaA`, 9:20); Substack "The Collie and the Pug": "What do you say to a group of students at a hackathon in 2026? Are you building in order to learn, or learning in order to build?" Keynote for HackMIT 2026. [A metadata + Substack]
- **2026-09-25** — Short "The Phone Number puzzle" (`ausLKMojXaY`). [A]
- **2026-09-28** — **Numberphile Podcast: "The Glimmer in our Eye (with Grant Sanderson)"** (`CBYhaKgah5U`, Numberphile2, 57:12, ~76k views): "AI has become the biggest talking point in mathematics. We spoke with Grant Sanderson…"; description links his Tao guest post. [A metadata]
- **September 2026** (external context) — Navier–Stokes priority dispute pitting Alpöge & Tristan Buckmaster against OpenAI. [B] Wikipedia Alpöge article.

#### October 2026 — the "math world on fire" videos
- **2026-10-06** (external context) — OpenAI bulk-releases hundreds of mathematical papers, incl. a quasi-Riemann hypothesis; Alpöge praises their "good taste". [B] Wikipedia Alpöge article.
- **2026-10-08** (external context) — *Proofs and Prompt* publishes "100 reactions to 100 solutions" — cited in Grant's Oct 16 description as "a finger on the pulse of how mathematicians are feeling right now". [A description]
- **c. 2026-10-08/09** — Community post: "I'm going to record a simple Q&A video for your questions about what's going on with AI in math. What's on your mind? What's most confusing right now?" (5.8K likes; displayed "2 months ago"). This is the prompt for the Oct 16 video, which opens "I put up this post last week soliciting questions". [A via transcript; date approx]
- **2026-10-09** — Exa AI Labs conversation "Exa and 3Blue1Brown: Attention over all the world's information" (`P2AtYAdsrcc`, Exa AI Labs, 30:46): knowledge should not live only in model weights, compression trick behind cheaper retrieval, hiring through work. [A metadata/description]
- **2026-10-16 16:15 UTC** — **"There's never been a better time to go into math"** (`LKrwhjOI8Nc`, 40:44; 3.01M views) + Substack. His major AI-in-math essay video and answer to the solicited Q&A. Reconstructed from transcript:
  - Opens: "the whole math world is on fire talking about AI and math"; students and professors are afraid; one comment: "A math PhD here, just tell me what to do tomorrow."
  - Thesis: "there has never been a better time to go into math, that there's never been a better time to fund math, and that maybe the most radical change that we'll see in this moment is a reframing of how we assign academic credit, but that the actual institution of math and what it is remains surprisingly unaffected, even in a hypothetical future where machines can do anything that mathematicians can currently do, but better."
  - Frames mathematicians' work as **proof machine, conjecture machine, theory machine**; as proof becomes cheap, "proof was a very valuable proxy for that and it's losing its value as a proxy. At this point, it's a form of raw data." "Proof in and of itself has probably been overvalued for decades."
  - Teaching is "one of the most safe positions from a standpoint of AI job displacement because it's so relational… No amount of clarity generated through a screen is going to substitute for that."
  - "Math will always be valuable to humans in so far as there is joy in doing it"; cites his own audience ("millions of you… wallowing in the beauty of math"; "it's not like millions of you out there are willing to pay for that… but thousands of you are, and that makes all the difference"), Brady Haran's Numberphile as his most popular channel, and Martin Gardner's Scientific American column.
  - On why it is the best time: not because AI unlocks opportunities, but because "the community as a whole knows that it needs to change and so many people are leaning back looking for guidance… you as a new entrant… stand to actually influence what it becomes at one of the most pivotal times in its history."
  - Advice to a PhD student: "I would do three blue one brown"; lean into what you love; use proof-generating machines for theory if you want; if you don't like the models, "plant a flag in the sand" for "math by humans for humans"; give lots of talks because oral presentation becomes a better measure of understanding; most concrete advice: go on a long walk with a friend and reflect on what you love about math.
  - Close: "For my part, I still love math. I'm always going to love math. I'm always going to love finding ways to visualize it and share them with you on this channel." [A + transcript]
- **2026-10-19** — Institute for Advanced Study posts **"The Role of Exposition in the Future of Mathematics – Grant Sanderson"** (`PtCPLLuMK1o`, 1:06:46; ~269k views). *Event:* **2026-09-30**, IAS campus: "a talk about what math means to him… the appeal that mathematics holds at an emotional level"; walks through a proof that every closed loop contains an inscribed rectangle, using Möbius strips and Klein bottles, arguing the joy and value of math lies in the process of understanding and transferable ideas. [A metadata/description; event date from description]
- **2026-10-23 00:30 UTC** — Substack **"An artist's take on AI in math"**: Grant notes "One of the changes for 3blue1brown this year has been to take on more of a team around what has traditionally been more of a solo project"; hosts a guest essay by new animator/illustrator **Mitchell Zemil** on generative AI from the artist's perspective. [A]
- **2026-10-25** — Short "The Sphere Intersection Puzzle" (`V_uq3v6xK-4`); earlier full solutions posted to Patreon/members (`members.3blue1brown.com`). [A]
- **2026-10-29** — *Business Insider*: "Cornell professor says mathematicians need 'rizz' in the AI era" — press coverage of the Strogatz podcast exchange ("Mathematical 'rizz'"). [B headline/date]

#### November 2026 — Compression part 3, podcast returns, Riemann Hypothesis
- **2026-11-17 16:43 UTC** — **"This algorithm changed how I think about compression | Compression is Intelligence, part 3"** (`qbsb9DpdZ6s`, 37:25; 2.11M views) + Substack "How to compress text to 1 bit per character" + short "Encoding the encyclopedia on a rod" (`0IZcjWtWmDA`, same minute; 967k).
  - Topic: arithmetic coding / asymmetric numeral systems, Shannon's estimate, reframing pretraining; chapter "Reflections on 'Compression is Intelligence'" at 27:29; cites Jacob Filipp's Dr. Dobb's arithmetic-coding article, Nayuki, ANS papers (arXiv 0902.0271, 2201.01741, 2510.13867), Ilya Sutskever "An Observation on Generalization", prequential coding.
  - Description plugs "Channel career fair: 3b1b.com/talent", "New store items: 3b1b.com/store", "Early views for supporters: 3b1b.com/support"; "Secret Enscreen Vlog" blooper. [A]
- **2026-11-17** — Freya Holmér: "quaternions with @3blue1brown" (`Bks3gVLnlNw`, 2:07:29): "A short conversation with Grant Sanderson… about quaternions, animation & rendering! We were gonna talk more about AI but fortunately there were too many other things to talk about." [A metadata/description]
- **2026-11-18** — 3b1b Podcast **#2 of revamp: "Jordan Ellenberg on Being Dispensable"** (`s_lGhOD8uN4`, 1:08:32; ~85k views), on `@GrantSanderson`. [A]
- **2026-11-20 (Friday)** — **Levent Alpöge (Anthropic) announces a formal proof of the Riemann Hypothesis and the generalized RH for Dirichlet L-functions**, developed with an internal version of Claude, formalized in Lean. [B, multiple]
  - Same-day coverage: *Scientific American* (Joseph Howlett, "Anthropic mathematician proves Riemann hypothesis, most famous problem in all of math", archived 2026-11-20 14:54 UTC), *Nature* ("Mathematicians astounded by AI and human-written proofs of iconic Riemann hypothesis"), *Quanta* ("A claimed proof of the Riemann hypothesis"), *NYT* ("Anthropic Mathematician Claims to Have Solved Math's Most Famous Problem"), *BBC* ("…an Anthropic worker says he may have cracked the biggest"). [B headlines/dates in `web/news/gnews-Levent+Alpoge+Riemann+hypothesis.xml`; body facts via Wikipedia article on Alpöge's proof]
  - Primary document linked by Grant: **https://alpo.ge/remark.pdf**, "Remark", dated 2026-11-20 (archived as `web/news/alpo.ge-remark.pdf`, PDF 245 KB).
  - **2026-11-21** — Lean FRO and Mathlib Initiative announce they verified the proof and have full confidence in its correctness. Original proof ≈17 million lines of Lean; a ~300,000-line more efficient version released by Anthropic's Luke Sernau on 2026-11-25. Alpöge released no natural-language proof; Clay Mathematics Institute called formal verification "a moment of enormous historic significance" but human understanding "arduous". [B] Wikipedia article + its references; date of verification per Wikipedia.
  - Context immediately before: Alpöge began RH work 2026-10-06; development ran to 2026-11-16; "tens" of cases of Claude producing fundamental/impressive suggestions. [B] Wikipedia citing Alpöge's Remark and SciAm 2026-11-24.
- **2026-11-22 02:02 UTC** (displayed as Nov 21 in US time zones) — **"We've been asking: 'What if AI solved the Riemann Hypothesis?'"** (`zqzk43bSdDI`, 13:38; **4.085M views, 52.0K likes at capture**, ~4 days after upload → his fastest-growing 2026 video). Substack version posted **2026-11-22 15:09 UTC**, title same, subtitle **"A collection of interviews over the last year and a half"**; its text:
  > "Since mid-2025, we've conducted interviews with mathematicians and experts in adjacent fields to gather their thoughts on AI in their respective fields. For a while, we've sat on the footage, unsure of exactly what to do with it, especially as the story and discussion around it have exploded and evolved rapidly over the last few months. One question we commonly asked was 'How would you feel if there was an AI-produced proof of the Riemann Hypothesis, lean-verified, but impossibly long for humans to understand?' After Friday's announcement of the RH solution, we compiled a collection of their answers."
  - Description opens "**Hypothetical no more**"; links Alpöge's remark PDF and Alessandro Maria Masullo's GRH work; lists speakers by timestamp: 0:00 Kevin Buzzard; 0:45 Ken Ono; 1:14 Elliot Glazer; 1:28 Jordan Ellenberg; 2:18 Leo de Moura; 3:14 Terence Tao; 5:25 Daniel Litt; 6:42 Adam Brown; 8:29 Alex Kontorovich; 10:24 Johannes Schmitt; 11:02 Ankur Moitra; 11:59 Jared Duker Lichtman; 12:39 Ken Ono. **"Correction at 13:20 – Alpöge clarified that the '250,000 pages' estimate was a joke."**
  - **Form:** not a new interview or an explainer of the proof; a **rapid-turnaround montage of answers from interviews Grant's team recorded over ~18 months**, stitched to the news. Grant's own voice is the framing question (posed to every interviewee) and the connective thesis; the strong opinions are the guests'.
  - **What is said (montage, ASR transcript; speaker labels not present in transcript, attribution only where safe):** Buzzard-type opening on the joke of an inscrutable billion-line proof ("Tee hee! That's a great question! Because it appeals to my sense of humor… pages and pages but like no explanation of why… That would be funny."); "Hundreds, if not thousands of papers are written assuming the Riemann hypothesis is true… a quantum leap in knowledge"; "As a romantic in terms of mathematics, what you describe would be horrible. I would want a human being involved in the proof and I'd like to believe that the proof is beautiful"; a logician "would get like a very sick enjoyment out of that… inscrutable proofs… fascinating"; Tao-like argument that a 20-billion-token Lean proof nobody can read "is not a proof… I just don't care that that exists"; Leo de Moura-type verification optimism ("First good news. We have a curated statement… run the comparator… checked it with two, three different kernels… a proof is not static… people would search breaking into it… a great day for math"); Tao on four-colour theorem as brute-force precedent and the hope that "something amazing has to… a new type of mathematics has to be created"; Tao's guess that "the more realistic situation is that the AI produces a poorly exposited proof that's verified in Lean and then people and/or the AI work together to exposit it better"; Daniel Litt's "scrolls of ancient wisdom… notes from the Gods telling us that things are true without really being very clear on why"; **Grant's own inserted thesis**: "My hope is that… given these artefacts, perhaps this billion-line Lean proof… the language models will also, as well as being superhuman at producing proofs, also be superhuman at interpreting proofs and trying to understand proofs. I think this is maybe the biggest divergence I noticed yesterday at the conference between me and the other speakers. These things, as well as being superhuman provers, will also be superhuman explainers. They're already excellent at explaining known facts." Then a physicist (Adam Brown?) on LLMs as patient, non-judgmental explainers, "only as good as the very best humans"; and a counter-voice: "If another mathematician comes up to me and says, hey, I figured out the Riemann hypothesis… I go, what is it?… Tell me the answer. I have to understand. That's why I'm doing this." Another: "The reason proof is… the mechanism by which we arrive at truth… Proof is our epistemology… But that's not understanding itself… you can understand a proof in a picture… the understanding happens somewhere else." Another: "I'm kind of cheering on them. I'm really hoping that at some point DeepMind just comes out and says, hey, our model proved the Riemann hypothesis. Here's the Lean proof," balanced by concern "if this progress is actually extremely fast… will these models really continue to act in our best interest… O3… was a very notorious liar"; commoditization framing: "when something becomes cheap or commoditized in society, the things we value become orthogonalized… certain types of problem solving are going to become cheaper… we're gonna value a little bit less over time"; "Move 37" framing — "is this a move 37 for X?"; "such a move 37 moment might come when a machine produces the proof of the Riemann… or Millennium problem or even comes up with a deep theory that synthesizes all these different fields…"; closing (Ken Ono): "Every time that a theorem or open problem is solved… the solution isn't the end… what we learn from solved problems will be used to generate new problems and new conjectures and the pursuit of knowledge about integers and primes will go on." [A transcript; speaker attributions are partly inferential — see Verification notes]
  - **Backlash / correction:** *Business Insider* (2026-11-24) "Mathematicians are furious over an Anthropic researcher's joke about a 250,000-page proof" — Grant's description carries the correction that the "250,000 pages" estimate was a joke. [B headline + A description]
- **c. 2026-11-21/22** — Community post (~"1 month ago" on Dec 22): "I'm spinning up the podcast again, largely to have conversations with mathematicians about the moment and what they value about math and want to see preserved. For this first episode of the revamp, I had back on Steven Strogatz. Let me know who else you'd love to hear from, especially any mathematicians who aren't already on lots of podcasts." [A text; C date]
- **2026-11-30** — Short "The three fruits puzzle" (`jDa0PE8k-5o`): "Artwork by Claire Vermillion, animations by Aaron Gostein. Part of a series of monthly puzzlers: momath.org/mindbenders". [A]

#### December 2026 (through Dec 22)
- **2026-12-05** — 3b1b Podcast **#3 of revamp: "This 1994 essay foreshadowed the math conversation today, with Toby Hendy | 3b1b Podcast"** (`ivoLGbfgwlc`, 1:18:53; ~133k views): discussion of William Thurston's "On Proof and Progress in Mathematics"; companion video on Toby Hendy's channel (`vOBvAAuhXZM`) on a Poincaré essay on the future of math. [A metadata; Substack 12-10]
- **2026-12-08 22:26 UTC** — Short **"The music of 3blue1brown"** (`tJM1wvycAXg`, 2:08; ~157k views, 7.6K likes): "Celebrating a 10 year collaboration" with composer Vincent Rubinetti. [A]
- **2026-12-10 03:33 UTC** — Substack **"Podcast, puzzles, and what's coming up"** — the key state-of-the-channel letter:
  - "I recently spun up a podcast. Or rather, I revived a long-dormant podcast. We had been interviewing mathematicians since mid 2025 about AI in math, with the vague thought that perhaps there was a story brewing there (how quaint those days now feel). At some point, I may still turn all of that into a kind of documentary, a brief history of 'what just happened'. In the meantime, I shifted to making newer interviews into podcast episodes, which I can share more casually… as the conversation continues to unfold." First episodes: Strogatz, Ellenberg, Toby Hendy.
  - **Claire Vermillion** "for the last few months, we've had an illustration intern"; she helped turn podcast snippets into shorts (Strogatz clips: "AI and Humanity's value", "Mathematicians need rizz", "What are you telling students?"; Ellenberg clip: "The benefit and drawback of human intuition").
  - **Puzzles:** "Through 2026, we've been doing monthly puzzles, in collaboration with MoMath"; latest Oct (spheres), Nov (bear/fruit); upcoming Dec puzzle about ants on a circle (`PqAaD4J8Soc` early link); plans a few long-form videos on the more beautiful solutions; early views posted to Patreon.
  - **Two main videos in the pipeline:** (1) "a fun way π shows up in the Mandelbrot set, which until quite recently lacked a proof that was (in my opinion) satisfying"; (2) "well, it's a bit hard to explain, but I'm absolutely loving every minute of putting it together, and I'll simply say it's easily one of the most absurd projects I've worked on."
  - **New store items:** vinyl album with Vince (`store.dftba.com/products/3blue1brown-vinyl-record`) marking 10 years; color-changing **Newton Fractal mug** that reveals an image when warm; smaller **pi plush keychain** with embedded NFC chip easter egg. [A]
- **2026-12-10 19:22 UTC** — Short "Unfathomable intricacy arising from simple expressions" (`PjoqI7yKpec`, 1:31): "A few musings prompted by staring at my coffee mug while working on a new video." [A]
- **2026-12-11 14:39 UTC** — Short **"16 ants on a circle"** (`FRxrnyYaNuc`, 46 s): December puzzle; "Part of a series of monthly puzzlers: momath.org/mindbenders/". [A]
- **2026-12-16 22:51 UTC** — **"This solution defies* expectations"** (`j2OwxOGwadU`, 17:18; **1.106M views, 16.1K likes in ~5 days**) + Substack same title. Description: "Did I say defies? I meant 'makes clever use of'." A deterministic puzzle that "becomes strangely easier to solve when randomness is introduced, thanks to the linearity of expectations." Timestamps: Puzzle introduction; Productive procrastination; Linearity of expectations; Applying it to our puzzle; More challenges. Links: virtual career fair **3b1b.com/talent**; Patreon members post with solutions to others. [A]
- **2026-12-18** — 3b1b Podcast **#4 of revamp: "Alex Kontorovich on the Wildest Year in Math History | The 3b1b Podcast"** (`n4iX1vKXza8`, 1:41:57; ~302k views). [A]
- **c. 2026-12-18** — Community post (~"4 days ago"): "It was touching to see how many people showed appreciation for Vince's work on the channel's music. Producing the vinyl was a fun project to commemorate 10 years of collaboration done largely for our own joy, but to my surprise, we sold out here pretty quickly… I'm sorry we can't ship any more in time for the holidays, but we did get a new batch in production available for pre-order." [A text; C date approx]
- **2026-12-22 snapshot** — Channel: **8.85M subscribers, 255 videos** (TranscriptAPI 17:37 UTC). Wikipedia had 8.81M subs / 806M views as of Dec 3, 2026. 2026 long-form to date: 10 videos. [A]

---

## 3. State of Grant / 3b1b at 2026-12-22

### 3.1 What he is building
- **"Compression is Intelligence" (3 parts, Jun 7 → Nov 17, 2026)** is the flagship new long-form series: entropy as compression (part 1), cross-entropy as a compression-ratio loss for pretraining (part 2), arithmetic coding/asymmetric numeral systems as a lens on "compression & intelligence" and LLM pretraining (part 3). It connects Shannon information theory to modern ML and to Ilya Sutskever's "An Observation on Generalization"; it is the clearest 2026 successor to the "Essence of…" / Deep Learning series. The Nov 17 Substack companion is titled "How to compress text to 1 bit per character".
- **Monthly puzzles with MoMath and Peter Winkler** (2026): twelve short puzzle videos (Jan–Dec) plus two solution shorts (Jan, Feb); a 13-video "2026 Monthly Puzzles" playlist. Grant says puzzles are "perhaps the only type of math content where I feel short-form videos are better than long-form". He still wants long-form videos on the most beautiful solutions. Example of collaborative production: Nov "three fruits" credits illustration (Claire Vermillion) and animation (Aaron Gostein).
- **AI-in-math documentary / interview project**: interviews have been running since **mid-2025**; footage was held for a possible documentary ("a brief history of what just happened"); newer interviews are being released more casually as **podcast episodes** since late Oct 2026. The Nov 22 RH video was a montage cut from that archive. This is arguably the defining project of 2025–26.
- **3b1b Podcast revived** (Oct 27, 2026) on the separate `@GrantSanderson` channel (152K subscribers): Strogatz (Oct 27), Ellenberg (Nov 18), Toby Hendy (Dec 5), Kontorovich (Dec 18); short clips for social media; audio on podcast platforms (legacy RSS/Spotify links from 2021 still in descriptions). Original run: 5 episodes, Jul–Sep 2021.
- **Team + business**: the Dec 4, 2025 post marked a deliberate shift after 10 years of mostly solo making. About page (captured Dec 22, 2026) lists team: **Paul Dancstep** (Animation, Writing), **Ashley Hamer Pritchard** (Operations), **Vincent Rubinetti** (Music, Web Dev), **Aaron Gostein** (Animation), **Nishad Deulkar** (Animation), **Mitchell Zemil** (Illustration, Animation), **Claire Vermillion** (Illustration, Animation). Past contributors: James Schloss (SoME operations), Quinn Brodsky, Dawid Kołodziej (shorts), Kurt Bruns, Josh Pullen, River Way, Vivek Verma, Sridhar Ramesh, Ben Hambrecht.
- **3b1b Talent** ("Think of it as a virtual career fair"): announced Dec 4, 2025 as a 2026 experiment; live by Sep 2026 (`3b1b.com/talent`, linked in IMO Sep 18, compression Nov 17, puzzle Dec 16 descriptions). He frames it as light-touch recruiting partnerships that should not influence video content, and openly acknowledges it departs from his prior no-sponsorship stance; "recruiting partnerships through 3b1b Talent" is now the About-page answer to "Can my organization sponsor one of your videos?" — the answer for in-video brand integrations remains **no**.
- **Store / physical products**: 10-year vinyl with Vince Rubinetti (sold out quickly, second batch pre-order), Newton-fractal color-changing mug, pi-plush NFC keychain.
- **Next up (as of Dec 10 letter):** a video on a satisfying proof of how **π shows up in the Mandelbrot set**; "easily one of the most absurd projects I've worked on"; a **Welch Labs × 3b1b reinforcement-learning collaboration** announced in the Aug 25 letter but not yet published on the main channel by Dec 22.
- **Other formats:** talks and long interviews are constant: Stanford public lecture (Nov 11, 2025), UW–Madison & UC Santa Cruz (Mar 2026), Luba Yudasina (Apr 30), Dwarkesh (Jun 30), HackMIT keynote (Sep 24 post), Numberphile Podcast (Sep 28), IAS (Sep 30 event / Oct 19 upload), Exa AI Labs (Oct 9), Freya Holmér quaternions stream (Nov 17), 3b1b podcast.

### 3.2 What he is saying
- **AI has made proof cheap; understanding is the scarce good.** "Proof in and of itself has probably been overvalued for decades" (Oct 16). Proof was a proxy for understanding and "is losing its value as a proxy"; it is now "a form of raw data." What matters is surrounding understanding and spillover effects (Sep 18).
- **"Motivated explanation"**: his proposed name for the narrative/insight that makes a proof feel almost obvious rather than a bolt from the blue; he wants the math community to formalise it and give it academic credit (Sep 18). His Oct 16 and Nov 22 material repeats the same priority: proof is "the mechanism by which we arrive at truth", not understanding itself.
- **"There's never been a better time to go into math"** (Oct 16): because the community knows it must change and is looking for guidance; a new entrant can shape what math becomes. Practical advice: theory building, oral presentation, talks, follow what you love; if you dislike AI, build "math by humans for humans". He says teaching is comparatively safe from AI displacement because it is relational.
- **On the RH moment**: he had been asking interviewees the hypothetical question since mid-2025; when it became real he immediately surfaced their answers. His own stated hope/expectation is that models will be **superhuman explainers as well as provers**, and he says this was "maybe the biggest divergence I noticed yesterday at the conference between me and the other speakers." The montage gives serious space to opposing views (proof is the point; a human must understand; brute-force Lean proofs may be worthless or even harmful), so the video is better read as curating a debate with a hopeful Grant thesis than as a manifesto.
- **Worried about:** students' and professors' fear/uncertainty; a research culture and credit system built on proof-as-proxy; AI progress possibly "extremely fast" and models' alignment/truthfulness (his montage gives the "notorious liar" concern room); loss of human understanding; models and private companies "scooping" mathematicians (themes in the wider 2026 discourse he curates, e.g. Strogatz "what should earn academic status?", Kontorovich "wildest year in math history").
- **Excited about:** AI as explainer/interpreter and as a theory-building tool; compression/information as a unifying lens for intelligence; the public appetite for math (his channel, Numberphile, Martin Gardner); a more open, outward-looking math community; the ability of a small team to do more ambitious projects.
- **Funding/independence:** viewer-funded via Patreon and memberships/early views ("thousands of you… makes all the difference"); explicitly no in-video sponsorships; 3b1b Talent is a supplementary recruiting-partnership model he calls a departure and a careful experiment; guest videos in 2025 were Patreon-funded commissions, not a sale of the channel.

### 3.3 New formats / changes in 2026 vs earlier
- Short-form monthly puzzles (new in 2026), plus entropy/compression explainer shorts; podcast revival with video and social clips; illustration intern → team; more hand-drawn/illustrative collaboration (Vermillion, Zemil); vinyl/mug/keychain merch; recruiting business; AI-in-math interview archive as a durable asset; a "Q&A as essay video" format (Oct 16).

---

## 4. Biographical facts table

| Fact | Best evidence | Confidence | Source |
|---|---|---|---|
| Full name: Grant Sanderson | Wikipedia, channel, about page | High [A] | Wikipedia; 3b1b.com/about |
| Birth date / birthplace | Not given in current Wikipedia infobox or Wikidata (no P569/P19). Prior's "1994, California" is unverified. | **Not publicly documented** [D] | `wiki-3blue1brown.wiki`; `wikidata-3b1b.json` |
| Family: parents, siblings, spouse, children | No public information found; not investigated (privacy). | Unknown | — |
| Current residence | Not publicly documented in sources checked. | Unknown | — |
| Channel name origin | Right eye sectoral heterochromia, "3/4 blue and 1/4 brown"; logo loose depiction of right eye. Chose a "unique genetic signature" as a younger person; also fitting because channel is about ways of seeing math. | High [A] | 3b1b.com/about FAQ; Wikipedia citing Numberphile "The Hope Diamond" 2018-12-12 at 83s |
| Education | Stanford, mathematics and computer science; BA mathematics 2015 (Wikipedia). About page: "studying math and computer science at Stanford"; Stanford Daily 2020 ID's him as '15. | High [A]/[B] | About page; Wikipedia; `stream4-external/stanford-daily-2020-01-24.txt` |
| Khan Academy | Content fellowship 2015–2016; produced videos, articles, exercises, mainly multivariable calculus; full-time 3b1b "since the end of 2016". | High [A]/[B] | About page; Wikipedia |
| MIT 18.S191 | Fall 2020 co-creator/lecturer with Alan Edelman, David Sanders, James Schloss, Benoit Forget; Julia. | Medium-High [B] | Wikipedia citing MIT site |
| First video | "e to the pi i, a nontraditional take (old version)" + "Euler's Formula Poem", uploaded 2015-03-04 ~21:35 PST = 2015-03-05 05:35 UTC. Channel created 2015-03-03 23:11:55 UTC. | High [A] | yt-dlp timestamps; TranscriptAPI; Wikipedia |
| Manim origin | Side project while wrapping up Stanford; built Python animation library for coding practice; Showmakers Jan 12, 2018 explains he built a graphics library and gave himself a video as a goal; about page says it began as "a scrappy playground of code… not intended to be a public-facing, professionally maintained tool". Community fork exists; he recommends Community Edition for newcomers and calls his own version a testing ground. | High [A]/[B] | About page; Wikipedia |
| First podcast run | "3b1b Podcast" episodes #1–#5, 2021-07-16 → 2021-09-25; channel `UC78Ib99EBhMN3NemVjYm3Ig` (@GrantSanderson). | High [A] | yt-dlp metadata |
| Podcast revival | Oct 27, Nov 18, Dec 5, Dec 18, 2026; Strogatz, Ellenberg, Toby Hendy, Kontorovich. | High [A] | yt-dlp metadata; Substack |
| Awards | JPBM Communications Award 2023 (JMM lecture "Math's pedagogical curse"); "A Trip to Infinity" (2022, Netflix) won Outstanding Graphic Design and Art Direction, 44th News and Documentary Emmy Awards (2023) — Grant contributed visuals to the film. | High [A]/[B] | second-channel uploads; About page; Wikipedia "A Trip to Infinity"; THR via Wikipedia |
| Commencement/keynote speeches | Stanford Math "Ego and Math" (Jun 2023); Harvey Mudd "What 'Follow Your Dreams' Misses" (May 18, 2024 upload); HackMIT 2026 "The collie and the pug" (posted Sep 24, 2026). | High [A] | yt-dlp metadata |
| Substack | Launched 2021-04-22; 69 posts through 2026-12-16. | High [A] | stream-3 Substack archive |
| Channel scale (snapshot) | 8.85M subscribers; 255 videos = 156 long-form + 89 shorts + 10 streams; long-form lifetime views sum ≈ 582M (plus shorts/live); 2026 long-form: 10. | High [A] | TranscriptAPI channel info 17:37 UTC; yt-dlp |
| Most popular video | "But what is a neural network? | Deep learning chapter 1" (2017-10-05), 25.85M views. Then Fourier series 19.1M, bitcoin 18.2M, hardest problem 16.5M, colliding blocks 14.4M, Vectors 13.5M. | High [A] | yt-dlp snapshot |
| Membership/team | 7 listed team members + 9 past contributors (see 3.1). | High [A] | 3b1b.com/about |
| TED talk | No evidence found. | Not confirmed [D] | Google News queries; not exhaustive |

---

## 5. Verification notes on disputed / easily mistaken dates

1. **Channel created vs first video.** Created 2015-03-03 23:11:55 UTC; first two videos uploaded 2015-03-04 21:35 PST = 2015-03-05 05:35 UTC. So "channel created March 3" and "first video March 4" are both correct in different time zones; yt-dlp's UTC date shows 2015-03-05. Not a contradiction. Two videos share the first-upload second-range; the "first video" is arguably "e to the pi i… (old version)", later superseded by "e^(iπ) in 3.14 minutes, using dynamics" (2019-07-07, `v0YEaeIClKY`), and the "Euler's Formula Poem" links to it. "Old version" in the title is a later rename, not evidence of a re-upload.
2. **"255 videos" ≠ 255 long-form.** Exactly 156 long-form + 89 shorts + 10 streams = 255 at capture. Catalogue is therefore interpretable: shorts began Dec 2023; streams all Apr–May 2020.
3. **Dwarkesh 2026 is June 30, not October.** `TfyPshgMbug`, "Grant Sanderson (@3blue1brown) – AI disproved a famous math conjecture. Now what?", upload 2026-06-30, 1:33:39. The conjecture discussed is the **unit distance conjecture** (OpenAI). The 2023 Dwarkesh appearance is separate.
4. **"Podcast originally 2020–2022" is wrong.** Original run: five episodes, Jul 16–Sep 25, 2021 only. Revival: Oct 27–Dec 18, 2026 (4 episodes). Announcement community post appears "1 month ago" on Dec 22; first revival episode predates it by ~4 weeks. Substack letter Dec 10 explains why interviews became episodes.
5. **Stanford public lecture:** *event* Nov 11, 2025; *uploaded* to Stanford Math channel Jan 7/8, 2026 (`TXRUxgP1jKw`). Do not list as a 2026 event.
6. **IAS lecture:** *event* Sept 30, 2026; *uploaded* Oct 19, 2026 (`PtCPLLuMK1o`). Event predates the Oct 16 main video by two weeks and the RH video by seven weeks.
7. **HackMIT keynote:** uploaded Sept 24, 2026 on `@GrantSanderson` (`0Ge3jKLDJaA`); the keynote's exact delivery date at HackMIT is not in the metadata (HackMIT is typically a September weekend) — only the upload date is verified.
8. **RH video 21 vs 22 Nov.** Upload timestamp 2026-11-22 02:02 UTC = Nov 21 evening US; TranscriptAPI/YouTube display "Nov 21, 2026"; Substack post is 2026-11-22 15:09 UTC. Event: Alpöge announcement Fri Nov 20; Lean FRO/Mathlib verification Nov 21. All three dates are "correct" for different things/time zones.
9. **RH video is a compilation, not fresh interviews or Grant's analysis.** Substack subtitle: "A collection of interviews over the last year and a half"; recorded since mid-2025. Speakers named in the description; ASR transcript has no speaker labels, so line-by-line attribution beyond the description's timestamps is inferential. Grant's own voice includes the framing question and the "superhuman provers… also superhuman explainers" thesis (~7:17–7:35). The "250,000 pages" claim was a joke by Alpöge; Grant added a correction at 13:20 after backlash (Business Insider Nov 24).
10. **Alpöge proof facts** (from Wikipedia article "Alpöge's proof of the Riemann hypothesis", accessed Dec 22, 2026): announcement Nov 20; formal proof of RH **and** GRH for Dirichlet L-functions; developed with internal Claude; verified by Lean FRO and Mathlib on Nov 21; ~17M lines originally, ~300k-line version Nov 25; no natural-language proof; Clay called verification historically significant but human understanding arduous. Treat Wikipedia as a secondary synthesis; primary sources are alpo.ge/remark.pdf and the SciAm/Nature/Quanta coverage.
11. **Community-post dates are approximate.** YouTube shows relative strings only. Reconstructed: "Q&A about AI in math" ≈ Oct 8/9 (confirmed by Oct 16 video opening "I put up this post last week"); SoME4 rankings ≈ Dec 2025; guest-video explanation ≈ Sep 2025; vinyl post ≈ Dec 18, 2026; podcast-revamp post ≈ Nov 21/22, 2026. Substack dates are exact.
12. **SoME timeline:** SoME1 2021; SoME2 2022; SoME3 2023; SoME4 2025 (announced 2025-05-05; rankings c. Dec 2025; prizes 2026-01-16); SoME5 2026 (peer review live 2026-08-25; results not yet observed by Dec 22). SoME moved from annual to a gap year in 2024; the prior's "2024–2025 SoME" is imprecise.
13. **2026 guest/team overlap:** "The last IMO problem AI could not solve" is co-written with Nishad Deulkar (now Animation team); "three fruits" artwork Claire Vermillion (intern→team) and animation Aaron Gostein; Paul Dancstep (2025 guest) now lists Animation, Writing. This is not a "guest video" year like 2025; the main channel's 2026 long-form is still presented as Grant's authored work with named collaborators.
14. **"Compression is Intelligence" is 2026, not 2024–25.** Part 1: Jun 7; part 2: Jul 16; part 3: Nov 17, 2026. Playlist `PLQjjvQ4fxJo8` = 3 videos.
15. **Monthly puzzle count:** 12 puzzle shorts in 2026 + 2 solution shorts (Jan, Feb) = 14 shorts; playlist `PLesPJv602fwg` holds 13 (through Nov; Dec's "16 ants on a circle" not yet added at capture). Do not say "13 puzzles".
16. **Emmy:** not a personal Emmy and not for the channel; "A Trip to Infinity" won Outstanding Graphic Design and Art Direction at the 44th News and Documentary Emmy Awards (2023); Grant is credited by his own About page with "contributing visuals" to the documentary.
17. **TED talk:** no reliable evidence found; do not repeat as fact. (Not exhaustively searched.)
18. **1M/3M/5M subscriber milestones:** exact dates not verified in this pass; only current counts (8.85M Dec 22; 8.81M Dec 3 per Wikipedia) are evidenced. The channel has not reached 10M by Dec 22, 2026 per snapshot.
19. **Prior's "Manim fork after friction":** About page frames the Community Edition positively ("Luckily some folks got together…"); it does not confirm "friction" as the narrative. Keep that detail as unverified.
20. **Views:** 2026 view counts are >2 months old for older videos; RH 4.09M / IMO 3.24M / Oct 16 3.01M / Compression pt3 2.11M / Dec 16 1.11M as of ~18:00 UTC Dec 22, 2026. Growth on RH and Dec 16 videos is very fast; numbers will be stale quickly.

---

## 6. Delta vs `00-prior.md`

**Overturn**
1. **Podcast timeline.** Prior: "original 'The 3b1b Podcast' likely 2020-2022". Actually original = 5 episodes, Jul 16–Sep 25, 2021; dormant 5 years; revived Oct 27–Dec 18, 2026 with four episodes on the separate `@GrantSanderson` channel. (Prior also didn't know there was a 2026 podcast at all.)
2. **Birth date/place "around 1994 in California".** Not in Wikipedia or Wikidata; no reliable source found. Downgrade to unverified/do not state.
3. **"Small, independent team".** Prior assumed a small existing team. In fact 3b1b was essentially a one-man shop plus contractors (music, illustration, SoME) through 2025; Grant explicitly declined team growth for a decade and announced a deliberate team build only on **2025-12-04**, followed by a 2026 recruiting business (3b1b Talent). The "small independent team" is now literally 7 people and a narrow recruiting-partnership funding stream — new since the prior.
4. **"Funded mainly by viewers via Patreon and perhaps memberships."** Mostly confirmed, but more specific: viewer-funded Patreon + early-access memberships + store; **explicitly no in-video brand integrations/sponsorships**; 2026 adds **3b1b Talent** recruiting partnerships (he calls this a departure he is uneasy about). Guest videos in 2025 were Patreon-funded commissions during a leave, not ads.

**Deepen**
5. **"AI is a tool and a threat/opportunity; unsure how optimistic."** He is now one of the most articulate public voices on AI in math: a sustained 18-month interview project (from mid-2025), a documentary in progress, four podcast episodes, and three major 2026 video essays (Sep 18, Oct 16, Nov 22). His position is neither booster nor doomer: proof is cheapening and "overvalued", understanding/"motivated explanation" is what should be credited; he is *hopeful* LLMs become superhuman explainers (and notes this puts him at odds with other speakers), *excited* about theory-building tools and the public appetite for math, *worried* about credit systems, students' fear, speed/alignment and loss of human understanding.
6. **"Visual intuition should precede formalism."** Still true but insufficient to describe 2026: his complementary idea is **"motivated explanation"** — narrative/insight that makes a proof feel inevitable — and his 2026 flagship "Compression is Intelligence" applies a *representation change* lens (entropy ↔ compression ↔ prediction) to ML. Video essays (Oct 16, RH) are now mostly talking-head/narration with fewer animations.
7. **"Stanford-trained mathematician; briefly Khan Academy."** Precise: Stanford math & computer science, BA mathematics 2015; Khan Academy content fellowship 2015–2016; full-time 3b1b since end of 2016; MIT 18.S191 co-lecturer Fall 2020; also JPBM award 2023, Stanford and Harvey Mudd commencement speeches, HackMIT 2026 keynote, IAS 2026 lecture.
8. **Manim's origin and governance.** More precise: built while finishing Stanford; Showmakers Jan 12, 2018 is the origin interview he gives; About page now explicitly separates his fast-moving "testing ground" from the recommended Community Edition. "Friction" is not confirmed by his own site's framing.
9. **"Channel name from eye colour"** — confirmed in his own FAQ with exact detail: right eye sectoral heterochromia, ~3/4 blue and 1/4 brown; also a deliberate "weird-sounding" mark and a fit with "seeing math in certain ways."

**Add (new since prior)**
10. **Catalogue and cadence:** 156 long-form + 89 shorts + 10 streams = 255 videos; 8.85M subscribers (Dec 22, 2026). Long-form uploads per year: 2015:6, 2016:24, 2017:28, 2018:16, 2019:14, 2020:11, 2021:7, 2022:7, 2023:11, 2024:9, 2025:13, 2026:10 (to Dec 22). Top video remains "But what is a neural network?" (25.85M). 2026 output is roughly half of 2017's peak; the 2026 shift is toward AI-math essays, a 3-part series, short puzzles and podcast, not volume.
11. **Substack:** launched 2021-04-22; 69 posts; in 2026 it carries announcements, companion essays, early puzzle views, the Dec 10 state-of-the-channel letter. This is now a primary channel for his thinking.
12. **Monthly puzzles with MoMath/Peter Winkler (2026):** 12 puzzle shorts and a planned long-form solutions series; first new short-form format he has sustained.
13. **2025 guest arc:** five guest videos (Welch Labs, Aleph0, Vilas Winstein, Paul Dancstep, Ben Syversen) while Grant was on leave in summer 2025, funded by redirecting Patreon money to commissioned pieces; not a change of ownership; some guests became collaborators/team.
14. **Awards/public roles:** JPBM Communications Award 2023; Emmy (film) for A Trip to Infinity (2023); Stanford "Ego and Math" 2023; Harvey Mudd 2024; Stanford public lecture Nov 11, 2025; UW–Madison & UCSC March 2026; IAS Sept 30, 2026; HackMIT 2026; Numberphile Podcast return Sept 28, 2026; Dwarkesh June 30, 2026; Lex Fridman #64 & #118 (2020).
15. **The Riemann Hypothesis is now a live 3b1b storyline:** his first RH video was 2016-12-09 ("But what is the Riemann hypothesis? Visualizing the zeta function"); on 2026-11-22 he released the AI-RH interviews video (4.09M views in ~4 days). The event itself (Alpöge/Claude/Lean, Nov 20–21, 2026) is the context that makes this the single most important recent development for understanding him.
16. **Next projects signalled:** π-in-Mandelbrot video; "most absurd" project; Welch Labs RL collaboration; podcast continues taking guest suggestions; AI-in-math documentary still possible.

---

## 7. Gaps and cautions

- **Biography:** birth date/place, parents/siblings, location, and any personal/family news are not publicly documented in the sources checked. This was not investigated further out of privacy; do not fill from memory or aggregator sites.
- **Subscriber milestones** (1M/3M/5M) and precise dates they were crossed: not verified; only Dec 2026 counts. Most-viewed-video figures are a Dec 22 snapshot and exclude the second channel/shorts.
- **Lecture details:** UW–Madison (Mar 12, 2026) and UC Santa Cruz (Mar 16, 2026) are known from news headlines/dates only; article bodies and exact lecture dates/titles were not extracted (Google News links resolved only to a JS page). IAS event date is from Grant's/ IAS's YouTube description. HackMIT keynote delivery date not confirmed.
- **Headline-only coverage:** Analytics India Magazine (Jul 20, 2026), Business Insider (Oct 29, 2026, on "rizz"), SCMP (Nov 3, 2026), WSJ/NYT/BBC/Nature articles on the RH proof — used only as corroboration of dates/claims; full texts not read. No Guardian article was found in the RSS pass; not proof it doesn't exist.
- **Transcript limitations:** lead archives are ASR transcripts without speaker labels for the RH montage; attribution of individual lines to Buzzard/Ono/Tao/Litt/Brown/Moitra/etc. is inferred from the description's timestamp order and content and should be checked against video frames if quoted verbatim. The Oct 16 and IMO excerpts above are likewise ASR (minor errors like "three blue one and brown", "Dang Luong", "Nishad Dulkhar" = Nishad Deulkar); words in quotes are lightly normalised only where the ASR garbles names.
- **"Yesterday at the conference":** the conference/panel Grant refers to in the RH montage is unidentified (possibly a late-Nov 2026 AI-and-math gathering); not verified.
- **Members-only/Patreon content:** early puzzle solutions, early video views, members posts (`members.3blue1brown.com`) were not accessed. The Dec 10 post links Patreon posts; only public metadata was captured.
- **Podcast audio/RSS/Spotify:** only YouTube metadata verified. Whether the revival also appears on Apple/Spotify under the old feed was not checked. Total episode count may grow after Dec 18.
- **SoME5:** peer review live Aug 25, 2026; winners/results and prize format not yet observed; SoME5 start date not captured. SoME4 "rankings" post date approximate.
- **Unreleased items:** Welch Labs RL collaboration, Mandelbrot-π video and the "absurd project" were still forthcoming as of Dec 22, 2026; a Q&A video announced in the c. Oct 8 community post is the Oct 16 video (resolved via its opening line).
- **TED talk:** none found; search was not exhaustive.
- **TranscriptAPI:** credits exhausted mid-task; paginated TranscriptAPI lists/posts beyond page 1 were not retrieved. The yt-dlp catalogue compensated for videos/shorts/streams and second-channel videos; community posts beyond 10 remain uncaptured (older SoME/podcast announcements may exist). Relative dates on the 10 captured posts are approximate.
- **View/like counts** were captured once on 2026-12-22 ~18:00 UTC and are volatile, especially RH and Dec 16 videos.
- **Wikipedia** is a tertiary source and its "Alpöge's proof" article is a fast-moving breaking-news synthesis (it even carries a requested-move notice dated Dec 16, 2026). Its facts here were cross-checked against the primary alpo.ge PDF link and news headline dates, but the article bodies themselves were not read in full.

---

## Appendix · Quick reference: 2026 uploads (UTC dates)

**Long-form (10):** 01-31 Hairy ball · 02-27 Most beautiful formula (60:23) · 03-22 Logarithm of an image · 06-07 Compression pt 1 · 07-16 Compression pt 2 · 09-18 Last IMO problem · 10-16 Never been a better time · 11-17 Compression pt 3 · 11-22 What if AI solved RH · 12-16 This solution defies* expectations.

**Shorts (main channel, 2026 through Dec 22):** 01-16 ladybug clock · 02-16 ladybug solution · 02-18 lattice bacteria · 03-21 bacteria solution · 03-25 subset sum · 03-27 Escher · 04-16 covering 10 points · 05-21 random ends loops · 06-10 perfect encoding · 06-12 entropy of English · 06-16 random chords · 07-24 64 sugar cubes · 08-18 jumping pegs · 09-18 last IMO (short) · 09-25 phone number · 10-25 sphere intersection · 11-17 encoding encyclopedia on a rod · 11-30 three fruits · 12-08 music of 3b1b · 12-10 unfathomable intricacy · 12-11 16 ants on a circle.

**Second channel `@GrantSanderson` 2026 (20 videos total):** 01-07? (not on this channel; Stanford channel) — on @GrantSanderson: 09-24 HackMIT keynote; 10-27 Strogatz; 11-18 Ellenberg; 12-05 Toby Hendy; 12-18 Kontorovich. (Others predate 2026: 2021 podcasts/SIGGRAPH/Bilibili Q&A, 2023 JPBM & Stanford, 2024 twin primes/TNG/Manim session, 2025 endscreen vlog/guest interviews.)

**Key non-channel 2026 appearances:** 01-07 Stanford Math upload (event 2025-11-11); 04-30 Luba Yudasina; 06-30 Dwarkesh; 09-28 Numberphile Podcast; 10-09 Exa AI Labs; 10-19 IAS upload (event 09-30); 11-17 Freya Holmér.

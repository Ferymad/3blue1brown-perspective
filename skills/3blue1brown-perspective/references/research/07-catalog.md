# 07 · Public-output catalog — research notes, methods, raw counts

**As of:** 2026-12-22 (UTC evening). **Owner:** stream-catalog (task-7). **Deliverable pair:** this file (evidence, full lists, gaps) + `../../catalog.md` (compact reader-facing catalog).

This file maps 3Blue1Brown's public output: YouTube channel and series, videos, podcasts, Substack, website, projects, products, people and collaborators. Every count below is either (a) a total returned by a tool/page, or (b) a count I computed from the enumerated list in `sources/stream7-catalog/`. Nothing is estimated. Where something could not be enumerated it is listed under **Gaps**, not guessed.

---

## 1. Method, provenance and confidence

| Source | What it gave | Where the raw copy lives | Confidence |
|---|---|---|---|
| TranscriptAPI `get_channel_info` (`@3blue1brown`) | Channel title, ID, handle, verified flag, subscriber/video-count text, description, tabs | `channel-info.json` (same as shared `sources/metadata/channel-info-3b1b.md`) | High; provider text |
| TranscriptAPI `list_channel_videos` | First pages only of latest / popular / oldest feeds (30 rows each). Free credits were exhausted mid-pagination; page 2+ calls returned credit errors / empty results. | `channel/videos-latest_p1.json`, `videos-popular_p1.json`, `videos-oldest_p1.json` (later pages are empty/error leftovers — do not use) | High for page-1 ordering; incomplete as pagination |
| Shared metadata already captured before credits ran out | RSS latest 15 videos with descriptions; 26 playlists; 10 community posts; channel info | `sources/metadata/channel-{info,latest,playlists,posts}-3b1b.md` | High; used for descriptions/posts, not modified |
| `yt-dlp` 2025.10.14 (local CLI, no login) | Full channel tabs: 156 Videos, 89 Shorts, 10 Live; 26 playlists; per-video exact `upload_date`, view count, like count, duration for all 255 main-channel items and 25 second-channel items | `yt/video_meta.tsv`, `yt/channel/*.json`, `yt/playlists/*.json`, `yt/second_channel/*` | High for metadata as observed on 2026-12-22; view/like counts are a moving snapshot |
| Official podcast RSS (`anchor.fm/s/636b4820/podcast/rss`) | 9 episodes (5 from 2021, 4 from Oct–Dec 2026), titles, pubDates, durations, descriptions; `lastBuildDate` 2026-12-18 | `podcast/rss-anchor.xml`, `podcast/yt-playlist-podcast.json` | High; authoritative feed |
| Official site `3blue1brown.com` (home, about, extras, talent, sitemap, 8 blog posts) | Channel links, team/contributors, FAQ, podcast links, SoME/puzzle history, 180 lesson URLs, 15 talent subpages, book list | `web/` | High; page text as served 2026-12-22 |
| `some.3b1b.co` | SoME archive; SoME5 peer-review top-5 titles | `web/some_3b1b_co_.html` | High for shown text |
| `momath.org/mindbenders/` | Monthly Mindbenders description, Peter Winkler as puzzle setter, 2026 puzzle/solution months | `web/momath_org_mindbenders_.html` | High |
| Substack | Official RSS 20 posts (Oct 2025–Dec 2026) saved by lead in `sources/substack/`; full 69-post archive JSON captured from Substack archive API by stream3 and re-derived here | `substack_archive_derived.json` (derived: date/title/subtitle/url only) | High for titles/dates; archive capture is secondary provenance |
| GitHub REST API | 3b1b user repos (9), key repo stats, releases for 3b1b/manim and ManimCommunity/manim | `github/` | High at 2026-12-22 |
| Wikipedia API (`3Blue1Brown`) | Background corroboration only (Stanford 2015, Khan Academy, MIT 18.S191, first video, Manim) | `web/wiki-3b1b.txt` | Secondary; used only where marked |

**Date conventions.** Video dates are `upload_date` from yt-dlp, rendered `YYYY-MM-DD` (UTC day; YouTube may show a local-timezone neighbour day). Podcast dates are the RSS `pubDate`; YouTube upload dates can differ by a day or, for episode 1, by a week (noted). Substack dates are the archive `post_date` UTC date.

**Counts that anchor the whole catalog**

- Channel profile text: **"8.85M subscribers"**, **"255 videos"** (as returned 2026-12-22).
- My enumeration explains "255": **156 long-form videos + 89 Shorts + 10 live streams = 255**. There is no residue.
- Long-form range: **2015-03-05 → 2026-12-16**. Shorts range: **2023-12-07 → 2026-12-11**. Live range: **2020-04-17 → 2020-05-22** (all Lockdown math).
- Sum of exact view counts over the 156 long-form videos: **582,360,077**. All 255 items: **813,625,605**. Median long-form views: **2,676,236**. Top 10 long-form videos = **26.9%** of long-form views.
- Long-form uploads by year: 2015: 6 · 2016: 24 · 2017: 28 · 2018: 16 · 2019: 14 · 2020: 11 · 2021: 7 · 2022: 7 · 2023: 11 · 2024: 9 · 2025: 13 · 2026: 10.
- 26 playlists = **22 editorial series/collections + 4 translation playlists**. Playlists overlap heavily (curated collections repackage videos), so playlist counts must not be summed.

---

## 2. Channel snapshot

| Field | Observed value |
|---|---|
| Title / handle / ID | 3Blue1Brown · `@3blue1brown` · `UCYO_jab_esuFRV4b17AJtAw` · verified |
| Subscribers / videos (text) | 8.85M subscribers · 255 videos |
| Channel created / published | 2015-03-03T23:11:55+00:00 (channel RSS) |
| First uploads | `zLzLxVeqdQg` "Euler's Formula Poem" and `F_0yfvm0UoU` "e to the pi i, a nontraditional take (old version)", both dated 2015-03-05 UTC (Wikipedia says first video March 4, 2015 — local-timezone/UTC difference) |
| Tabs exposed | Home, Videos, Shorts, Live, Courses, Playlists, Posts, Store, Search |
| Description (verbatim) | "My name is Grant Sanderson. Videos here cover a variety of topics in math, or adjacent fields like physics and CS, all with an emphasis on visualizing the core ideas. The goal is to use animation to help elucidate and motivate otherwise tricky topics, and for difficult problems to be made simple with changes in perspective. For more information, other projects, FAQs, and inquiries see the website: https://www.3blue1brown.com" |
| Keywords / tags | Mathematics |
| Family-safe | true |

**Links on the official site home/footer (fetched 2026-12-22)**

| Label | URL |
|---|---|
| Website | https://www.3blue1brown.com |
| YouTube | https://www.youtube.com/@3blue1brown |
| Email / newsletter | https://3blue1brown.substack.com (RSS: https://3blue1brown.substack.com/feed) |
| Instagram | https://www.instagram.com/3blue1brown |
| X | https://x.com/3blue1brown |
| BlueSky | https://bsky.app/profile/3blue1brown.com |
| TikTok | https://www.tiktok.com/@3blue1brown |
| Reddit | https://www.reddit.com/r/3blue1brown |
| **2nd channel** | https://www.youtube.com/@grantsanderson ("Grant Sanderson", `UC78Ib99EBhMN3NemVjYm3Ig`) |
| Facebook | https://www.facebook.com/3blue1brown |
| Spotify (footer link) | https://open.spotify.com/show/4MFZ3m3PIfsKBNoVR7yIf2 |
| GitHub | https://github.com/3b1b |
| Bilibili | https://space.bilibili.com/88461692 |
| Patreon / members | https://members.3blue1brown.com (label "Patreon") |
| Store | https://store.dftba.com/collections/3blue1brown |
| Talent | https://www.3blue1brown.com/talent (also linked as https://3b1b.com/talent) |

**Other channels / presences**

- **Second YouTube channel `@grantsanderson`** — 20 videos + 5 Shorts (see §7). It carries the revived 3b1b Podcast, talks/lectures, interviews, and a few Shorts; the old podcast episodes were re-posted there too. No separate "podcast channel" exists. No podcasts tab on the main channel (yt-dlp: "This channel does not have a podcasts tab").
- **Bilibili** (`space.bilibili.com/88461692`) — Chinese translations run by a small volunteer team per the About FAQ.
- No other official English YouTube channel surfaced. The main channel runs localized **dubbed audio tracks** surfaced as translation playlists (see §3), not separate channels. There is no general 3b1b Discord listed on the site; a Discord invite (`discord.gg/WZvZMVsXXR`) appears in SoME posts.
- Podcast distribution: YouTube playlist `PLfx0NKbQXfNBc5n8LOXYRTMzvTofAY8d6`; Apple Podcasts `id1576951213`; Spotify show `74ZzyhJx8NL5OBmv2RWXnB`; PlayerFM; Pocket Casts; RSS `https://anchor.fm/s/636b4820/podcast/rss`.

---

## 3. Series and playlists

The 26 playlists on the channel (22 editorial + 4 translation). Dates are min–max of matched video upload dates; counts are playlist counts as extracted. TranscriptAPI's playlist listing and yt-dlp returned the same 26 playlist IDs (TranscriptAPI left several count fields null); all counts below come from yt-dlp.

| # | Playlist | Count | Span | Type |
|---|---|---|---|---|
| 1 | Essence of linear algebra (`PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab`) | 16 | 2016-08-06 → 2021-05-07 | flagship series |
| 2 | Essence of calculus (`PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr`) | 12 | 2017-04-28 → 2018-05-19 | flagship series |
| 3 | Neural networks (`PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi`) | 10 | 2017-10-05 → 2026-07-16 | series hub (2017 DL ch.1–4 + 2024 ch.5–7 + related) |
| 4 | Differential equations (`PLZHQObOWTQDNPOjrT6KVlfJuKtYTftqH6`) | 8 | 2019-03-31 → 2025-11-05 | series (DE1–DE4, DE6 + 2025 Laplace arc of 3) |
| 5 | Physics (`PLZHQObOWTQDPHLHBuY0nPbAQ_WGEjtzLW`) | 11 | 2017-09-13 → 2025-02-23 | curated collection |
| 6 | Optics puzzles (`PLZHQObOWTQDMKqfyUvG2kTlYt-QQ2x-ui`) | 5 | 2023-09-01 → 2024-10-05 | series |
| 7 | Probabilities of probabilities (`PLZHQObOWTQDOjmo3Y6ADm0ScWAlEXf-fp`) | 2 | 2020-03-15 → 2020-04-12 | mini-series |
| 8 | Why pi? (`PLZHQObOWTQDMVQcT3414TcPMeEYf_VtPM`) | 7 | 2017-05-19 → 2025-03-13 | curated collection |
| 9 | Binary, Hanoi and Sierpinski (`PLZHQObOWTQDMRtm8h9bG9P06WINNoBnCR`) | 2 | 2016-11-25 | mini-series |
| 10 | Space filling curves (`PLZHQObOWTQDO__zBYmoxntqx3yBpuXQBl`) | 2 | 2016-01-17 → 2017-07-21 | mini-series |
| 11 | Brachistochrone (`PLZHQObOWTQDM7GZNAL2pvtP5rZVCeHGgz`) | 2 | 2016-04-01 | mini-series |
| 12 | The block collision puzzle (`PLZHQObOWTQDMalCO_AXOC5GWsuY8bOC_Y`) | 3 | 2019-01-13 → 2025-03-13 | mini-series |
| 13 | Lockdown math (`PLZHQObOWTQDP5CVelJJ1bNDouqrAhVPev`) | 11 | 2020-04-16 → 2020-05-22 | live-course archive |
| 14 | COVID-19 (`PLZHQObOWTQDOcxqQ36Vow3TdTRjkdSvT-`) | 3 | 2020-03-08 → 2020-05-14 | collection |
| 15 | 2026 Monthly Puzzles (`PLesPJv602fwg`) | 13 | 2026-01-16 → 2026-11-30 | shorts series w/ MoMath |
| 16 | Compression is Intelligence (`PLQjjvQ4fxJo8`) | 3 | 2026-06-07 → 2026-11-17 | 2026 miniseries |
| 17 | Central limit theorem (`PLZHQObOWTQDOMxJDswBaLu8xBMKxSTvg8`) | 4 | 2023-03-14 → 2023-07-11 | mini-series |
| 18 | Explainers (`PLZHQObOWTQDN52m7Y21ePrTbvXkPaWVSg`) | 28 | 2016-08-06 → 2025-04-30 | curated "best of" |
| 19 | Puzzles with beautiful solutions (`PLZHQObOWTQDPSKntUcMArGheySM4gL7wS`) | 28 | 2015-06-21 → 2026-09-18 | curated collection |
| 20 | Shorter videos (`PLZHQObOWTQDMV832OM2s0zRjsgphR5UJR`) | 7 | 2015-09-18 → 2019-01-13 | curated collection |
| 21 | Selected lectures on computational thinking for MIT 18.S191 (`PLZHQObOWTQDMp_VZelDYjka8tnXNpXhzJ`) | 4 | n/a (external MIT uploads, not in main-channel metadata) | external lectures |
| 22 | Guest appearances on other channels (`PLZHQObOWTQDMhxE4XbNHLlJ56E2TGBZ0_`) | 16 | n/a (external videos, not in main-channel metadata) | external appearances |
| 23 | Переводы на русский язык | 34 | 2015-08-14 → 2024-11-20 | translation (IDs = main-channel uploads with Russian audio) |
| 24 | Traductions françaises | 51 | 2016-08-06 → 2026-01-31 | translation |
| 25 | Traducciones al Español | 81 | 2016-08-06 → 2026-01-31 | translation |
| 26 | Hindi Audio Translations | 87 | 2016-08-06 → 2026-02-27 | translation |

Translation notes: all entries in the four translation playlists match main-channel video IDs in `yt/video_meta.tsv` (34/34, 51/51, 81/81, 87/87 matched), i.e. these are audio-dub tracks on the same uploads rather than separate-channel uploads. About FAQ (2026-12-22) says dubs exist for "Spanish, French, Hindi, Portuguese, Russian, Japanese, Arabic and Korean" and that they hire independent contractors; subtitles are community-contributed via Ben Eater's Criblate; Chinese versions are on Bilibili by a volunteer team. Only Russian, French, Spanish and Hindi playlists are publicly listed on the channel.

### 3.1 Full ordered listings — editorial playlists

Dates are upload dates; "views" are exact at snapshot; durations m:ss. Titles keep their YouTube wording (pipes escaped).

### Essence of linear algebra — playlist `PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab`, 16 videos

- `fNk_zzaMoSs` — 20160806 — Vectors \| Chapter 1, Essence of linear algebra — 9:51, 13,499,070 views
- `k7RM-ot2NWY` — 20160806 — Linear combinations, span, and basis vectors \| Chapter 2, Essence of linear algebra — 9:59, 7,785,468 views
- `kYB8IZa5AuE` — 20160807 — Linear transformations and matrices \| Chapter 3, Essence of linear algebra — 10:58, 7,498,611 views
- `XkY2DOUCWMU` — 20160808 — Matrix multiplication as composition \| Chapter 4, Essence of linear algebra — 10:03, 4,588,482 views
- `rHLEWRxRGiM` — 20160809 — Three-dimensional linear transformations \| Chapter 5, Essence of linear algebra — 4:46, 2,805,259 views
- `Ip3X9LOh2dk` — 20160810 — The determinant \| Chapter 6, Essence of linear algebra — 10:03, 5,106,441 views
- `uQhTuRlWMxw` — 20160815 — Inverse matrices, column space and null space \| Chapter 7, Essence of linear algebra — 12:08, 4,031,607 views
- `v8VSDg_WQlA` — 20160816 — Nonsquare matrices as transformations between dimensions \| Chapter 8, Essence of linear algebra — 4:27, 2,118,106 views
- `LyGKycYT2v0` — 20160824 — Dot products and duality \| Chapter 9, Essence of linear algebra — 14:11, 3,515,105 views
- `eu6i7WJeinw` — 20160901 — Cross products \| Chapter 10, Essence of linear algebra — 8:53, 2,519,420 views
- `BaM7OCEm3G0` — 20160901 — Cross products in the light of linear transformations \| Chapter 11, Essence of linear algebra — 13:10, 1,651,995 views
- `jBsC34PxzoM` — 20190317 — Cramer's rule, explained geometrically \| Chapter 12, Essence of linear algebra — 12:12, 1,607,868 views
- `P2LTAUO1TdA` — 20160911 — Change of basis \| Chapter 13, Essence of linear algebra — 12:50, 2,648,743 views
- `PFDu9oVAE-g` — 20160915 — Eigenvectors and eigenvalues \| Chapter 14, Essence of linear algebra — 17:15, 6,619,959 views
- `e50Bj7jn9IQ` — 20210507 — A quick trick for computing eigenvalues \| Chapter 15, Essence of linear algebra — 13:12, 1,400,513 views
- `TgKwz5Ikpc8` — 20160924 — Abstract vector spaces \| Chapter 16, Essence of linear algebra — 16:46, 1,871,284 views

### Essence of calculus — playlist `PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr`, 12 videos

- `WUvTyaaNkzM` — 20170428 — The essence of calculus — 17:04, 12,195,420 views
- `9vKqVkMQHKk` — 20170429 — The paradox of the derivative \| Chapter 2, Essence of calculus — 16:50, 4,598,977 views
- `S0_qX4VJhMQ` — 20170430 — Derivative formulas through geometry \| Chapter 3, Essence of calculus — 17:33, 3,673,623 views
- `YG15m2VwSjA` — 20170501 — Visualizing the chain rule and product rule \| Chapter 4, Essence of calculus — 15:56, 2,395,913 views
- `m2MIpDrF7Es` — 20170502 — What's so special about Euler's number e? \| Chapter 5, Essence of calculus — 13:50, 5,360,439 views
- `qb40J4N1fa4` — 20170503 — Implicit differentiation, what's going on here? \| Chapter 6, Essence of calculus — 15:33, 2,379,976 views
- `kfF40MiS7zA` — 20170504 — Limits, L'Hôpital's rule, and epsilon delta definitions \| Chapter 7, Essence of calculus — 18:26, 2,703,729 views
- `rfG8ce4nNh0` — 20170505 — Integration and the fundamental theorem of calculus \| Chapter 8, Essence of calculus — 20:46, 3,257,761 views
- `FnJqaIESC2s` — 20170506 — What does area have to do with slope? \| Chapter 9, Essence of calculus — 12:39, 1,727,047 views
- `BLkz5LGWihw` — 20170507 — Higher order derivatives \| Chapter 10, Essence of calculus — 5:38, 929,005 views
- `3d6DsjIBzJ4` — 20170507 — Taylor series \| Chapter 11, Essence of calculus — 22:19, 5,352,194 views
- `CfW845LNObM` — 20180519 — The other way to visualize derivatives \| Chapter 12, Essence of calculus — 14:26, 3,872,774 views

### Neural networks / Deep Learning — playlist `PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi`, 10 videos

- `aircAruvnKk` — 20171005 — But what is a neural network? \| Deep learning chapter 1 — 18:40, 25,847,456 views
- `IHZwWFHWa-w` — 20171016 — Gradient descent, how neural networks learn \| Deep Learning Chapter 2 — 20:33, 9,951,963 views
- `Ilg3gGewQ5U` — 20171103 — Backpropagation, intuitively \| Deep Learning Chapter 3 — 12:47, 6,577,511 views
- `tIeHLnjs5U8` — 20171103 — Backpropagation calculus \| Deep Learning Chapter 4 — 10:17, 4,099,069 views
- `LPZh9BOjkQs` — 20241120 — Large Language Models explained briefly — 7:58, 9,131,855 views
- `wjZofJX0v4M` — 20240401 — Transformers, the tech behind LLMs \| Deep Learning Chapter 5 — 27:14, 11,983,460 views
- `eMlx5fFNoYc` — 20240407 — Attention in transformers, step-by-step \| Deep Learning Chapter 6 — 26:09, 5,138,775 views
- `9-Jl0dxWQs8` — 20240831 — How might LLMs store facts \| Deep Learning Chapter 7 — 22:42, 2,417,426 views
- `GlYgs6v2YfU` — 20260716 — Cross-entropy: Compression ratios as loss functions \| Compression is Intelligence, part 2 — 33:51, 1,039,502 views
- `iv-5mZ_9CPY` — 20250725 — But how do AI images and videos actually work? \| Guest video by Welch Labs — 37:20, 2,347,541 views

### Differential equations — playlist `PLZHQObOWTQDNPOjrT6KVlfJuKtYTftqH6`, 8 videos

- `p_di4Zn4wz4` — 20190331 — Differential equations, a tourist's guide \| DE1 — 27:16, 6,423,119 views
- `ly4S0oi3Yz8` — 20190421 — But what is a partial differential equation?  \| DE2 — 17:38, 3,384,649 views
- `ToIXSwZ1pJU` — 20190616 — Solving the heat equation \| DE3 — 14:12, 1,738,685 views
- `r6sGWTCMz2k` — 20190630 — But what is a Fourier series?  From heat flow to drawing with circles \| DE4 — 24:47, 19,107,874 views
- `-j8PzkZ70Lg` — 20251005 — The Physics of Euler's Formula \| Laplace Transform Prelude — 27:49, 1,343,829 views
- `j0wJBEZdwLs` — 20251012 — But what is a Laplace Transform? — 34:40, 2,328,840 views
- `FE-hM1kRK4Y` — 20251105 — Why Laplace transforms are so useful — 23:05, 920,197 views
- `O85OWBJ2ayo` — 20210401 — How (and why) to raise e to the power of a matrix \| DE6 — 27:07, 3,738,185 views

### Physics — playlist `PLZHQObOWTQDPHLHBuY0nPbAQ_WGEjtzLW`, 11 videos

- `EmKQsSDlaa4` — 20241005 — How are holograms possible? — 46:23, 7,252,287 views
- `QCX62YJCmGk` — 20230901 — This tests your understanding of light \| The barber pole effect — 9:57, 1,438,166 views
- `aXRTczANuIs` — 20230901 — How wiggling charges give rise to light — 21:33, 1,927,618 views
- `KTzGBJPuJwM` — 20231130 — But why would light "slow down"? \| Visualizing Feynman's lecture on the refractive index — 28:33, 2,918,676 views
- `Cz4Q4QOuoo8` — 20231203 — Answering viewer questions about refraction — 13:24, 1,118,180 views
- `YdOXS_9_P4U` — 20250208 — Terence Tao on the cosmic distance ladder — 28:33, 6,753,025 views
- `hFMaT9oRbs4` — 20250223 — Terence Tao continuing history’s cleverest cosmological measurements — 25:35, 1,781,500 views
- `MzRCDLre1b4` — 20170913 — Some light quantum mechanics (with minutephysics) — 22:21, 2,228,812 views
- `MBnnXbOM5S4` — 20180225 — The more general uncertainty principle, regarding Fourier transforms — 18:06, 2,367,082 views
- `xdIjYBtnvZU` — n/a — Feynman's Lost Lecture (ft. 3Blue1Brown) — n/a, n/a views
- `_UoTTq651dE` — 20181107 — Why 5/3 is a fundamental constant for turbulence — 11:27, 803,109 views

### Optics puzzles — playlist `PLZHQObOWTQDMKqfyUvG2kTlYt-QQ2x-ui`, 5 videos

- `QCX62YJCmGk` — 20230901 — This tests your understanding of light \| The barber pole effect — 9:57, 1,438,166 views
- `aXRTczANuIs` — 20230901 — How wiggling charges give rise to light — 21:33, 1,927,618 views
- `KTzGBJPuJwM` — 20231130 — But why would light "slow down"? \| Visualizing Feynman's lecture on the refractive index — 28:33, 2,918,676 views
- `Cz4Q4QOuoo8` — 20231203 — Answering viewer questions about refraction — 13:24, 1,118,180 views
- `EmKQsSDlaa4` — 20241005 — How are holograms possible? — 46:23, 7,252,287 views

### Probabilities of probabilities — playlist `PLZHQObOWTQDOjmo3Y6ADm0ScWAlEXf-fp`, 2 videos

- `8idr1WZ1A7Q` — 20200315 — Binomial distributions \| Probabilities of probabilities, part 1 — 12:34, 2,722,937 views
- `ZA4JkHKZM50` — 20200412 — Why “probability of 0” does not mean “impossible” \| Probabilities of probabilities, part 2 — 10:00, 3,372,236 views

### Why pi? — playlist `PLZHQObOWTQDMVQcT3414TcPMeEYf_VtPM`, 7 videos

- `6dTyOl1fmDo` — 20250313 — Why colliding blocks compute pi — 26:07, 6,753,916 views
- `d-o3eB9sfls` — 20180302 — Why is pi here?  And why is it squared?  A geometric answer to the Basel problem — 17:08, 7,509,356 views
- `NaL_Cb42WyY` — 20170519 — Pi hiding in prime regularities — 29:43, 2,858,065 views
- `HEfHFsfGXjs` — 20190113 — The most unexpected answer to a counting puzzle — 5:12, 14,399,077 views
- `brU5yLm9DZM` — 20190203 — How colliding blocks act like a beam of light...to compute pi. — 14:40, 1,388,479 views
- `bcPTiiiYDs8` — 20180314 — How pi was almost 6.283185... — 5:53, 1,943,660 views
- `8GPy_UMV-08` — 20180420 — The Wallis product for pi, proved geometrically — 25:26, 924,664 views

### Binary, Hanoi and Sierpinski — playlist `PLZHQObOWTQDMRtm8h9bG9P06WINNoBnCR`, 2 videos

- `2SUvWfNJSsM` — 20161125 — Binary, Hanoi and Sierpinski, part 1 — 13:58, 789,911 views
- `bdMfjfT0lKk` — 20161125 — Binary, Hanoi, and Sierpinski, part 2 — 13:40, 329,328 views

### Space filling curves — playlist `PLZHQObOWTQDO__zBYmoxntqx3yBpuXQBl`, 2 videos

- `RU0wScIj36o` — 20160117 — Fractal charm: Space filling curves — 2:33, 2,100,183 views
- `3s7h2MHQtxc` — 20170721 — Hilbert's Curve: Is infinite math useful? — 18:18, 2,439,443 views

### Brachistochrone — playlist `PLZHQObOWTQDM7GZNAL2pvtP5rZVCeHGgz`, 2 videos

- `Cld0p3a43fU` — 20160401 — The Brachistochrone, with Steven Strogatz — 16:01, 1,444,214 views
- `Iq1a_KJTWJ8` — 20160401 — Snell's law proof using springs — 3:57, 226,561 views

### The block collision puzzle — playlist `PLZHQObOWTQDMalCO_AXOC5GWsuY8bOC_Y`, 3 videos

- `HEfHFsfGXjs` — 20190113 — The most unexpected answer to a counting puzzle — 5:12, 14,399,077 views
- `6dTyOl1fmDo` — 20250313 — Why colliding blocks compute pi — 26:07, 6,753,916 views
- `brU5yLm9DZM` — 20190203 — How colliding blocks act like a beam of light...to compute pi. — 14:40, 1,388,479 views

### Lockdown math — playlist `PLZHQObOWTQDP5CVelJJ1bNDouqrAhVPev`, 11 videos

- `ppWPuXsnf1Q` — 20200416 — Lockdown math announcement — 2:13, 1,020,145 views
- `MHXO86wKeDY` — 20200417 — The simpler quadratic formula \| Ep. 1 Lockdown live math — 52:11, 1,487,851 views
- `yBw67Fb31Cs` — 20200421 — Trigonometry fundamentals \| Ep. 2 Lockdown live math — 73:17, 2,047,122 views
- `5PcpBw5Hbwo` — 20200424 — Complex number fundamentals \| Ep. 3 Lockdown live math — 82:10, 2,198,595 views
- `ZxYOEwM6Wbk` — 20200428 — What is Euler's formula actually saying? \| Ep. 4 Lockdown live math — 51:16, 1,717,596 views
- `IAEASE5GjdI` — 20200501 — Imaginary interest rates \| Ep. 5 Lockdown live math — 63:07, 965,120 views
- `cEvgcoyZvB4` — 20200505 — Logarithm Fundamentals \| Ep. 6 Lockdown live math — 94:22, 1,198,370 views
- `4PDoT7jtxmw` — 20200508 — What makes the natural log "natural"? \| Ep. 7 Lockdown live math — 74:54, 1,733,630 views
- `elQVZLLiod4` — 20200512 — The power tower puzzle \| Ep. 8 Lockdown live math — 53:50, 941,161 views
- `pq9LcwC7CoY` — 20200515 — Intuition for i to the power i \| Ep. 9 Lockdown live math — 73:38, 596,009 views
- `QvuQH4_05LI` — 20200522 — Tips to be a better problem solver [Last live lecture] \| Ep. 10 Lockdown live math — 68:19, 1,477,667 views

### COVID-19 — playlist `PLZHQObOWTQDOcxqQ36Vow3TdTRjkdSvT-`, 3 videos

- `Kas0tIxDvrg` — 20200308 — Exponential growth and epidemics — 8:56, 6,070,134 views
- `gxAaO2rsdIs` — 20200327 — Simulating an epidemic — 23:12, 5,231,512 views
- `D__UaR5MQao` — 20200514 — The DP-3T algorithm for contact tracing (with Nicky Case) — 4:24, 364,797 views

### 2026 Monthly Puzzles — playlist `PLesPJv602fwg`, 13 videos

- `t3jZ2xGOvYg` — 20260116 — The ladybug clock puzzle — 1:00, 763,037 views
- `7gG91SZwBoE` — 20260216 — Solution to the ladybug clock puzzle — 2:33, 1,075,538 views
- `d0ai33oqqDE` — 20260218 — The lattice bacteria puzzle — 1:02, 844,158 views
- `Qoes9bTJtn0` — 20260321 — Bacteria Grid Puzzle Solution — 3:00, 1,201,178 views
- `4h5BEALuh44` — 20260325 — The subset sum puzzle — 0:48, 438,733 views
- `QLu_ZsRc_G0` — 20260416 — Covering 10 points, a surprisingly tricky puzzle. — 0:38, 842,554 views
- `ZHXt0-_gSj4` — 20260521 — Tie random ends: How many loops? — 1:22, 542,596 views
- `wGffBCfrAsE` — 20260616 — 100 random chords, how many intersections? — 1:10, 627,136 views
- `6XPlmCDNLNc` — 20260724 — The 64 sugar cubes puzzle — 0:55, 360,422 views
- `rYyJm1tD3d0` — 20260818 — The jumping pegs puzzle — 0:52, 592,499 views
- `ausLKMojXaY` — 20260925 — The Phone Number puzzle — 0:44, 799,336 views
- `V_uq3v6xK-4` — 20261025 — The Sphere Intersection Puzzle — 0:46, 386,060 views
- `jDa0PE8k-5o` — 20261130 — The three fruits puzzle — 0:59, 296,334 views

### Compression is Intelligence — playlist `PLQjjvQ4fxJo8`, 3 videos

- `l6DKRf-fAAM` — 20260607 — How to invent entropy \| Compression is Intelligence, part 1 — 31:23, 1,907,100 views
- `GlYgs6v2YfU` — 20260716 — Cross-entropy: Compression ratios as loss functions \| Compression is Intelligence, part 2 — 33:51, 1,039,502 views
- `qbsb9DpdZ6s` — 20261117 — This algorithm changed how I think about compression \| Compression is Intelligence, part 3 — 37:25, 2,112,057 views

### Central limit theorem — playlist `PLZHQObOWTQDOMxJDswBaLu8xBMKxSTvg8`, 4 videos

- `zeJD6dqJ5lo` — 20230314 — But what is the Central Limit Theorem? — 31:14, 4,710,782 views
- `cy8r7WSuT1I` — 20230402 — Why π is in the normal distribution (beyond integral tricks) — 24:45, 2,252,683 views
- `IaSGqQa5O-M` — 20230627 — Convolutions \| Why X+Y in probability is a beautiful mess — 27:25, 1,049,983 views
- `d_qvLDhkg00` — 20230711 — A pretty reason why Gaussian + Gaussian = Gaussian — 13:15, 986,792 views

### Explainers — playlist `PLZHQObOWTQDN52m7Y21ePrTbvXkPaWVSg`, 28 videos

- `aircAruvnKk` — 20171005 — But what is a neural network? \| Deep learning chapter 1 — 18:40, 25,847,456 views
- `WUvTyaaNkzM` — 20170428 — The essence of calculus — 17:04, 12,195,420 views
- `EmKQsSDlaa4` — 20241005 — How are holograms possible? — 46:23, 7,252,287 views
- `r6sGWTCMz2k` — 20190630 — But what is a Fourier series?  From heat flow to drawing with circles \| DE4 — 24:47, 19,107,874 views
- `RQWpF2Gb-gU` — 20250430 — But what is quantum computing?  (Grover's Algorithm) — 36:54, 4,557,539 views
- `spUNpyF58BY` — 20180126 — But what is the Fourier Transform?  A visual introduction. — 19:41, 12,816,350 views
- `zeJD6dqJ5lo` — 20230314 — But what is the Central Limit Theorem? — 31:14, 4,710,782 views
- `wjZofJX0v4M` — 20240401 — Transformers, the tech behind LLMs \| Deep Learning Chapter 5 — 27:14, 11,983,460 views
- `KTzGBJPuJwM` — 20231130 — But why would light "slow down"? \| Visualizing Feynman's lecture on the refractive index — 28:33, 2,918,676 views
- `v0YEaeIClKY` — 20190707 — e^(iπ) in 3.14 minutes, using dynamics \| DE5 — 4:08, 3,454,674 views
- `-RdOwhmqP5s` — 20211012 — Newton’s fractal (which Newton knew nothing about) — 26:05, 3,223,500 views
- `KuXjwB4LzSA` — 20221118 — But what is a convolution? — 23:01, 3,883,623 views
- `bBC-nXj3Ng4` — 20170707 — But how does bitcoin actually work? — 25:15, 18,201,267 views
- `sD0NjbwqlYw` — 20161209 — But what is the Riemann hypothesis? Visualizing the zeta function — 20:28, 6,452,450 views
- `mH0oCDa74tE` — 20200819 — Group theory, abstraction, and the 196,883-dimensional monster — 21:57, 3,900,316 views
- `MzRCDLre1b4` — 20170913 — Some light quantum mechanics (with minutephysics) — 22:21, 2,228,812 views
- `MBnnXbOM5S4` — 20180225 — The more general uncertainty principle, regarding Fourier transforms — 18:06, 2,367,082 views
- `gB9n2gHsHN4` — 20170127 — Fractals are typically not self-similar — 19:55, 4,592,026 views
- `rB83DpBJQsE` — 20180621 — Divergence and curl:  The language of Maxwell's equations, fluid flow, and more — 15:42, 5,429,321 views
- `p_di4Zn4wz4` — 20190331 — Differential equations, a tourist's guide \| DE1 — 27:16, 6,423,119 views
- `O85OWBJ2ayo` — 20210401 — How (and why) to raise e to the power of a matrix \| DE6 — 27:07, 3,738,185 views
- `fNk_zzaMoSs` — 20160806 — Vectors \| Chapter 1, Essence of linear algebra — 9:51, 13,499,070 views
- `X8jsijhllIA` — 20200904 — But what are Hamming codes? The origin of error correction — 20:05, 3,097,951 views
- `mvmuCPvRoWQ` — 20170303 — Euler's formula with introductory group theory — 24:28, 2,794,367 views
- `HZGCoVF3YvM` — 20191222 — Bayes theorem, the geometry of changing beliefs — 15:11, 6,099,824 views
- `d4EgbgTm0Bg` — 20180906 — Visualizing the 4d numbers Quaternions — 31:50, 5,658,334 views
- `3s7h2MHQtxc` — 20170721 — Hilbert's Curve: Is infinite math useful? — 18:18, 2,439,443 views
- `b3NxrZOu_CE` — 20200904 — Hamming codes part 2: The one-line implementation — 16:50, 963,086 views

### Puzzles with beautiful solutions — playlist `PLZHQObOWTQDPSKntUcMArGheySM4gL7wS`, 28 videos

- `IQqtsm-bBRU` — 20241224 — This open problem taught me what topology is — 27:25, 2,717,821 views
- `6dTyOl1fmDo` — 20250313 — Why colliding blocks compute pi — 26:07, 6,753,916 views
- `OkmNXy7er84` — 20171208 — The hardest problem on the hardest test — 11:15, 16,528,664 views
- `Nbwv5wHQoj0` — 20260918 — The last IMO problem AI could not solve — 51:55, 3,243,083 views
- `d-o3eB9sfls` — 20180302 — Why is pi here?  And why is it squared?  A geometric answer to the Basel problem — 17:08, 7,509,356 views
- `bOXCLR3Wric` — 20220523 — Olympiad level counting  (Generating functions) — 34:35, 2,455,586 views
- `M64HUIJFTZM` — 20190804 — The unexpectedly hard windmill question (2011 IMO, P2) — 16:02, 5,917,575 views
- `GNcFjFmqEc8` — 20181202 — But why is a sphere's surface area four times its shadow? — 15:50, 8,865,826 views
- `piJkuavhV50` — 20241108 — Solving problems by adding a dimension — 29:42, 1,800,460 views
- `YtkIWDE36qU` — 20230702 — This pattern breaks, but for a good reason \| Moser's circle problem — 16:13, 2,896,860 views
- `ltLUadnCyi0` — 20211220 — A tale of two problem solvers \| Average cube shadow area — 40:05, 3,574,314 views
- `EK32jo7i5LQ` — 20191008 — Why do prime numbers make these spirals? \| Dirichlet’s theorem and pi approximations — 22:20, 7,722,713 views
- `VYQVlVoWoPY` — 20220703 — How to lie using visual proofs — 18:48, 4,309,907 views
- `pQa_tWZmlGs` — 20180801 — Why slicing a cone gives an ellipse (beautiful proof) — 12:51, 2,388,302 views
- `mvmuCPvRoWQ` — 20170303 — Euler's formula with introductory group theory — 24:28, 2,794,367 views
- `QJYmyhnaaek` — 20170526 — All possible pythagorean triples, visualized — 14:53, 4,052,157 views
- `cy8r7WSuT1I` — 20230402 — Why π is in the normal distribution (beyond integral tricks) — 24:45, 2,252,683 views
- `CfW845LNObM` — 20180519 — The other way to visualize derivatives \| Chapter 12, Essence of calculus — 14:26, 3,872,774 views
- `yuVqxCSsE7c` — 20181118 — Using topology for discrete problems \| The Borsuk-Ulam theorem and stolen necklaces — 19:21, 977,283 views
- `NaL_Cb42WyY` — 20170519 — Pi hiding in prime regularities — 29:43, 2,858,065 views
- `zwAD6dRSVyI` — 20170811 — Thinking outside the 10-dimensional box — 25:13, 3,162,050 views
- `Cld0p3a43fU` — 20160401 — The Brachistochrone, with Steven Strogatz — 16:01, 1,444,214 views
- `wTJI_WuZSwE` — 20200705 — The impossible chessboard puzzle — 18:42, 2,158,541 views
- `brU5yLm9DZM` — 20190203 — How colliding blocks act like a beam of light...to compute pi. — 14:40, 1,388,479 views
- `2SUvWfNJSsM` — 20161125 — Binary, Hanoi and Sierpinski, part 1 — 13:58, 789,911 views
- `bdMfjfT0lKk` — 20161125 — Binary, Hanoi, and Sierpinski, part 2 — 13:40, 329,328 views
- `cyW5z-M2yzw` — 20151004 — Music And Measure Theory — 13:13, 1,687,037 views
- `-9OUyo8NFZg` — 20150621 — Euler's Formula and Graph Duality — 7:27, 537,013 views

### Shorter videos — playlist `PLZHQObOWTQDMV832OM2s0zRjsgphR5UJR`, 7 videos

- `HEfHFsfGXjs` — 20190113 — The most unexpected answer to a counting puzzle — 5:12, 14,399,077 views
- `S9JGmA5_unY` — 20170708 — How secure is 256 bit security? — 5:06, 3,682,987 views
- `bcPTiiiYDs8` — 20180314 — How pi was almost 6.283185... — 5:53, 1,943,660 views
- `sULa9Lc4pck` — 20160626 — Triangle of Power — 7:42, 815,347 views
- `IxNb1WG_Ido` — 20170106 — Tattoos on Math — 6:57, 766,038 views
- `RU0wScIj36o` — 20160117 — Fractal charm: Space filling curves — 2:33, 2,100,183 views
- `1SMmc9gQmHQ` — 20150918 — How to count to 1000 on two hands — 2:34, 457,809 views


### 3.2 The four translation playlists — counts only (not enumerated here)

| Playlist | ID | Count |
|---|---|---|
| Переводы на русский язык | `PLZHQObOWTQDM4E-dwvbnQTiyKDO-y9T2t` | 34 |
| Traductions françaises | `PLZHQObOWTQDNYUN7N_DSrqPELmuAjp-xx` | 51 |
| Traducciones al Español | `PLZHQObOWTQDM4HpiIzNVFtvy9BZQd8fH9` | 81 |
| Hindi Audio Translations | `PLZHQObOWTQDNwUA5K8jpc5GSl335bX2vD` | 87 |

Raw entries (IDs, titles, durations) for all four are in `yt/playlists/<id>.json` if a later stream needs a per-language mapping.

### 3.3 External-playlist entries (no channel metadata fetched)

One **Physics** playlist entry is also outside the main-channel upload metadata: `xdIjYBtnvZU` "Feynman's Lost Lecture (ft. 3Blue1Brown)" has no upload date/views in `yt/video_meta.tsv` and appears in §3.1 with `n/a`; it is an external/other-channel upload. Everything else in the 17 editorial series above joins cleanly to main-channel metadata.

**Selected lectures on computational thinking for MIT 18.S191** (`PLZHQObOWTQDMp_VZelDYjka8tnXNpXhzJ`, 4): `8rrHTtUzyZA` "Convolutions in Image Processing | Week 1, lecture 6 | MIT 18.S191 Fall 2020"; `rpB6zQNsbQU` "Seam Carving | Week 2, lecture 7 | 18.S191 MIT Fall 2020"; `a3V0BJLIo_c` "The diffusion equation | Week 12 | MIT 18.S191 Fall 2020 | Grant Sanderson"; `g8RkArhtCc4` "What is a Discrete Fourier Transform? | Week 14 | MIT 18.S191 Fall 2020 | Grant Sanderson".

**Guest appearances on other channels** (`PLZHQObOWTQDMhxE4XbNHLlJ56E2TGBZ0_`, 16): `s_L-fp8gDzY` What Makes People Engage With Math | TEDxBerkeley · `6_yU9eJ0NxA` Darts in Higher Dimensions (with 3blue1brown) – Numberphile · `mZBwsm6B280` Bertrand's Paradox (with 3blue1brown) – Numberphile · `U_lKUK2MCsg` Grant Sanderson: 3Blue1Brown and the Beauty of Mathematics | Lex Fridman Podcast #64 · `as7Gkm7Y7h4` The almost impossible chessboard puzzle · `8rrHTtUzyZA` Convolutions in Image Processing | MIT 18.S191 · `zcqZHYo7ONs` Bell's Theorem: The Quantum Venn Diagram Paradox · `A0RH93XvSyU` The Hope Diamond (with 3blue1brown) – Numberphile Podcast · `YBnBAzrWeF0` The 1890 US Census and the history of punchcard computing [feat. Grant of 3blue1brown fame] · `uBEL3YVzMwk` Robot Piano Catches Fire Playing Rush E · `N7d_RWyOv20` How to Make a SQUARE Vortex Ring! ft. 3blue1brown · `GYmq-XLooLc` An Eye for Mathematics (feat. 3Blue1Brown) – Objectivity 222 · `9hPIobthvHg` Dominoes – HARDCORE Mode – Smarter Every Day 182 · `hKD-lBrZ_Gg` The case against Net Neutrality? · `PktP8Kfomcg` 🖥️ 3Blue1Brown vs AI TURING TEST! · `dnZ3xlif9VA` Power Tower with @3Blue1Brown. (Dates/views not fetched; external uploads.)

---

## 4. Landmark and popular videos

**Rank source:** TranscriptAPI `list_channel_videos(sort=popular)` page 1, 30 rows, retrieved 2026-12-22 before credits ran out. Rank is YouTube's returned order; dates/views/likes are joined from exact per-video extraction the same day. Top 25 shown; ranks 26–30 are in `channel/videos-popular_p1.json`.

| # | Title | ID | Date | Views (2026-12-22) |
|---|---|---|---|---|
| 1 | But what is a neural network? \| Deep learning chapter 1 | `aircAruvnKk` | 2017-10-05 | 25,847,456 |
| 2 | But what is a Fourier series?  From heat flow to drawing with circles \| DE4 | `r6sGWTCMz2k` | 2019-06-30 | 19,107,874 |
| 3 | But how does bitcoin actually work? | `bBC-nXj3Ng4` | 2017-07-07 | 18,201,267 |
| 4 | The hardest problem on the hardest test | `OkmNXy7er84` | 2017-12-08 | 16,528,664 |
| 5 | The most unexpected answer to a counting puzzle | `HEfHFsfGXjs` | 2019-01-13 | 14,399,077 |
| 6 | Vectors \| Chapter 1, Essence of linear algebra | `fNk_zzaMoSs` | 2016-08-06 | 13,499,070 |
| 7 | But what is the Fourier Transform?  A visual introduction. | `spUNpyF58BY` | 2018-01-26 | 12,816,350 |
| 8 | The essence of calculus | `WUvTyaaNkzM` | 2017-04-28 | 12,195,420 |
| 9 | Transformers, the tech behind LLMs \| Deep Learning Chapter 5 | `wjZofJX0v4M` | 2024-04-01 | 11,983,460 |
| 10 | Solving Wordle using information theory | `v68zYyaEmEA` | 2022-02-06 | 11,867,833 |
| 11 | Gradient descent, how neural networks learn \| Deep Learning Chapter 2 | `IHZwWFHWa-w` | 2017-10-16 | 9,951,963 |
| 12 | Large Language Models explained briefly | `LPZh9BOjkQs` | 2024-11-20 | 9,131,855 |
| 13 | But why is a sphere's surface area four times its shadow? | `GNcFjFmqEc8` | 2018-12-02 | 8,865,826 |
| 14 | Linear combinations, span, and basis vectors \| Chapter 2, Essence of linear algebra | `k7RM-ot2NWY` | 2016-08-06 | 7,785,468 |
| 15 | Why do prime numbers make these spirals? \| Dirichlet’s theorem and pi approximations | `EK32jo7i5LQ` | 2019-10-08 | 7,722,713 |
| 16 | Why is pi here?  And why is it squared?  A geometric answer to the Basel problem | `d-o3eB9sfls` | 2018-03-02 | 7,509,356 |
| 17 | Linear transformations and matrices \| Chapter 3, Essence of linear algebra | `kYB8IZa5AuE` | 2016-08-07 | 7,498,611 |
| 18 | How are holograms possible? | `EmKQsSDlaa4` | 2024-10-05 | 7,252,287 |
| 19 | Why colliding blocks compute pi | `6dTyOl1fmDo` | 2025-03-13 | 6,753,916 |
| 20 | Terence Tao on the cosmic distance ladder | `YdOXS_9_P4U` | 2025-02-08 | 6,753,025 |
| 21 | Oh, wait, actually the best Wordle opener is not “crane”… | `fRed0Xmc2Wg` | 2022-02-13 | 6,714,078 |
| 22 | Eigenvectors and eigenvalues \| Chapter 14, Essence of linear algebra | `PFDu9oVAE-g` | 2016-09-15 | 6,619,959 |
| 23 | Backpropagation, intuitively \| Deep Learning Chapter 3 | `Ilg3gGewQ5U` | 2017-11-03 | 6,577,511 |
| 24 | But what is the Riemann hypothesis? Visualizing the zeta function | `sD0NjbwqlYw` | 2016-12-09 | 6,452,450 |
| 25 | Differential equations, a tourist's guide \| DE1 | `p_di4Zn4wz4` | 2019-03-31 | 6,423,119 |

Top-25 composition: 18 of 25 were published 2016–2019 (2016: 4 · 2017: 7 · 2018: 3 · 2019: 4; 2022: 2 · 2024: 3 · 2025: 2); the most-viewed is still **"But what is a neural network?"** (`aircAruvnKk`, 25.85M). Newer entries in the top 25: Transformers ch.5 (2024, #9), LLMs explained briefly (2024, #12), Holograms (2024, #18), colliding blocks π (2025, #19), Terence Tao cosmic distance ladder (2025, #20).

**Earliest 12 long-form uploads** (by `upload_date`):
| Date | ID | Title | Views |
|---|---|---|---|
| 2015-03-05 | `zLzLxVeqdQg` | Euler's Formula Poem | 186,334 |
| 2015-03-05 | `F_0yfvm0UoU` | e to the pi i, a nontraditional take (old version) | 2,777,349 |
| 2015-06-21 | `-9OUyo8NFZg` | Euler's Formula and Graph Duality | 537,013 |
| 2015-08-14 | `XFDM1ip5HdU` | What does it feel like to invent math? | 4,664,636 |
| 2015-09-18 | `1SMmc9gQmHQ` | How to count to 1000 on two hands | 457,809 |
| 2015-10-04 | `cyW5z-M2yzw` | Music And Measure Theory | 1,687,037 |
| 2016-01-17 | `RU0wScIj36o` | Fractal charm: Space filling curves | 2,100,183 |
| 2016-04-01 | `Iq1a_KJTWJ8` | Snell's law proof using springs | 226,561 |
| 2016-04-01 | `Cld0p3a43fU` | The Brachistochrone, with Steven Strogatz | 1,444,214 |
| 2016-06-26 | `sULa9Lc4pck` | Triangle of Power | 815,347 |
| 2016-08-05 | `kjBOesZCoqc` | Essence of linear algebra preview | 2,793,171 |
| 2016-08-06 | `k7RM-ot2NWY` | Linear combinations, span, and basis vectors \| Chapter 2, Essence of linear algebra | 7,785,468 |

(The first two items are both dated 2015-03-05; "Euler's Formula Poem" is 1:04 and "e to the pi i, a nontraditional take (old version)" 6:14. The modern remake `F_0yfvm0UoU` is flagged "old version" in its own title. `-9OUyo8NFZg` "Euler's Formula and Graph Duality" 2015-06-21; `XFDM1ip5HdU` "What does it feel like to invent math?" 2015-08-14; `1SMmc9gQmHQ` "How to count to 1000 on two hands" 2015-09-18; `cyW5z-M2yzw` "Music And Measure Theory" 2015-10-04.)

---

## 5. Recent long-form uploads (25 most recent; 10 in 2026, 13 in 2025, 2 late-2024 boundary)

"Description" is a concise content note compiled from the official YouTube RSS description first lines and/or the matching Substack post subtitle — not necessarily the verbatim full YouTube description. Verbatim descriptions exist for the latest 15 in `sources/metadata/channel-latest-3b1b.md`.

| # | Date | Title | ID | Views | Content note |
|---|---|---|---|---|---|
| 1 | 2026-12-16 | [This solution defies* expectations](https://youtu.be/j2OwxOGwadU) | `j2OwxOGwadU` | 1,105,996 | Linearity of expectations; random vs deterministic puzzle. RSS: "Did I say defies? I meant 'makes clever use of'." |
| 2 | 2026-11-22 | [We've been asking: “What if AI solved the Riemann Hypothesis?”](https://youtu.be/zqzk43bSdDI) | `zqzk43bSdDI` | 4,085,529 | Interviews on AI in math; RSS first line "Hypothetical no more"; announcement by Levent Alpöge linked |
| 3 | 2026-11-17 | [This algorithm changed how I think about compression \| Compression is Intelligence, part 3](https://youtu.be/qbsb9DpdZ6s) | `qbsb9DpdZ6s` | 2,112,057 | Compression is Intelligence, part 3 — arithmetic codes and what they reflect about compression & intelligence |
| 4 | 2026-10-16 | [There's never been a better time to go into math](https://youtu.be/LKrwhjOI8Nc) | `LKrwhjOI8Nc` | 3,014,863 | "Sharing a few thoughts on the future of math"; Substack subtitle "Reflections on the AI in math situation" |
| 5 | 2026-09-18 | [The last IMO problem AI could not solve](https://youtu.be/Nbwv5wHQoj0) | `Nbwv5wHQoj0` | 3,243,083 | Problem 6, 2025 IMO; a beautiful puzzle that eluded AI; with PólyaMath; career-fair link in description |
| 6 | 2026-07-16 | [Cross-entropy: Compression ratios as loss functions \| Compression is Intelligence, part 2](https://youtu.be/GlYgs6v2YfU) | `GlYgs6v2YfU` | 1,039,502 | Compression is Intelligence, part 2 — cross-entropy / compression ratios as loss functions |
| 7 | 2026-06-07 | [How to invent entropy \| Compression is Intelligence, part 1](https://youtu.be/l6DKRf-fAAM) | `l6DKRf-fAAM` | 1,907,100 | Compression is Intelligence, part 1 — inventing entropy |
| 8 | 2026-03-22 | [How (and why) to take a logarithm of an image](https://youtu.be/ldxFjLJ3rVY) | `ldxFjLJ3rVY` | 2,446,497 | How (and why) to take a logarithm of an image; Escher/Print Gallery and complex analysis |
| 9 | 2026-02-27 | [The most beautiful formula not enough people understand](https://youtu.be/fsLh-NYhOoU) | `fsLh-NYhOoU` | 1,760,739 | "The most underappreciated formula" — spheres in higher dimensions |
| 10 | 2026-01-31 | [Why you can't comb a hairy ball, and why we care](https://youtu.be/BHdbsHFs2P0) | `BHdbsHFs2P0` | 3,742,998 | Hairy ball theorem and why we care — topology applications |
| 11 | 2025-11-05 | [Why Laplace transforms are so useful](https://youtu.be/FE-hM1kRK4Y) | `FE-hM1kRK4Y` | 920,197 | Laplace transforms for forced oscillators |
| 12 | 2025-10-12 | [But what is a Laplace Transform?](https://youtu.be/j0wJBEZdwLs) | `j0wJBEZdwLs` | 2,328,840 | Laplace transform visual introduction |
| 13 | 2025-10-05 | [The Physics of Euler's Formula \| Laplace Transform Prelude](https://youtu.be/-j8PzkZ70Lg) | `-j8PzkZ70Lg` | 1,343,829 | Laplace Transform Prelude — physics of Euler's formula / complex exponents |
| 14 | 2025-09-18 | [What was Euclid really doing? \| Guest video by Ben Syversen](https://youtu.be/M-MgQC6z3VU) | `M-MgQC6z3VU` | 847,021 | Guest video by Ben Syversen; Substack post "Why Ruler and Compass?" (fifth and final guest video) |
| 15 | 2025-09-07 | [Exploration & Epiphany \| Guest video by Paul Dancstep](https://youtu.be/_BrFKp-U8GI) | `_BrFKp-U8GI` | 524,919 | Guest video by Paul Dancstep — Sol LeWitt's incomplete open cubes and group theory |
| 16 | 2025-08-28 | [Simulating and understanding phase change \| Guest video by Vilas Winstein](https://youtu.be/itRV2jEtV8Q) | `itRV2jEtV8Q` | 489,672 | Guest video by Vilas Winstein — simulating/understanding phase change |
| 17 | 2025-08-17 | [The AI that solved IMO Geometry Problems \| Guest video by @Aleph0](https://youtu.be/4NlrfOl0l8U) | `4NlrfOl0l8U` | 419,380 | Guest video by Aleph 0 — AI that solved IMO geometry problems |
| 18 | 2025-07-25 | [But how do AI images and videos actually work? \| Guest video by Welch Labs](https://youtu.be/iv-5mZ_9CPY) | `iv-5mZ_9CPY` | 2,347,541 | Guest video by Welch Labs — how AI images/videos actually work |
| 19 | 2025-05-04 | [Where my explanation of Grover’s algorithm failed](https://youtu.be/Dlsa9EBKDGI) | `Dlsa9EBKDGI` | 747,127 | Follow-up addressing viewer questions on the Grover's algorithm explainer |
| 20 | 2025-04-30 | [But what is quantum computing?  (Grover's Algorithm)](https://youtu.be/RQWpF2Gb-gU) | `RQWpF2Gb-gU` | 4,557,539 | Quantum computing explained, building up to Grover's algorithm |
| 21 | 2025-03-13 | [Why colliding blocks compute pi](https://youtu.be/6dTyOl1fmDo) | `6dTyOl1fmDo` | 6,753,916 | Pi day 2025 — why colliding blocks compute π |
| 22 | 2025-02-23 | [Terence Tao continuing history’s cleverest cosmological measurements](https://youtu.be/hFMaT9oRbs4) | `hFMaT9oRbs4` | 1,781,500 | Cosmic distance ladder with Terence Tao, part 2 |
| 23 | 2025-02-08 | [Terence Tao on the cosmic distance ladder](https://youtu.be/YdOXS_9_P4U) | `YdOXS_9_P4U` | 6,753,025 | Cosmic distance ladder with Terence Tao, part 1 |
| 24 | 2024-12-24 | [This open problem taught me what topology is](https://youtu.be/IQqtsm-bBRU) | `IQqtsm-bBRU` | 2,717,821 | Topology through an open problem (2024-12-24) |
| 25 | 2024-11-20 | [Large Language Models explained briefly](https://youtu.be/LPZh9BOjkQs) | `LPZh9BOjkQs` | 9,131,855 | Short LLM explainer; Substack subtitle "And then much less briefly" (2024-11-20) |

**2026 long-form slate (10):** the year opened with topology ("Hairy ball", Jan 31), a formula explainer (Feb 27) and Escher/logarithm of an image (Mar 22), then moved to the **Compression is Intelligence** miniseries (Jun 7, Jul 16, Nov 17), the IMO/AI video (Sep 18), an essay-style "There's never been a better time to go into math" (Oct 16), the Riemann Hypothesis interviews (Nov 22, 4.09M views in a month) and the December puzzle explainer (Dec 16). 2025 was the year of the **guest-video strand** (5 guest videos Jul–Sep 2025), the **quantum computing/Grover** pair (Apr–May), **Terence Tao** cosmic-distance-ladder pair (Feb), and the **Laplace Transform** arc (Oct–Nov). 2026 view leaders so far: Riemann Hypothesis 4.09M; Hairy ball 3.74M; IMO 3.24M; "never been a better time" 3.01M.

---

## 6. Shorts (89), the 2026 monthly puzzles, and live streams

**Shorts by year:** 2023: 22 · 2024: 29 · 2025: 17 · 2026: 21. They began 2023-12-07 with a cluster of clips from existing long-form videos; top Shorts are dominated by that first month.

| Top 6 Shorts by views | Date | ID | Views |
|---|---|---|---|
| I'm still astounded this is true | 2023-12-07 | `P11ykXwx4-k` | 63,443,280 |
| Don't let it fool you! | 2023-12-07 | `VFbyGEZLMZw` | 17,482,773 |
| Order from chaos | 2023-12-15 | `GOSezO0CHss` | 13,807,316 |
| The medical test paradox (well "paradox") | 2024-01-15 | `xIMlJUwB1m8` | 11,018,618 |
| The Newton art puzzle | 2023-12-29 | `kpG7I2MOcnI` | 10,113,245 |
| How prisms work (full video linked above) | 2023-12-07 | `GSIuXqgPsnY` | 8,120,872 |

Top Short: "I'm still astounded this is true" (`P11ykXwx4-k`, 2023-12-07) has **63.44M views** — by itself larger than any long-form video. ("Don't let it fool you!" 17.48M; "Order from chaos" 13.81M; "The medical test paradox" 11.02M; "The Newton art puzzle" 10.11M; "How prisms work" 8.12M.)

**Latest 15 Shorts** (all 2026):
| Date | Title | ID | Views |
|---|---|---|---|
| 2026-12-11 | [16 ants on a circle](https://youtu.be/FRxrnyYaNuc) | `FRxrnyYaNuc` | 382,020 |
| 2026-12-10 | [Unfathomable intricacy arising from simple expressions](https://youtu.be/PjoqI7yKpec) | `PjoqI7yKpec` | 72,441 |
| 2026-12-08 | [The music of 3blue1brown](https://youtu.be/tJM1wvycAXg) | `tJM1wvycAXg` | 157,221 |
| 2026-11-30 | [The three fruits puzzle](https://youtu.be/jDa0PE8k-5o) | `jDa0PE8k-5o` | 296,334 |
| 2026-11-17 | [Encoding the encyclopedia on a rod](https://youtu.be/0IZcjWtWmDA) | `0IZcjWtWmDA` | 966,952 |
| 2026-10-25 | [The Sphere Intersection Puzzle](https://youtu.be/V_uq3v6xK-4) | `V_uq3v6xK-4` | 386,060 |
| 2026-09-25 | [The Phone Number puzzle](https://youtu.be/ausLKMojXaY) | `ausLKMojXaY` | 799,336 |
| 2026-09-18 | [The last IMO problem AI could not solve](https://youtu.be/bRQEWPA832A) | `bRQEWPA832A` | 790,691 |
| 2026-08-18 | [The jumping pegs puzzle](https://youtu.be/rYyJm1tD3d0) | `rYyJm1tD3d0` | 592,499 |
| 2026-07-24 | [The 64 sugar cubes puzzle](https://youtu.be/6XPlmCDNLNc) | `6XPlmCDNLNc` | 360,422 |
| 2026-06-16 | [100 random chords, how many intersections?](https://youtu.be/wGffBCfrAsE) | `wGffBCfrAsE` | 627,136 |
| 2026-06-12 | [Measuring the entropy of English](https://youtu.be/-7etvZSBxlk) | `-7etvZSBxlk` | 516,169 |
| 2026-06-10 | [What's the perfect encoding? How do you know?](https://youtu.be/7L_eTem1SQ4) | `7L_eTem1SQ4` | 254,693 |
| 2026-05-21 | [Tie random ends: How many loops?](https://youtu.be/ZHXt0-_gSj4) | `ZHXt0-_gSj4` | 542,596 |
| 2026-04-16 | [Covering 10 points, a surprisingly tricky puzzle.](https://youtu.be/QLu_ZsRc_G0) | `QLu_ZsRc_G0` | 842,554 |

**2026 Monthly Puzzles (MoMath × Peter Winkler × 3b1b).** MoMath page: "Challenge your mind with monthly puzzles submitted by Peter Winkler and shared on YouTube by Grant Sanderson"; Peter Winkler hosts a monthly Zoom solution session. The dedicated playlist (`PLesPJv602fwg`) contains **13 Shorts, 2026-01-16 → 2026-11-30**, listed in full in §3.1: ladybug clock puzzle + solution, lattice bacteria + solution, subset sum, covering 10 points, tie random ends, 100 random chords, 64 sugar cubes, jumping pegs, phone number, sphere intersection, three fruits. A **December puzzle, "16 ants on a circle" (`FRxrnyYaNuc`, 2026-12-11, 382K views)**, is also tagged "Part of a series of monthly puzzlers" but was not yet in the playlist snapshot. Substack 2026-06-17 "On monthly puzzles" explains the plan: short puzzle statements, with solutions grouped later into long-form explainers by theme (Substack 2026-08-25). Artwork/animations on some Shorts credited to team members (e.g. three fruits: artwork Claire Vermillion, animation Aaron Gostein).

**Live streams — all 10 are Lockdown math (Apr–May 2020), plus a 2020-04-16 announcement video in the playlist.** Streams (by episode): Ep.1 `MHXO86wKeDY` 2020-04-17 "The simpler quadratic formula" (1.49M) · Ep.2 `yBw67Fb31Cs` 2020-04-21 "Trigonometry fundamentals" (2.05M) · Ep.3 `5PcpBw5Hbwo` 2020-04-24 "Complex number fundamentals" (2.20M) · Ep.4 `ZxYOEwM6Wbk` 2020-04-28 "What is Euler's formula actually saying?" (1.72M) · Ep.5 `IAEASE5GjdI` 2020-05-01 "Imaginary interest rates" (965K) · Ep.6 `cEvgcoyZvB4` 2020-05-05 "Logarithm Fundamentals" (1.20M) · Ep.7 `4PDoT7jtxmw` 2020-05-08 "What makes the natural log 'natural'?" (1.73M) · Ep.8 `elQVZLLiod4` 2020-05-12 "The power tower puzzle" (941K) · Ep.9 `pq9LcwC7CoY` 2020-05-15 "Intuition for i to the power i" (596K) · Ep.10 `QvuQH4_05LI` 2020-05-22 "Tips to be a better problem solver [Last live lecture]" (1.48M). Announcement: `ppWPuXsnf1Q` 2020-04-16 (1.02M).

---

## 7. Second channel — `@grantsanderson` ("Grant Sanderson", `UC78Ib99EBhMN3NemVjYm3Ig`)

20 long-form videos + 5 Shorts. It is the home of the revived podcast, talks and interviews. Complete video list as of 2026-12-22 (views exact):

| Date | Title | ID | Views |
|---|---|---|---|
| 2026-12-18 | [Alex Kontorovich on the Wildest Year in Math History \| The 3b1b Podcast](https://youtu.be/n4iX1vKXza8) | `n4iX1vKXza8` | 301,886 |
| 2026-12-11 | [Math confusion is universal](https://youtu.be/Y_hI569RDCA) | `Y_hI569RDCA` | 13,457 |
| 2026-12-05 | [This 1994 essay foreshadowed the math conversation today, with Toby Hendy  \| 3b1b Podcast](https://youtu.be/ivoLGbfgwlc) | `ivoLGbfgwlc` | 133,212 |
| 2026-12-03 | [Steven Strogatz's advice for math majors](https://youtu.be/VvkaDaq_GLE) | `VvkaDaq_GLE` | 29,096 |
| 2026-12-02 | [Jordan Ellenberg on why human intuition is a double-edged sword](https://youtu.be/Rp0z812PTzM) | `Rp0z812PTzM` | 13,730 |
| 2026-12-01 | [Steven Strogatz on why mathematicians need rizz](https://youtu.be/P3vCeqSgjFc) | `P3vCeqSgjFc` | 13,996 |
| 2026-11-18 | [Jordan Ellenberg on Being Dispensable \| 3b1b Podcast](https://youtu.be/s_lGhOD8uN4) | `s_lGhOD8uN4` | 84,858 |
| 2026-10-28 | [Steven Strogatz on AI and humanity's value](https://youtu.be/H1EOxipoR_o) | `H1EOxipoR_o` | 11,472 |
| 2026-10-27 | [Steven Strogatz on the Humanity of Math \| 3b1b Podcast](https://youtu.be/xUSznTR2cwc) | `xUSznTR2cwc` | 302,539 |
| 2026-09-24 | [The collie and the pug \| HackMIT keynote 2026](https://youtu.be/0Ge3jKLDJaA) | `0Ge3jKLDJaA` | 166,256 |
| 2025-09-18 | [Interview with Ben Syversen about the Euclid guest video](https://youtu.be/VohYM99j8e0) | `VohYM99j8e0` | 13,126 |
| 2025-09-07 | [Interview with Paul Dancstep, author of "Exploration and Epiphany"](https://youtu.be/JEeM2ABUMoo) | `JEeM2ABUMoo` | 15,230 |
| 2025-01-09 | ["Secret" Endscreen Vlog #4](https://youtu.be/AkH5LXoFDS8) | `AkH5LXoFDS8` | 17,625 |
| 2024-11-26 | [Manim session with Stephen Welch: Animating wave functions](https://youtu.be/7Iq4UclL2_s) | `7Iq4UclL2_s` | 30,166 |
| 2024-11-20 | [Visualizing transformers and attention \| Talk for TNG Big Tech Day '24](https://youtu.be/KJtZARuO3JY) | `KJtZARuO3JY` | 1,545,180 |
| 2024-04-21 | [Ain't No Twin Primes (live) \| Bill Withers parody by 3Blue1Brown and Acapella Science](https://youtu.be/djzKCZHeVjY) | `djzKCZHeVjY` | 222,792 |
| 2023-06-20 | [Ego and Math \| Stanford Math Department Commencement Speech 2023](https://youtu.be/z7GVHB2wiyg) | `z7GVHB2wiyg` | 506,881 |
| 2023-04-01 | [Math's pedagogical curse \| Grant Sanderson JPBM Award Lecture, JMM 2023](https://youtu.be/UOuxo6SA8Uc) | `UOuxo6SA8Uc` | 253,024 |
| 2021-10-14 | [When do programmatic visuals help in understanding math? 3b1b, SIGGRAPH 2021 Featured Speaker](https://youtu.be/gvck7ssg9dE) | `gvck7ssg9dE` | 59,762 |
| 2021-09-25 | [Tai-Danae Bradley: Where math meets language \| 3b1b Podcast #5](https://youtu.be/pvRY3r-b0QI) | `pvRY3r-b0QI` | 106,215 |
| 2021-08-31 | [Dianna Cowern: From MIT to Physics Girl \| 3b1b Podcast #4](https://youtu.be/puXKFn-nKis) | `puXKFn-nKis` | 117,397 |
| 2021-08-12 | [Math texts, pi creatures, problem solving, etc. \| 3blue1brown Q&A for Bilibili](https://youtu.be/-bc9EWhmDZg) | `-bc9EWhmDZg` | 197,466 |
| 2021-08-07 | [Steven Strogatz: In and out of love with math \| 3b1b podcast #3](https://youtu.be/SUMLKweFAYk) | `SUMLKweFAYk` | 498,773 |
| 2021-07-22 | [Sal Khan: Beyond Khan Academy \| 3b1b Podcast #2](https://youtu.be/SAhKohb5e_w) | `SAhKohb5e_w` | 181,901 |
| 2021-07-16 | [Alex Kontorovich: Improving math \| 3b1b podcast #1](https://youtu.be/C-i4q-Xlnis) | `C-i4q-Xlnis` | 323,818 |

Shorts (5, Oct–Dec 2026, all podcast clips): `Y_hI569RDCA` "Math confusion is universal" 2026-12-11 (13.5K) · `VvkaDaq_GLE` "Steven Strogatz's advice for math majors" 2026-12-03 (29.1K) · `Rp0z812PTzM` "Jordan Ellenberg on why human intuition is a double-edged sword" 2026-12-02 (13.7K) · `P3vCeqSgjFc` "Steven Strogatz on why mathematicians need rizz" 2026-12-01 (14.0K) · `H1EOxipoR_o` "Steven Strogatz on AI and humanity's value" 2026-10-28 (11.5K). Substack 2026-12-10 credits illustration intern Claire Vermillion with helping bring podcast snippets to Shorts.

---

## 8. Podcasts

**Official feed:** *The 3b1b Podcast* — "Grant Sanderson, creator of 3Blue1Brown, talks with mathematicians and educators about the ideas that drive them and the future of the field in the age of AI." (RSS channel description; last build 2026-12-18.) Apple Podcasts `id1576951213`; Spotify show `74ZzyhJx8NL5OBmv2RWXnB`; PlayerFM; Pocket Casts; RSS `https://anchor.fm/s/636b4820/podcast/rss`; YouTube playlist `PLfx0NKbQXfNBc5n8LOXYRTMzvTofAY8d6`.

**History in one line:** 5 episodes Jul–Sep 2021 ("3b1b podcast #1–#5"), then dormant; revived Oct 2026 as a video podcast on the second channel, tied to the AI-in-math interview project (Substack 2026-12-10: "I recently spun up a podcast. Or rather, I revived a long-dormant podcast."). The RSS feed lists **9 items total = 5 original + 4 revived**. Numbering in RSS: revived Strogatz episode is tagged episode 6 / season 1; only the original #1–#5 are numbered in their titles.

| # | RSS pubDate | Title (feed) | Guest / topic | YouTube ID (2nd channel; upload date) | Length |
|---|---|---|---|---|---|
| 1 | 2021-07-09 | 1 - Alex Kontorovich: Improving math | Alex Kontorovich (number theorist, Rutgers; MoMath; editor-in-chief Experimental Mathematics) | `C-i4q-Xlnis (2021-07-16)` | 1:24:22 |
| 2 | 2021-07-22 | 2 - Sal Khan: Beyond Khan Academy | Sal Khan — Schoolhouse.world, Khan Lab School | `SAhKohb5e_w (2021-07-22)` | 44:42 |
| 3 | 2021-08-07 | 3 - Steven Strogatz: In and out of love with math | Steven Strogatz (applied mathematician, Cornell) | `SUMLKweFAYk (2021-08-07)` | 1:54:07 |
| 4 | 2021-08-31 | 4 - Dianna Cowern: Dead or Alive | Dianna Cowern (Physics Girl) | `puXKFn-nKis (2021-08-31)` | 1:24:46 |
| 5 | 2021-09-25 | 5 - Tai-Danae Bradley: Where math meets language | Tai-Danae Bradley (category theory, language models; math3ma.com) | `pvRY3r-b0QI (2021-09-25)` | 1:36:05 |
| 6 (RSS ep.6, s.1) | 2026-10-28 | Steven Strogatz on the Humanity of Math | Steven Strogatz returns; AI and the field; book *Big Math* (with Alex Townsend) | `xUSznTR2cwc (2026-10-27)` | 1:42:41 |
| 7 | 2026-11-18 | Jordan Ellenberg on Being Dispensable | Jordan Ellenberg (Univ. of Wisconsin–Madison; *How Not to Be Wrong*, *Shape*, forthcoming *Don't Be Too Sure*) | `s_lGhOD8uN4 (2026-11-18)` | 1:08:31 |
| 8 | 2026-12-05 | This 1994 essay foreshadowed the math conversation today, with Toby Hendy | Toby Hendy (Tibees) on William Thurston's "On Proof and Progress in Mathematics"; companion video on her channel `vOBvAAuhXZM` | `ivoLGbfgwlc (2026-12-05)` | 1:18:52 |
| 9 | 2026-12-18 | Alex Kontorovich on the Wildest Year in Math History | Alex Kontorovich returns; recorded shortly after OpenAI's quasi-Riemann-hypothesis result | `n4iX1vKXza8 (2026-12-18)` | 1:41:57 |

Notes: (a) RSS and YouTube dates differ by one day for the two October/November 2026 episodes and by a week for original #1 — RSS pubDate is used in column 2; the YouTube upload date is in column 5. (b) The official **extras page listed 7 episodes** and the **YouTube playlist had 7 items** on 2026-12-22; neither matched the RSS's 9. Extras had the five 2021 episodes + Strogatz (Humanity) + Jordan Ellenberg, missing Toby Hendy and the Dec 18 Kontorovich episode. The playlist had the five 2021 episodes + Strogatz (Humanity) + Toby Hendy, missing Jordan Ellenberg and the Dec 18 episode. The RSS feed's 9 items and the second-channel uploads are the fuller evidence. (c) Episode descriptions show podcast sponsors in 2021 (Brilliant) but not in the 2026 feed items; the 2021 episodes had chapter timestamps. (d) The Dec 2026 episodes are also the basis of a possible documentary (Substack 2026-12-10: "At some point, I may still turn all of that into a kind of documentary, a brief history of 'what just happened'").

**Other podcasts / interviews involving Grant (outside the 3b1b Podcast)** — from the guest-appearances playlist, official extras, and Wikipedia; not all verified individually here: Lex Fridman Podcast #64 (`U_lKUK2MCsg`); Numberphile and The Numberphile Podcast (multiple, incl. *The Hope Diamond*, *Darts in Higher Dimensions*, *Bertrand's Paradox*); *Ben, Ben and Blue* (Grant's own conversations with Ben Eater and Ben — listed on the official Extras page; YouTube `@BenBenandBlue`); Dwarkesh Podcast (listed in Wikipedia external links); Showmakers, Art of Problem Solving, Siraj Raval (Wikipedia mentions as podcasts he appeared on). Treat the last three as Wikipedia-reported only.

---

## 9. Written artifacts and other public projects

### 9.1 Substack — 3blue1brown.substack.com (69 posts, 2021-04-22 → 2026-12-16)

Counts by year from the full archive capture: 2021: 4 · 2022: 6 · 2023: 16 · 2024: 11 · 2025: 16 · 2026: 16 = **69**. The official RSS (independently fetched by lead) contains the **20 posts from 2025-10-05 to 2026-12-16**; all 20 appear in the archive list. Titles below are archive titles; the two most recent years are the actively maintained newsletter (roughly twice-monthly from Oct 2025 through Jul 2026, sparser Aug–Dec 2026). Full list (69):
| Date | Title | URL |
|---|---|---|
| 2026-12-16 | This solution defies* expectations | https://3blue1brown.substack.com/p/this-solution-defies-expectations |
| 2026-12-10 | Podcast, puzzles, and what’s coming up | https://3blue1brown.substack.com/p/podcast-puzzles-and-whats-coming |
| 2026-11-22 | We've been asking: “What if AI solved the Riemann Hypothesis?” | https://3blue1brown.substack.com/p/weve-been-asking-what-if-ai-solved |
| 2026-11-17 | How to compress text to 1 bit per character | https://3blue1brown.substack.com/p/how-to-compress-text-to-1-bit-per |
| 2026-10-23 | An artist's take on AI in math | https://3blue1brown.substack.com/p/an-artists-take-on-ai-in-math |
| 2026-10-16 | There's never been a better time to go into math | https://3blue1brown.substack.com/p/theres-never-been-a-better-time-to |
| 2026-09-24 | The Collie and the Pug | https://3blue1brown.substack.com/p/the-collie-and-the-pug |
| 2026-09-18 | The last IMO problem AI could not solve | https://3blue1brown.substack.com/p/the-last-imo-problem-ai-could-not |
| 2026-08-25 | Peer review for SoME5 | https://3blue1brown.substack.com/p/peer-review-for-some5 |
| 2026-07-16 | But what is cross-entropy? | https://3blue1brown.substack.com/p/but-what-is-cross-entropy |
| 2026-06-17 | On monthly puzzles | https://3blue1brown.substack.com/p/on-monthly-puzzles |
| 2026-06-07 | Reinventing Entropy | https://3blue1brown.substack.com/p/reinventing-entropy |
| 2026-03-22 | Escher's most mathematically interesting piece | https://3blue1brown.substack.com/p/eschers-most-mathematically-interesting |
| 2026-02-27 | The most underappreciated formula | https://3blue1brown.substack.com/p/the-most-underappreciated-formula |
| 2026-01-31 | The Hairy Ball Theorem | https://3blue1brown.substack.com/p/the-hairy-ball-theorem |
| 2026-01-16 | SoME4 Prizes | https://3blue1brown.substack.com/p/some4-prizes |
| 2025-12-04 | Recruiting, both for myself and for other companies (potentially yours) | https://3blue1brown.substack.com/p/recruiting-both-for-myself-and-for |
| 2025-11-05 | How Laplace transforms solve differential equations | https://3blue1brown.substack.com/p/how-laplace-transforms-solve-differential |
| 2025-10-12 | But what is a Laplace Transform? | https://3blue1brown.substack.com/p/but-what-is-a-laplace-transform |
| 2025-10-05 | Why complex exponents matter | https://3blue1brown.substack.com/p/why-complex-exponents-matter |
| 2025-09-18 | Why Ruler and Compass? | https://3blue1brown.substack.com/p/why-ruler-and-compass |
| 2025-09-07 | Exploration & Epiphany | https://3blue1brown.substack.com/p/exploration-and-epiphany |
| 2025-08-28 | Simulating Phase Change | https://3blue1brown.substack.com/p/simulating-phase-change |
| 2025-08-17 | The AI that solved IMO Geometry Problems | https://3blue1brown.substack.com/p/the-ai-that-solved-imo-geometry-problems |
| 2025-07-25 | But how do AI videos actually work? | https://3blue1brown.substack.com/p/but-how-do-ai-videos-actually-work |
| 2025-05-05 | Summer of Math Exposition #4 | https://3blue1brown.substack.com/p/summer-of-math-exposition-4 |
| 2025-05-04 | Where my explanation of Grover’s algorithm failed | https://3blue1brown.substack.com/p/where-my-explanation-of-grovers-algorithm |
| 2025-04-30 | But what is Quantum Computing? | https://3blue1brown.substack.com/p/but-what-is-quantum-computing |
| 2025-03-13 | Revisiting those colliding blocks that compute π | https://3blue1brown.substack.com/p/revisiting-those-colliding-blocks |
| 2025-02-23 | The cosmic distance ladder with Terence Tao, part 2 | https://3blue1brown.substack.com/p/the-cosmic-distance-ladder-with-terence-f74 |
| 2025-02-08 | The Cosmic Distance Ladder with Terence Tao, part 1 | https://3blue1brown.substack.com/p/the-cosmic-distance-ladder-with-terence |
| 2025-01-17 | I'm looking to hire translators to dub videos | https://3blue1brown.substack.com/p/im-looking-to-hire-translators-to |
| 2024-12-24 | This open problem taught me what topology is | https://3blue1brown.substack.com/p/this-open-problem-taught-me-what |
| 2024-11-20 | Large Language Models explained briefly | https://3blue1brown.substack.com/p/large-language-models-explained-briefly |
| 2024-11-08 | New video: Why 4d geometry makes me sad | https://3blue1brown.substack.com/p/new-video-why-4d-geometry-makes-me |
| 2024-10-12 | How I animate 3Blue1Brown | https://3blue1brown.substack.com/p/how-i-animate-3blue1brown |
| 2024-10-05 | Holograms | https://3blue1brown.substack.com/p/holograms |
| 2024-08-31 | How might LLMs store facts \| Chapter 7, Deep Learning | https://3blue1brown.substack.com/p/how-might-llms-store-facts-chapter |
| 2024-05-18 | What "Follow Your Dreams" Misses | https://3blue1brown.substack.com/p/what-follow-your-dreams-misses |
| 2024-04-22 | SoMEπ | https://3blue1brown.substack.com/p/some |
| 2024-04-22 | Ain't No Twin Primes | https://3blue1brown.substack.com/p/aint-no-twin-primes |
| 2024-04-07 | Visualizing Attention | https://3blue1brown.substack.com/p/visualizing-attention |
| 2024-04-01 | But what is a GPT? | https://3blue1brown.substack.com/p/but-what-is-a-gpt |
| 2023-12-18 | Written versions of the Calculus series | https://3blue1brown.substack.com/p/written-versions-of-the-calculus |
| 2023-12-03 | X-rays "faster" than the speed of light, and more refractive index questions | https://3blue1brown.substack.com/p/x-rays-faster-than-the-speed-of-light |
| 2023-11-30 | You can't explain prisms without understanding springs | https://3blue1brown.substack.com/p/you-cant-explain-prisms-without-understanding |
| 2023-10-16 | What about SoME4? | https://3blue1brown.substack.com/p/what-about-some4 |
| 2023-10-07 | SoME3 results | https://3blue1brown.substack.com/p/some3-results |
| 2023-09-01 | The barber pole effect | https://3blue1brown.substack.com/p/the-barber-pole-effect |
| 2023-08-18 | Wanna help judge SoME3? | https://3blue1brown.substack.com/p/wanna-help-judge-some3 |
| 2023-07-11 | So why are normal distributions "central limits"? | https://3blue1brown.substack.com/p/so-why-are-normal-distributions-central |
| 2023-07-02 | Revisiting Moser's circle problem | https://3blue1brown.substack.com/p/revisiting-mosers-circle-problem |
| 2023-06-28 | How They Fool Ya | https://3blue1brown.substack.com/p/how-they-fool-ya |
| 2023-06-27 | X+Y, in probability, is a beautiful mess | https://3blue1brown.substack.com/p/xy-in-probability-is-a-beautiful |
| 2023-06-20 | Ego and Math | https://3blue1brown.substack.com/p/ego-and-math |
| 2023-05-17 | SoME3 begins! | https://3blue1brown.substack.com/p/some3-begins |
| 2023-05-04 | Opium | https://3blue1brown.substack.com/p/opium |
| 2023-04-02 | Why π is in the normal distribution (beyond integral tricks) | https://3blue1brown.substack.com/p/why-is-in-the-normal-distribution |
| 2023-03-14 | But what is the Central Limit Theorem? | https://3blue1brown.substack.com/p/but-what-is-the-central-limit-theorem |
| 2022-11-18 | But what is a convolution? | https://3blue1brown.substack.com/p/but-what-is-a-convolution |
| 2022-11-04 | Researchers thought this was a bug (Borwein integrals) | https://3blue1brown.substack.com/p/researchers-thought-this-was-a-bug |
| 2022-07-03 | How to lie using visual proofs | https://3blue1brown.substack.com/p/how-to-lie-using-visual-proofs |
| 2022-05-23 | Olympiad level counting | https://3blue1brown.substack.com/p/olympiad-level-counting |
| 2022-02-13 | Oh, wait, actually the best Wordle opener is not “crane”… | https://3blue1brown.substack.com/p/oh-wait-actually-the-best-wordle |
| 2022-02-06 | The mathematically optimal Wordle strategy | https://3blue1brown.substack.com/p/the-mathematically-optimal-wordle |
| 2021-12-20 | Alice, Bob, and the average shadow of a cube | https://3blue1brown.substack.com/p/alice-bob-and-the-average-shadow |
| 2021-10-16 | Where Newton meets Mandelbrot (Holomorphic dynamics) | https://3blue1brown.substack.com/p/where-newton-meets-mandelbrot-holomorphic |
| 2021-10-12 | Newton's Fractal (which Newton knew nothing about) | https://3blue1brown.substack.com/p/newtons-fractal-which-newton-knew |
| 2021-04-22 | 3Blue1Brown | https://3blue1brown.substack.com/p/welcome |

Cross-links: many posts are companion essays to videos (the title is often the video title or its working title). The posts also give the cleanest public narrative of the 2026 strategy: *Recruiting, both for myself and for other companies* (2025-12-04) → 3b1b Talent; *SoME4 Prizes* (2026-01-16); *On monthly puzzles* (2026-06-17); *Peer review for SoME5* (2026-08-25, which also previews the Welch Labs RL collab, the AI-in-math documentary project and Compression is Intelligence); *Podcast, puzzles, and what's coming up* (2026-12-10).

### 9.2 Official website — www.3blue1brown.com

- **Home / Theater:** video-first landing page with "New Video" card, Lessons browser (topics / all / best of), Patreon block, "3b1b Talent" block and a Podcast block with episode links; footer socials as in §2.
- **About:** "3Blue1Brown (3b1b) is primarily a YouTube channel focused on explaining math visually." Contains Grant's bio (math + CS at Stanford; Khan Academy producing videos/articles/exercises on multivariable calculus; full-time on 3b1b since end of 2016; MIT lecturing; visuals for *A Trip to Infinity*; collaborations), team and past-contributor credits (§11), the FAQ (Manim; topic requests; name/heterochromia; translations/Criblate; licensing <60 s rule; no brand sponsorships, only recruiting partnerships through 3b1b Talent; music; book posts), supporter thank-you list.
- **Lessons:** **180 lesson URLs** in `sitemap.xml` (written/interactive versions and video companions), plus 15 `/talent/*` subpages and 8 `/blog/*` posts. Examples (all seen in the sitemap): `essence-of-calculus`, `vectors`, `span`, `linear-transformations`, `matrix-multiplication`, `determinant`, `eigenvalues`, `change-of-basis`, `abstract-vector-spaces`, `cross-products`, `derivatives`, `chain-rule-and-product-rule`, `taylor-series`, `limits`, `integration`, `neural-networks`, `gradient-descent`, `backpropagation`, `backpropagation-calculus`, `fourier-transforms`, `pi-was-628`, `quaternions`, `sphere-area`, `turbulence`. The full 180-slug list is in `web/sitemap.xml`; the examples here are illustrative, not exhaustive.
- **Extras:** other projects & collaborations (Manim, Collaborations playlist, Khan Academy multivariable calculus, MIT 18.S191 Julia course, Ben Ben and Blue, TEDx "What Makes People Engage With Math", Quanta contributor page, Quaternions immersive experiment at eater.net/quaternions); Podcast block; Posts list.
- **Talent** (`/talent`, also `3b1b.com/talent`): "A virtual career fair. We partner with organizations interested in hiring the kinds of technically curious people who watch 3Blue1Brown." As of 2026-12-22 the page shows partner cards linking to **Jane Street, FEI, Doppel, Luminal, Beam, Oklo, Exa, AoPS** (8 visible; featured work "Compiling models to megakernels" from Luminal; AoPS Institute described as a new nonprofit building a pathway for advanced math students, first cohort 2027–28). The sitemap additionally lists **Cognition, DeepInfra, Kiso, MatX, METR, Shopify, Transluce** (15 talent subpages total). Contact: talent@3blue1brown.com.
- **Store:** `store.dftba.com/collections/3blue1brown` (fetch returned HTTP 429 on 2026-12-22; not inventoried). Products explicitly linked from the official 2026-12-10 Substack post: **3Blue1Brown vinyl record**, **Newton fractal color-changing mug**, **pi plush keychain**. A short "The music of 3blue1brown" (2026-12-08) celebrates "a 10 year collaboration" (music/visuals).
- **Blog posts (8):** `book-recommendations` (2020-06-01), `recommendations` (2020-06-01), `poems` (2015-03-03), `exact-sequence-picturebook` (2021-11-11), `livestream-setup` (2020-07-02), `some1` (2021-07-16), `some1-results` (2021-10-23), `some2` (2022-10-01, SoME2 results). SoME3+ announcements moved to Substack.
- **Book recommendations** (Jun 2020 blog): 13 college-level+ books — Hubbard & Hubbard *Vector Calculus, Linear Algebra, and Differential Forms*; Schroeder *An Introduction to Thermal Physics*; Needham *Visual Complex Analysis*; Carter *Visual Group Theory*; Aigner & Ziegler *Proofs from the Book*; Strogatz *Nonlinear Dynamics and Chaos*; ten others (list in `web/blog_book-recommendations.html`; includes *Ordinary Differential Equations*, *The Art of Probability*, MacKay *Information Theory, Inference and Learning Algorithms*, *The Cauchy-Schwarz Master Class*, *Fourier Analysis: An Introduction*, Cox *Primes of the Form x²+ny²*, *The Princeton Companion to Mathematics*). No separate pre-college list; recommends Art of Problem Solving books and "a good set of problems." 4 popular books: Gleick *Chaos*; Orlin *Change Is the Only Constant*; Strogatz *Infinite Powers*; Parker *Humble Pi*.
- **Recommendations** (blog, Jun 2020): practice resources (Brilliant, Art of Problem Solving, Mathigon, Khan Academy) and math YouTube channels (Mathologer, Numberphile + podcast, Stand-up Maths, Looking Glass Universe, ...). Not enumerated fully here.

### 9.3 Summer of Math Exposition (SoME) — annual community contest

Official hub: **https://some.3b1b.co/** ("Summer of Math Exposition — Presented by 3blue1brown"; archive, sign up/sign in, voting system, content/AI policy/rules pages). The site shows "Top 5 from the SoME5 Peer Review" as of 2026-12-22: *The Maths Hiding in Your Yoghurt Lid*; *How to hear light*; *On Poisson Disk Sampling*; *Möbius strips and differential equations*; *Why You Can't Untangle Your Knot, Mathematically*. It links the full ranking ("All videos", "All non-videos").

| Edition | Year | Announcement / start | Results / notes |
|---|---|---|---|
| SoME1 | 2021 | blog `some1`, 2021-07-16 ("The Summer of Math Exposition") | blog `some1-results`, 2021-10-23 |
| SoME2 | 2022 | not captured | blog `some2`, 2022-10-01 (winners/all entries) |
| SoME3 | 2023 | Substack "SoME3 begins!", 2023-05-17 | "SoME3 results", 2023-10-07 (features math explainers); judging help post 2023-08-18 |
| SoMEπ | 2024 | Substack "SoMEπ", 2024-04-22 ("This year's more community driven Summer of Math Exposition") | not captured separately |
| SoME4 | 2025 | Substack "Summer of Math Exposition #4", 2025-05-05 ("Teachers, I'd love to hear from you") | Results announced before 2026 ("its results for SoME4 a few months ago" — SoME4 Prizes post); 2026-01-16 SoME4 Prizes: five supplementary "helpful for teachers" prizes of $1,000 each, chosen from teacher feedback (winners with links in the post; e.g. "The fight over fairness that revolutionized math", "Relativity in Desmos") |
| SoME5 | 2026 | announcement/start date not captured in our sources | Peer review live 2026-08-25 (Substack); top 5 shown on some.3b1b.co as of 2026-12-22 (above) |

### 9.4 Manim and GitHub (3b1b user — 9 public repos; stars at 2026-12-22)

| Repo | Stars | Forks | Created | Last push | Notes |
|---|---|---|---|---|---|
| `3b1b/manim` | 98,039 | 8,054 | 2015-03-22 | 2026-09-09 | MIT; "Animation engine for explanatory math videos"; the "ManimGL" line. Latest release **v1.7.2** (2024-12-13); releases list: v1.7.1 2024-10-23, v1.7.0 2024-10-16, v1.6.1 2022-04-13, v1.6.0 2022-04-07, v1.5.0 2022-02-16, v1.4.1 2022-02-04, v1.4.0 2022-01-30 (first 10 returned; not full release history) |
| `ManimCommunity/manim` | 44,689 | 3,705 | 2020-05-19 | 2026-12-22 | MIT; community-maintained fork "Manim Community Edition". Latest stable **v0.22.1** (2026-10-27); earlier in top-5: v0.22.0 (2026-10-08), v0.21.0 (2026-08-10), v0.20.1 (2026-02-27); v0.30.0a1 prerelease 2026-11-22 |
| `3b1b/videos` | 11,629 | 2,093 | 2020-12-31 | 2026-12-16 | "Code for the manim-generated scenes used in 3blue1brown videos"; license NOASSERTION per API |
| `3b1b/3Blue1Brown.com` | 778 | 238 | n/a | 2026-12-17 | website source |
| `3b1b/captions` | 295 | 150 | n/a | 2024-11-30 | transcripts and captions |
| `3b1b/caption_ops` | 33 | 4 | n/a | 2026-08-25 | — |
| `3b1b/moderngl` | 135 | 23 | n/a | 2020-01-10 | "Modern OpenGL binding for python" |
| `3b1b/perseus` | 175 | 35 | n/a | 2022-06-18 | "Khan Academy's new exercise question editor and renderer" |
| `3b1b/DoublePendulumVideo` | 20 | 7 | n/a | 2021-04-16 | "Used to make: https://youtu.be/n7JK4Ht8k8M" |
| `3b1b/site_demo` | 27 | 5 | n/a | 2021-04-10 | — |

Correction: `3b1b/3b1b.github.io` returned 404 (no such repo; the website repo is `3b1b/3Blue1Brown.com`). About page: Manim began as a private playground and was open-sourced; the author recommends the Community Edition to newcomers while continuing to develop his own version as a testing ground.

### 9.5 Talks, lectures, documentary and other appearances

| Item | Where / evidence | Notes |
|---|---|---|
| *A Trip to Infinity* (2022 documentary, Netflix) | About page | Grant contributed visuals; "went on to win an Emmy for graphic design and art direction" (as stated on About) |
| TEDx Talk "What Makes People Engage With Math" | Extras; guest-appearances playlist `s_L-fp8gDzY`; TED page linked from Extras | TEDxBerkeley |
| MIT 18.S191 *Introduction to Computational Thinking* (Fall 2020, Julia) | About + Wikipedia + 4-video selected-lectures playlist + `8rrHTtUzyZA` | Grant one of the lecturers (with Alan Edelman, David Sanders, James Schloss, Benoit Forget per Wikipedia); also 2021-08-12 Bilibili Q&A on second channel |
| Khan Academy multivariable calculus | About; Extras link to khanacademy.org/math/multivariable-calculus | Videos/articles/exercises during 2015–16 fellowship |
| Quanta Magazine contributor | Extras link to quantamagazine.org/authors/sandserson_grant/ | — |
| Quaternions immersive experiment | Extras: eater.net/quaternions | — |
| Ben, Ben and Blue | Extras: YouTube `@BenBenandBlue` | Conversations with Ben Eater and Ben |
| Harvey Mudd Commencement Speech 2024 "What 'Follow Your Dreams' Misses" | main channel `W3I3kAg2J7w` 2024-05-18, 1.51M views | — |
| Stanford Math Dept Commencement Speech 2023 "Ego and Math" | 2nd channel `z7GVHB2wiyg` 2023-06-20, 507K | — |
| HackMIT 2026 keynote "The collie and the pug" | 2nd channel `0Ge3jKLDJaA` 2026-09-24, 166K; Substack 2026-09-24 | — |
| JPBM Award Lecture, JMM 2023 "Math's pedagogical curse" | 2nd channel `UOuxo6SA8Uc` 2023-04-01, 253K | — |
| SIGGRAPH 2021 Featured Speaker "When do programmatic visuals help in understanding math?" | 2nd channel `gvck7ssg9dE` 2021-10-14, 60K | — |
| TNG Big Tech Day '24 talk "Visualizing transformers and attention" | 2nd channel `KJtZARuO3JY` 2024-11-20, 1.55M views | most-viewed second-channel talk |
| Manim demo with Ben Sparks "How I animate 3Blue1Brown" | main channel `rbu7Zu5X1zI` 2024-10-12, 3.39M | Numberphile's Ben Sparks |
| "Ain't No Twin Primes" parody with Acapella Science | 2nd channel `djzKCZHeVjY` 2024-04-21, 223K | — |
| Other podcast appearances | Wikipedia; guest-appearances playlist | see §8 |

### 9.6 Other public artifacts / products

- **Patreon / members site:** members.3blue1brown.com — early video access, store discounts, supporter names at the end of videos, Patreon posts (e.g. early puzzle solutions; links from Substack use `/posts/<slug>`).
- **Music:** almost all music by **Vincent Rubinetti**; piano pieces in the Linear Algebra and Calculus series written by Grant (About FAQ). *The Music of 3Blue1Brown* on Bandcamp (`vincerubinetti.bandcamp.com/album/the-music-of-3blue1brown`), Spotify album `1dVyjwS8FBqXhRunaG5W5u`, Apple Music and other streaming services; store vinyl. Music licensing via a form.
- **Newsletter archive:** 69 Substack posts (§9.1).
- **Community:** r/3blue1brown subreddit (linked from home); SoME Discord `discord.gg/WZvZMVsXXR` in SoME posts; no general Discord listed.
- **Store items observed in links:** vinyl record, Newton fractal color-changing mug, pi plush keychain (not exhaustive; store page blocked with 429).

---

## 10. People (roles as reported on 3blue1brown.com/about, 2026-12-22)

**Current team ("Team")**

| Person | Role |
|---|---|
| Grant Sanderson | Author; Math Educator (also animation/writing/music as described throughout) |
| Paul Dancstep | Animation, Writing (also guest video "Exploration & Epiphany", 2025) |
| Ashley Hamer Pritchard | Operations |
| Vincent Rubinetti | Music, Web Dev |
| Aaron Gostein | Animation |
| Nishad Deulkar | Animation |
| Mitchell Zemil | Illustration, Animation |
| Claire Vermillion | Illustration, Animation (joined as illustration intern per Substack 2026-12-10; on About team list by Dec 22) |

**Past contributors**

| Person | Reported contribution |
|---|---|
| James Schloss | Running Summers of Math Exposition |
| Quinn Brodsky | Filming & research for Barber pole videos |
| Dawid Kołodziej | Turning long-form videos into shorts |
| Kurt Bruns | Video art, calculus written lessons |
| Josh Pullen | Written & interactive lessons |
| River Way | Written & interactive lessons |
| Vivek Verma | Written & interactive lessons |
| Sridhar Ramesh | Writing & visuals for winding number & Wallis product videos |
| Ben Hambrecht | Writing & visuals for Basel problem & pi day 2018 |

**Podcast guests (9 episodes, 7 distinct guests):** Alex Kontorovich (2021, 2026), Sal Khan (2021), Steven Strogatz (2021, 2026), Dianna Cowern (2021), Tai-Danae Bradley (2021), Jordan Ellenberg (2026), Toby Hendy (2026). Full detail §8.

**2025 guest-video creators (5-video strand, Jul–Sep 2025):** Welch Labs (`iv-5mZ_9CPY`, 2025-07-25), Aleph 0 (`4NlrfOl0l8U`, 2025-08-17), Vilas Winstein / Spectral Collective (`itRV2jEtV8Q`, 2025-08-28), Paul Dancstep (`_BrFKp-U8GI`, 2025-09-07), Ben Syversen (`M-MgQC6z3VU`, 2025-09-18; Substack calls it "the fifth and final guest video" and titles its companion post "Why Ruler and Compass?"). Second-channel interviews with Ben Syversen (`VohYM99j8e0`) and Paul Dancstep (`JEeM2ABUMoo`) accompany them.

**Frequent collaborators / co-credited guests (selected, evidence in titles):** Terence Tao (two cosmic-distance-ladder videos, Feb 2025); PólyaMath (co-listed on "The last IMO problem AI could not solve", Sep 2026); Ben Sparks (Manim demo, Oct 2024); minutephysics (2017 "Some light quantum mechanics (with minutephysics)"); Steven Strogatz (2016 "The Brachistochrone, with Steven Strogatz"; podcast guest); Stephen Welch / Welch Labs (2024 Manim session on 2nd channel; 2025 guest video); Acapella Science (2024 parody); Nicky Case (2020 DP-3T contact-tracing video); Ben Eater (Criblate subtitle tool credited in About FAQ; Ben, Ben and Blue co-host).

**Named external figures in AI-in-math coverage:** Levent Alpöge (announcement linked in the Riemann Hypothesis video description) and Alessandro Maria Masullo (comments linked in same description); Jordan Ellenberg, Steven Strogatz, Toby Hendy, Alex Kontorovich on the podcast. Not team members.

**Supporters:** About page lists roughly 180 named supporters (Patreon/members) plus "Lambda AI Cloud"; not enumerated here. Do not confuse with team.

---

## 11. Gaps — what is missing or could not be enumerated

1. **TranscriptAPI credit exhaustion.** After the first `list_channel_videos` pages (30 rows each for latest/popular/oldest) and `get_channel_info`, further calls failed with "Insufficient Credits". Therefore: no TranscriptAPI playlist-video listing, no `get_channel_sections`, no `search_channel_videos`, no `search_youtube`, no paginated "all videos by views", no second page of channel feeds via provider. Everything else was obtained from yt-dlp, official RSS/pages and GitHub. Raw provider page-1 files are in `channel/`; empty later pages are artifacts and were not used.
2. **"Top 25" is YouTube's `sort=popular` page 1, not a full view-ranked table.** Ranks 26–30 exist only in raw JSON. A full ranking of all 156 long-form videos by exact views was not produced (could be recomputed from `yt/video_meta.tsv`, but the ordering there is not YouTube's ranking and should not be presented as "most popular" without that caveat).
3. **Descriptions.** Verbatim full descriptions were saved only for the latest 15 videos (shared RSS) and a handful in the RSS-derived latest list; earlier videos have titles/dates/views/likes/durations only. Content notes for the recent 25 are paraphrases from official subtitles/RSS first lines.
4. **Community posts** (10 captured in shared metadata) were not analyzed for the catalog; only noted that the tab exists.
5. **Guest appearances (16) and MIT 18.S191 lectures (4):** playlist membership/titles only; no upload dates, views or owning channels were fetched for the external uploads.
6. **Translation playlists:** counts and IDs only; no per-language dub cast/translator credits; no Portuguese, Japanese, Arabic, Korean playlists surfaced (About FAQ says those dubs exist; only four translation playlists appear on the channel).
7. **Store:** `store.dftba.com/collections/3blue1brown` returned HTTP 429; no full product/price inventory. Products named in the catalog are only those linked from the official Substack post plus the vinyl record.
8. **Substack:** the 69-post full archive comes from a Substack archive-API capture made by stream3 (the lead's official RSS independently confirms the 20 most recent). Older post URLs are canonical URLs from the archive; no paywalled/paid posts were identified in the archive list (all rows show `audience: everyone`). The catalog does not summarize older posts' contents.
9. **SoME:** winner lists for SoME1–SoME4 are not enumerated (only what is quoted above; SoME5 top 5 titles read from the live archive page). SoME5 announcement/open dates were not captured. SoME4 "results" post date not captured directly, only its existence referenced in the Jan 2026 priorities post.
10. **Talent:** partner names beyond the 8 visible cards come from sitemap URL slugs (Cognition, DeepInfra, Kiso, MatX, METR, Shopify, Transluce) — they are public subpages but were not individually read; roles/descriptions not verified. Partner cards may rotate.
11. **Podcast:** the official extras page and YouTube playlist each lag the RSS by two episodes, but not the same two (Extras misses Toby Hendy + Dec 18 Kontorovich; playlist misses Jordan Ellenberg + Dec 18 Kontorovich); episode audio was not listened to/transcribed here (other streams own content). Sponsor/segment details only from RSS snippets.
12. **One Physics-playlist entry (`xdIjYBtnvZU`, Feynman's Lost Lecture) is not a main-channel upload** and has no date/views here; likewise no per-video metadata was fetched for the 16 guest appearances or 4 MIT lectures.
13. **Other channels:** only `@grantsanderson` was identified as an official second channel. No evidence of other official channels (e.g. a separate shorts or podcast channel); "3Blue1Brown" appearances on other channels live in the guest-appearances playlist. The Spotify show link in the footer (`4MFZ3m3PIfsKBNoVR7yIf2`) was not resolved to a title (could be music or podcast); it is recorded as shown.
14. **Wikipedia-sourced podcast appearances** (Dwarkesh, Showmakers, AoPS, Siraj Raval) were not independently verified; labeled as Wikipedia-reported.
15. **Time-sensitivity:** all subscriber/view/like counts are a 2026-12-22 snapshot and move continuously; upload dates can differ by one day between YouTube UI/timezone and yt-dlp UTC. The channel-profile text "8.85M subscribers / 255 videos" is provider-cached text and may lag slightly.

---

## 12. Raw file inventory (`sources/stream7-catalog/`)

```
channel-info.json                      TranscriptAPI get_channel_info
channel/videos-{latest,popular,oldest}_p{1..6}.json   TranscriptAPI list_channel_videos; p1 valid, later pages empty/credit-limited
yt/channel/{videos,shorts,streams,playlists-tab}.json yt-dlp flat channel tabs (156/89/10/26 entries)
yt/channel/podcasts.err                "channel does not have a podcasts tab"
yt/playlists/<playlistId>.json         26 playlist dumps (entries, titles, durations, flat view counts)
yt/video_meta.tsv                      all 255 main-channel items: tab, id, upload_date, title, views, likes, duration, timestamp, live_status, availability
yt/second_channel/{videos,shorts}.json + video_meta.tsv   20 videos + 5 shorts with dates/views
podcast/rss-anchor.xml                 official 3b1b Podcast RSS (9 items)
podcast/yt-playlist-podcast.json       YouTube playlist (7 items at snapshot)
web/home, about, extras, talent, sitemap.xml, robots.txt, about.txt
web/blog_*.html                        8 blog posts
web/substack_posts/*.html              selected Substack post pages (SoME posts, puzzles, podcast)
web/some_3b1b_co_.html, momath_org_mindbenders_.html
web/wiki-3b1b.json/.txt                Wikipedia API extract
github/*.json                          3b1b user repos, key repo stats, release lists
substack_archive_derived.json          derived 69-post list (date,title,subtitle,url,audience) from stream3 archive capture
```

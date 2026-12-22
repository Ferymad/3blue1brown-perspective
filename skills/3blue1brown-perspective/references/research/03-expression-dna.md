# 03 · Expression DNA and public voice — Grant Sanderson / 3Blue1Brown

**Stream:** Expression DNA and public voice (short-form and semi-formal output)
**Compiled:** 2026-12-22 (Europe/Dublin). All counts, dates and quotes below come from captures archived on that date under `sources/stream3-expression/`.
**Question:** what does Grant's *own* unpolished/semi-formal writing sound like, as distinct from the polished didactic narration of the videos, and what changed in 2025–2026?

> Quotation policy: every quote in this file is copied from a captured source listed in §1. Spelling, grammar, capitalisation and typos are preserved. Curly apostrophes/quotes in the originals are rendered as straight ones in tables for readability. For X, **only** posts returned by Twitter's own oEmbed endpoint for `@3blue1brown` are treated as verified; no reply context is inferred. For Reddit and Patreon, see the access limits in §1 — I quote nothing I could not capture.

---

## 1. Evidence base, method, and access limitations

### 1.1 Corpora actually captured

| Corpus | What was captured | Size / coverage | Archive |
|---|---|---|---|
| **YouTube community posts** (`@3blue1brown`) | `list_channel_posts` via TranscriptAPI, paginated to exhaustion (9 pages). 87 posts, from the channel's first community post ("9 years ago") to "4 days ago". | 87 posts; 6,049 words after stripping URLs; 357 sentences. 27 posts are prose ≥60 words; 12 are from ~2017–18; 39 from ~2019–23; 26 from ~2025–26. | `posts-raw/all_posts.json`, `all_posts.txt`, raw pages `page00.json`–`page08.json` |
| **3b1b Substack** (`3blue1brown.substack.com`) | Complete public archive via the site's public archive API (5 cursor pages), then each post's full `body_html` via `/api/v1/posts/<slug>`. | **69 public posts**, 2021-04-22 → 2026-12-16. Grant-authored text = 12,136 words, 543 sentences. 22 posts are long-form (≥150 words, 8,825 words). | `substack/all_posts_text.txt`, `substack/posts_raw/*.json`, `substack/all_posts_archive.json` |
| **X / Twitter** (`@3blue1brown`) | 16 tweets verified through `publish.twitter.com/oembed` (returns author **Grant Sanderson**, `x.com/3blue1brown`, and tweet HTML). Dated exactly by decoding the tweet-ID snowflake: 2016-09-05 → 2025-01-06. Profile metadata via `api.vxtwitter.com/3blue1brown` (name "Grant Sanderson", bio "Pi creature caretaker. Contact/faq: …", 464,853 followers at fetch). | 16 tweets (some are thread fragments); Wayback-archived status pages independently matched the oEmbed text for several. | `x/verified_tweets_oembed.json` |
| **YouTube titles / descriptions** | Not re-fetched here; used the team's Stream 7 catalog (`stream7-catalog/channel/videos-{latest,popular,oldest}_merged.json`, 81 unique titles) and Stream 1/2 transcripts in `sources/transcripts/` for cross-reference only. | 81 titles; 6 full transcripts (2026). | `sources/stream7-catalog/`, `sources/transcripts/` |
| **Patreon / members** | Public metadata only. Direct access to `members.3blue1brown.com` = Cloudflare 403; reader proxy returned the public post shell for "Linearity of Expectations" (published 2026-12-16T22:52:40Z) marked **Locked**. | 0 paywalled words captured. | `patreon/jina_post.txt` |
| **Reddit** | Identity only: Wayback snapshot (2025-03-27) of `reddit.com/user/3blue1brown` has title **"Grant Sanderson (u/3blue1brown) - Reddit"** and embedded JSON `"name":"u/3blue1brown"`; page shows his posts in r/3Blue1Brown. | 0 comments or AMA answers captured. | `reddit/wayback_user_20250327_dec.html` |

### 1.2 What could not be verified (state plainly)

- **X:** No tweet after **2025-01-06** could be captured. Direct `x.com` needs a login; `cdn.syndication.twimg.com` returned 403/empty; `syndication.twitter.com` rate-limited (429); Nitter is dead — nitter.net's captured page is a notice that X Corp. sent cease-and-desist letters in Aug–Sep 2026 and that Nitter has no legal counsel. Brave Search returned 429/captcha, DuckDuckGo and Mojeek captchas, Bing served unrelated results for every query, so snippet-mining was unusable. Wayback snapshots of the profile page are JavaScript shells. Archived single-tweet pages exist only for a sparse, mostly 2016–2023 set. **Consequence:** the X evidence is real but old and thin; I make no claim about his 2025–26 tweet voice, frequency, or replies. oEmbed does not expose whether a tweet is a reply or quote-tweet; I have not assumed context. Long tweets are truncated by oEmbed with "…" (e.g. 2024-03-21, 2025-01-06); I quote only the visible part.
- **Reddit:** Direct Reddit HTML/JSON returned 403 "blocked by network security"; Arctic Shift API returned 500; PullPush timed out; Redlib mirrors returned 403/410/429. The Wayback profile snapshot confirms identity and that he posts there, but I did not extract comment bodies, and AMA answers are **not** quoted or characterised here. (Two of Grant's own posts point to Reddit: a 2017 community post sends Q&A questions to a reddit.com/r/3Blue1Brown thread; the 2025-05-05 Substack post links r/3Blue1Brown/comments/1kerhek for teacher feedback. That establishes use of the account, not the wording of any comment.)
- **Patreon:** bodies are members-only; only public titles/dates exist. References in Substack to "early draft", "early view", "bonus video" are Grant's own descriptions, not the gated content.
- **Attribution traps:** the Substack post *"An artist's take on AI in math"* (2026-10-23) is **by Mitchell Zemil**, an animator/illustrator on the team; only its opening three sentences are Grant's. I excluded Zemil's essay from all Grant counts. *"The Collie and the Pug"* (2026-09-24) has only a 27-word framing question by Grant; the HackMIT keynote itself is a video, not text in the post. *"The last IMO problem AI could not solve"* credits "3Blue1Brown and PólyaMath" in the catalog; its Substack note is first-person Grant.
- **Dates:** community posts expose only relative times ("4 days ago", "1 year ago", "9 years ago"), so those dates are approximations anchored to 2026-12-22. Substack dates are exact ISO timestamps. X dates are exact to the minute from tweet-ID snowflakes.
- **Representativeness:** this is public, author-edited writing. It under-samples spontaneous speech, Discord, comment replies, and anything he deleted. The community-post corpus shows the *curated* short-form voice; the 2026 spoken register is only glanced at through auto-transcripts.

### 1.3 Quantification method (and caveats)

Script: `stats.py`; full output: `stats_output.txt`. Sentences split on `[.!?]` followed by whitespace/newline after stripping URLs and protecting decimals and a short abbreviation list (`e.g.`, `i.e.`, `etc.`). "Words" = alphanumeric tokens (apostrophes/hyphens kept). Counts are regex counts on the joined cleaned text; per-1k rates normalise by corpus size. **Caveats:** tiny corpus and topic-mix effects; link-list posts contribute fragments; community prose is mostly announcements, so the register mix differs from Substack by design; relative dates make era buckets approximate; quoted material inside a post would be counted as his; spelling variants (curly vs straight apostrophes) were normalised before counting. Numbers below are **descriptive of this sample**, not psychometric estimates of the person.

---

## 2. Voice rules across six dimensions

### 2.0 Headline numbers

| Measure | Community posts, all 87 | Community prose ≥60w (27) | Substack, all Grant (69) | Substack long-form ≥150w (22) |
|---|---|---|---|---|
| Words | 6,049 | 4,026 | 12,136 | 8,825 |
| Words/sentence mean (median; p90) | **16.9** (16; 32) | 19.8 (20; 34) | **22.3** (21; 37) | **22.9** (21; 38) |
| Words/post mean (median) | 70 (42) | 149 (117) | 176 (98) | 401 (313) |
| `?` per 1k words | 5.3 | 4.2 | 3.0 | 2.6 |
| `!` per 1k words | 6.1 | 2.5 | 2.1 | 1.2 |
| `I` per 1k words | 29.1 | 31.0 | 20.8 | 21.0 |
| `I'm/I've/I'd/I'll` per 1k | 9.6 | 10.4 | 6.0 | 7.0 |
| `my/me` per 1k | 6.8 | 6.5 | 4.4 | 4.8 |
| `we/us/our` per 1k | 3.5 | 3.2 | 6.1 | 5.9 |
| `you/your` per 1k | 16.0 | 14.4 | 14.3 | 16.5 |
| parentheses per 1k | 5.6 | 6.5 | 2.4 | 2.3 |
| em dash `—` per 1k | **0.0** | 0.0 | **0.2** (2 total) | 0.2 |

Two quick readings: (1) **Community posts are a faster, shorter, more exclamatory register than Substack**, but both are overwhelmingly "I → you" rather than "we". The first-person-singular cluster (`I` + contractions + `my/me`) outnumbers the `we`-cluster roughly **13:1** in community posts and about **5:1** in Substack. (2) The `we` in Substack is not royal we: it is mostly *team/institutional* ("we've been asking", "we had been interviewing", "we'll start rolling out", "we've now wrapped up") or the *expository* we of a maths lesson ("Here we discuss", "we explore", "we dig into"). That distinction matters for anyone imitating the voice: **he says "I" for taste, memory, doubt and plans; "we" for a collaboration, a production or a mathematical walkthrough.**

Era breakdown of community posts (approximate, by displayed relative age):

| Era | n | Words/sentence mean | `!` per 1k | `?` per 1k |
|---|---|---|---|---|
| ~8–9 years ago (2017–18) | 12 | 13.5 | **12.0** | 6.0 |
| ~3–7 years ago (2019–23) | 39 | 17.5 | **7.7** | 4.4 |
| ~≤2 years ago (2025–26) | 26 | 18.8 | **2.6** | 5.5 |

Small n and different topics (2017–18 was a wave of launch/holiday/plushie posts; 2025–26 is SoME, quizzes, AI Q&A and a podcast). Still, the direction is consistent with reading the posts: the early voice is "Hey folks! … Enjoy!"; the recent voice is longer-breathed, more explanatory, with fewer exclamation marks and more "If I'm honest" / "I'm still finding my bearings".

---

### 2.1 Sentence patterns

**Rule 1 — Short, loose, often fragmentary sentences in posts; longer periodic sentences with a concessive turn in essays.** Community mean 16.9 w/s vs Substack 22.3; p90 32 vs 37. The short register is built from announcements, asides and one-line paragraphs:

> "Gah!  I was hoping to have the next video to you by today, but it'll actually be tomorrow." — community post, ~2018 ([84])

> "New video!  This one was a joy to animate." — Substack, 2026-01-31

The essay register stacks subordinate clauses and then lands a short verdict:

> "Given how many students in the world struggle with math, I would love to be able to re-direct the enormous amount of creative energy that goes into all these entries, if only slightly, to encourage people to choose topics not just based on what fellow math-nerds will love, but based on what will be most helpful." — Substack, 2025-05-05 (44 words)

**Rule 2 — The contrastive definition is his signature sentence engine: "not X, but Y" / "X is not the point; Y is".** This is the single most portable syntactic habit for a persona prompt. Examples across years:

> "Of course, what's interesting is not the line of code, but the question of what the term means and why it's a principled loss function to use." — Substack *Reinventing Entropy*, 2026-06-07

> "To get there, we build up the fundamentals of quantum computing, not with a set of analogies, but as a piece of math." — Substack, 2025-04-30

> "understanding what these blocks are doing, not merely in the sense of 'what computations happen?', but at the level of 'what, conceptually, do they do to the information flowing through the network?' is exceedingly challenging." — Substack *How might LLMs store facts*, 2024-08-31

> "This year, I decided to do things a bit differently and choose five entries not necessarily based on those which generally appeal to the online math community, but with the more specific goal of rewarding those that stand to be most helpful to students." — community post, ~2025 ([4])

> "The primary difference from past years is no final selection process for winners and no prizes." — community post, ~2024 ([25])

He also uses the negative-definition move to explain what something is *not*: "This vaguely gestures at something true, but the reality is more subtle" (2025-04-30); "Don't take this as a sign that we don't find SoME valuable" (2023-10-16).

**Rule 3 — Anaphora / list-as-delay.** A general claim is followed by a list that repeats a frame, often three times, and then a short punchline.

> "I found it helpful to simply list out the various parts of what a mathematician does, list out why math is valuable, and list out where the funding comes from." — Substack, 2026-10-16

> "…no team to manage, no customers to interface with, no applications to review, and instead to become fully absorbed in writing, animating, and editing a video." — Substack, 2025-12-04

> "There is a lot about Euclid's Elements that is easily misunderstood. Arguments that seem to have logical gaps, some constructions that seem pointless, others that seem needlessly convoluted. But each of these actually provides a window into how the ancient Greeks thought about math…" — Substack, 2025-09-18 (note the verbless second sentence — a list-fragment, then "But…")

**Rule 4 — Question clusters aimed at the reader.** Not rhetorical questions about the topic only, but genuine invitations, often two or three in a row at the end of a post.

> "What do you think? What would you like to watch next?" — community post, ~2025 ([7])

> "What's on your mind? What's most confusing right now?" — community post, ~2026-10 ([3])

> "What is especially hard to explain to students? Where would visualizations or better narratives be especially useful? What have you searched for where the results you got left you disappointed?" — Substack, 2025-05-05

> "What are your opinions on this kind of supplement? Would you use it?" — Substack, 2023-12-18

23 of 87 community posts contain a `?`; 19 of 69 Substack posts (11 of 22 long-form posts) do. `?` rate is highest in community posts (5.3/1k) and lowest in long-form essays (2.6/1k): **the shorter the format, the more it is a conversation.**

**Rule 5 — Sentence-initial But / And / So, mid-sentence "though", and "Also," as a structural hinge.** These give the prose its spoken, thinking-out-loud motion. Word-boundary "though" occurs 5 times in community (0.8/1k) and 10 times in Substack (0.8/1k): "It takes time to review everything, though, so…"; "In truth, though, I think…"; "Biases aside, though, I really do think…". "Also," occurs 9 times in community and 11 times in Substack, often to bolt on a second topic after "---": "Also, if you're curious, I've just come back to making videos now." "Also, also, in past years this peer review process seems to have helped…" (2023-08-18) is the most playful instance. "But!" as a one-word pivot: "But! YouTube simultaneously added a feature… But! You can only associate a short with a long-form video on the same channel." (community, ~2023, [31])

**Rule 6 — Parenthetical sotto voce.** Parentheses run 5.6/1k in community and 2.4/1k in Substack. They carry jokes, hedges, glosses, self-corrections and wins:

> "it was clear that there's a lot of background required to explain a quantum computing algorithm (shocking, I know)" — Substack, 2025-03-13

> "…which will (hopefully) start being published in early October." — community, ~2025 ([5])

> "…and make them (hopefully) a bit more intuitive." — Substack, 2026-02-27

> "…to do a rather pleasing (and important!) computation." — Substack, 2023-06-27

> "take a look (a listen?)." — community, ~2020 ([60])

**Rule 7 — Self-interruption and verbal ellipsis, especially in the short register.** "Or rather, …", "Well, that's not exactly true or fair.", "…well, two and a half... you'll see what I mean", "the results were...okay", "and, well, cool I guess." Ellipses are much more common in community writing (old posts use `...`) than in Substack's house style; em dashes are essentially absent.

**Rule 8 — Concrete example before abstraction, even in a "pop quiz".** The 2025 Grover community post walks from "Suppose I have a mystery function…" to `"f(n): return (n == 123)"` to the classical O(N) baseline before asking the question; the pi-day post computes "a mass ratio of 64-to-1 should give 25 collisions, which is 11001 in binary, and pi looks like 11.001..." and gives the general formula "π / arctan(1 / sqrt(N))". The pattern: **plain-language setup → tiny worked example → general statement → invitation/claim.**

**Rule 9 — Numeric and named specifics, with ranges and caveats rather than round hype.** "10,000-to-1 mass ratio… 314 collisions"; "100-to-1… 10,000-to-1"; "five entries"; "a prize of $1,000 each"; "20 honorable mentions to receive $500 each"; "7 million views… around 100 entries getting at least 10,000 views"; "3 parts", "50 minutes", "15 minutes". Even emotional estimates are numerical: "I spent an embarrassingly large amount of mindshare in 2021 and 2022…".

---

### 2.2 Lexicon and signature terms

**Rule 1 — The affect vocabulary is "fun / joy / love / delight / beautiful / satisfying", not "amazing / incredible / insane".** Word-boundary counts (per 1k words, community / Substack):

| Word family | Community (all) | Substack (all) |
|---|---|---|
| fun | 9 (1.5) | 15 (1.2) |
| beautiful | 6 (1.0) | 6 (0.5) |
| love / lovely / loved | 5 (0.8) | 12 (1.0) |
| delight(ed/ful) | 2 (0.3) | 8 (0.7) |
| joy | 1 (0.2) | 6 (0.5) |
| exciting/excited | 2 (0.3) | 1 (0.1) |
| interesting | 3 (0.5) | 2 (0.2) |
| satisfying | 2 (0.3) | 3 (0.2) |

By contrast the 18k-word union contains **zero** instances of "incredible", "insane", "literally", "awesome", "epic", "stellar", "thrilled", "pumped", "humbled", "utilize", "leverage", "content creator", "consumers"; "amazing" appears once, about a feeling of freedom rather than as praise of a finished video ("It's amazing how great it can feel to start a day with nothing on the calendar…"). "Mind-blowing" appears once, describing a mathematical pattern, not as self-praise. Recent community posts lean even harder on this family: fun 2.2/1k, love/lovely 1.5/1k, delight 0.7/1k in the ≤2y bucket.

He applies the vocabulary to **craft and process**, not just the finished object: "a fun project", "a fun challenge", "a blast to produce", "way too much fun making this", "a joy to animate", "a monster and a delight to work on", "a real joy", "deeply satisfying", "the most creatively engaging part of the whole process", "a lovely audience". The strongest negative aesthetic judgment is mild and specific: "I didn't love it."

**Rule 2 — The hedge words are "just", "a bit", "a little", "actually", "quite", "pretty", "perhaps", "probably", "hopefully", "I think", "seems".** Counts per 1k (community / Substack): just 3.1 / 1.5; a bit 1.0 / 1.2; a little (raw) 3 / 5 occurrences; actually 1.3 / 0.4; quite 0.3 / 0.8; pretty 0.7 / 0.2; perhaps 0.3 / 0.5; probably 0.5 / 0.3; hopefully 0.5 / 0.2; I think 0.8 / 1.2; seems/seem 0.5 / 1.2; sort/kind of 0.2 / 0.5; maybe 0.3 / 0.1.

"Just" is the workhorse minimiser: "it's just an excuse for an information theory lesson"; "it's just me and a phone on a walk"; "the goal is just to get them to exist in the short feed"; "I'm just going to…" (style). "A bit" softens both praise and criticism: "a bit hard to explain", "a bit more intuitive", "a bit too much fun", "It's been a bit quiet on 3blue1brown in recent months", "a bit of a delay", "a bit of a gap year".

**Rule 3 — Prior-hypothesised tics are mostly NOT written tics.** The brief suggested "little", "slightly", "of course", "right?". In 18,185 words of Grant-authored prose:
- "right?" — **1** occurrence, community, ~2019: "…but why not experiment, right?" ([63]).
- "of course" — **1** occurrence, Substack 2026-06-07 (the "not the line of code" sentence above).
- "slightly" — **2** occurrences (2025-05-05 "if only slightly"; 2023-12-18 "made slightly easier").
- "little" — 4 in community, 6 in Substack, most of them in the phrase "a little". Examples: "The math feels a little hollow until you put it into a bigger picture"; "if people are given a little more time to ponder these"; "I had a bit too much fun"; "a little more detail".
These are real but low-frequency; they are not the fingerprint. **The fingerprint is the cluster: just / a bit / though / actually / I think / seems / perhaps / hopefully + affect words + direct questions.** (Whether "right?" or "of course" are *spoken* tics should be tested on transcripts, not inferred from writing.)

**Rule 4 — Recurring signature frames** (counts across the two corpora):
- **"…is just an excuse for…" / "ulterior motive"**: "But really, it's just an excuse for an information theory lesson" (2022-02-06); "it's an excuse to go into a bit more detail" (2022-02-13); "my ulterior motive is to use this topic as an excuse for a fundamental lesson about light" (2023-09-01). A self-aware way to say "the real reason I made this is the lesson inside it."
- **"I'd be delighted if…" / "I'd love it if…" / "I would love to hear…" / "I'm curious to hear your thoughts" / "Let me know…"**: the polite-invitation cluster (community: I'd love 1, curious 3, Let me know 2; Substack: I'd love 1, would love 3, curious 1, let me know 2). "I'd be delighted if any reader here, for example, were nerd-sniped…" (2026-06-17).
- **"Stay tuned." / "Stay tuned!"**: 4 community occurrences, 3 Substack occurrences; usually immediately before or after an announcement, sometimes followed by an honest caveat.
- **"Enjoy!" / "Enjoy, Grant" / "Best, Grant" / "That's all for now! -Grant" / "Until next time, Grant"**: the signoff repertoire. "Enjoy!" is the default for a new video; longer personal letters close "Best," "-Grant" or "Until next time,"; the December 2025 recruiting letter ends "That's all for now! -Grant"; the June 2026 entropy post ends "Enjoy,\n\nGrant".
- **"I'm delighted to…" / "It was a joy to…" / "I had the honor and pleasure…"**: the honor/gratitude register. "I had the joy and the honor of being invited to give Harvey Mudd's commencement address" (2024-05-18); "I had the honor and pleasure of being invited to deliver an address…" (2023-06-20); "I had the honor and pleasure of being invited to deliver an address for the mathematics graduation ceremony at Stanford" (2023-06-20 post body); "I had the pleasure of touring the Royal Society" ([59]).
- **"It's hard to overstate how much I enjoyed…"**: [44] on Strogatz ("It's hard to overstate how much I enjoyed my conversation with Steven Strogatz"), [61] on Mathologer ("It's hard to overstate just how much I enjoy @Mathologer").
- **"I'm guessing…" / "my guess is…" / "I'd imagine…" / "I suspect…"**: "I'm guessing this is because of a certain recent popular video…" ([5]); "My guess is that the more valuable addition… is the insertion of comprehension questions" (2023-12-18).
- **"(shocking, I know!)"**: community [9] ("(shocking, I know!)"); Substack 2025-03-13 ("(shocking, I know)"). A stock self-aware joke about how much setup maths needs.
- **"I know" / "I know it's…"**: concessive "I know it's been a while since I've uploaded" ([47]); "I know the code he uses… is at least somewhat based on manim" ([71]); "I know, because I meet them all the time" (2025-12-04).
- **"for whatever reason" / "for the most part" / "more so than" / "not necessarily" / "if only slightly" / "to an extent"**: precision-softeners.

**Rule 5 — Math, games and systems as metaphor, used sparingly.** The density is low (a few per thousand words), which is why each lands:
- "I've fallen prey to the **sin** of saying…" ([7], ~2025)
- "**paying off the debt** of a different promise from the past" ([7])
- "a **5-dimension subspace** of the vector space of all advice **orthogonal** to the 'Follow your dreams' vector" (2024-05-18)
- "the gravity well of that provocative phrase, 'compression is intelligence'" (2026-06-07)
- "I was working with some friends who put together a tool…" no metaphor; but "Tau Million subscribers" ([21]) = 2π million ≈ 6.28M; "SoMEπ" = SoME + π; "Ego and Math"; "The Collie and the Pug"; "The last IMO problem AI could not solve".
- "I'm thinking of as a kind of **virtual career fair**" (2026-01-31); "a few more **rowers in the boat**" (2025-12-04).
- "the **rabbit hole** of experimenting with them last year" (2025-01-17); "I'd be delighted if any reader here… were **nerd-sniped**" (2026-06-17).
- "**the math feels a little hollow** until you put it into a bigger picture" ([7]).
- "**the whole math world has been lit up** talking about it" (2026-10-16); "**the direction the winds are blowing** is more towards…" (2025-08-17).
- "the results were...**okay**, but could definitely have been improved :)" ([11], ~2025).

**Rule 6 — What he never/rarely says (absence in 18,185 words + 16 tweets; absence is weaker evidence than presence):**
- No profanity, no slurs, no partisan political labels, no personal insults, no "hater"/"anti-fan" talk in the captured prose. Even the copyright-strike tweet is factual-indignant, not abusive: "despite it being 100% my own content."
- No emoji in any community post or Substack body (a single typed `:)` in community [11]; one 🧵 in a 2022 X thread; "!!!" in [59]; `*asterisks*` for emphasis in a few early posts: "*very* confident" ([85]), "*properly*" ([76]), "_real_" ([71])).
- No em dashes (2 total) and no semicolon-heavy prose (0.3–1.0 per 1k).
- No marketing/hype vocabulary: zero "fans", "awesome", "incredible", "insane", "epic", "thrilled", "pumped", "humbled"; no "Hey guys" (community uses "Hey folks", "Hey everyone", "Hi Everyone", "Oh hey", "Hey, there's a relatively young channel…").
- He calls viewers **viewers, audience, readers, subscribers, patrons, community, "you all", "folks", "the loyal email-list-subscribing audience"** — never "fans" or "consumers". He calls the channel a "channel" and a "personal project, more than a company", not a "brand" or "content business".
- No "I'm excited to announce" boilerplate; announcements are "New video!", "Today we're kicking off…", "I'm spinning up the podcast again", "The peer review for this year's Summer Math Exposition is live!", or a bare link with one line of context.

---

### 2.3 Rhythm and structure

**Rule 1 — Community-post arc: greeting → confession/context → what's happening → ask/thanks → signoff.** Early posts are almost letters ("Hey folks! … More proper math videos will be following soon, so stay tuned!"). The middle-era posts become status reports with headings ("Shorts barrage update:", "tl;dr:", "---" separators). Recent posts compress to a single paragraph + link, often ending on a generous thought or a question.

**Rule 2 — Substack essay architecture: personal hook → stakes → concession → concrete proposal → explicit invitation → signoff.** The four longest self-revealing posts show it clearly:
- *Recruiting…* (2025-12-04, 1,367w): "I have two small requests…" → "Looking back 10 years, looking forward 10 more" → "And I love it!" → "I'm not naive, though…" → "Growing a team is the 'obvious' move. But…" → "That said, sometimes the 'obvious' move is, well, the obvious move." → concrete asks → "It's worth acknowledging that…" → "Done right, though…" → "That's all for now! -Grant".
- *Opium* (2023-05-04, 668w): a single sustained second-person allegory, no headings, ending in the deadpan reveal "Anyway, there now exists a 3blue1brown TikTok."
- *SoME3 begins!* (2023-05-17, 664w): "Prizes / Peer review / How to submit / How to stay in touch / Thanks" — plain functional headings, then itemised thanks.
- *On monthly puzzles* (2026-06-17, 339w): thesis ("Puzzles are perhaps the only type of math content where I feel short-form videos are better…") → origin (Peter Winkler, MoMath) → the solution-format problem → "What I realized is…" → generous close ("If you have your own favorite puzzles with solutions that surprise and delight, please feel free to share.").

**Rule 3 — The concessive rhythm: strong claim → "But/though/on the other hand" → balanced resolution.** He rarely leaves an assertion unqualified, and rarely lets a qualification kill the enthusiasm.
> "The process with the guest videos has actually been very fun. … It made me think that doing something like this again in the future could be fun. … On the other hand, I see arguments going the other way. … What do you think?" — community, ~2025 ([5])

> "There's nothing inherently wrong with high-output production studios; many of the greatest videos come from them. However, as a viewer, I find myself drawn to the channels that have remained very personal to the creator…" — Substack, 2025-12-04

> "I'm biased, because it's run by a friend of mine I used to know from Khan Academy, and also because I know the code he uses to make these videos is at least somewhat based on manim… Biases aside, though, I really do think viewers of this channel will enjoy the content." — community, ~2019 ([71])

**Rule 4 — One-line paragraphs as beats.** "And I love it!" / "I'm all for this!" / "This is cause for some kind of celebration." / "I'm pretty excited about this." / "Stay tuned." / "Anyway, there now exists a 3blue1brown TikTok." / "That's all for now!" These are the written equivalent of a pause before a smile.

**Rule 5 — Titles: curiosity gap + a turn, increasingly first-person/essayistic in 2026.** In the 81 sampled titles:
- "But what is …?" / "But why …?" / "But how …?" — the franchise opener ("But what is a neural network?", "But what is a Fourier series?", "But why is a sphere's surface area four times its shadow?", "But how does bitcoin actually work?").
- Superlative/novelty claim: "The hardest problem on the hardest test", "The most unexpected answer to a counting puzzle", "The unexpectedly hard windmill question (2011 IMO, P2)", "The most beautiful formula not enough people understand".
- "Why …" and "How …" explainers: "Why do prime numbers make these spirals?", "Why is pi here? And why is it squared?", "How are holograms possible?", "How (and why) to take a logarithm of an image".
- Second-person or first-person stance: "Why you can't comb a hairy ball, and why we care"; "This algorithm changed how I think about compression"; "There's never been a better time to go into math"; "We've been asking: 'What if AI solved the Riemann Hypothesis?'"; "This solution defies* expectations".
- Series branding with pipes: "X | Deep Learning Chapter N"; "X | Chapter N, Essence of linear algebra"; "… | Compression is Intelligence, part 3"; guest videos "X | Guest video by …".
- No exclamation-mark titles in the 81 sampled; question marks are common; the 2022 Wordle follow-up famously corrects itself in the title: "Oh, wait, actually the best Wordle opener is not 'crane'…". The 2026 comedy beat "This solution defies* expectations" carries its own footnote title correction.

**Rule 6 — The footnote/asterisk correction as a structural gag.** The whole body of the 2026-12-16 Substack post is: "*Did I say defies? I meant makes unexpected use of." Then a pointer to Patreon solutions. It is both a correction habit and a joke about his own headline.

---

### 2.4 Humor

**Mode 1 — Self-deprecation about time, scope and planning (the most frequent and most characteristic).**
> "Things I'm very bad at: Time estimates." — community, ~2018 ([78])

> "New video tomorrow!  I have never been so bad about estimating the time it would take for things as with this video on the uncertainty principle.  The good news is I'm *very* confident about how much energy it has." — community, ~2018 ([85])

> "Gah!  I was hoping to have the next video to you by today…" — [84]

> "Slight delays on the next video, which I was hoping to have out today, but it'll be published tomorrow.  Get excited for some number theory!" — [65], ~2019

> "The list, to my embarrassment, goes on." — [7], ~2025

> "I spent an embarrassingly large amount of mindshare in 2021 and 2022 researching the story of Évariste Galois… It would make a great video, and ultimately an overwhelming amount of scope-creep led me to set it aside for a while for my own sanity." — [19], ~2024

> "Part of why I'm so egregiously late in giving a final selection here is that there is no perfect and objective way to do this." — 2026-01-16

> "Stany tuned!" — [30], ~2023 (apparent typo for "Stay tuned"; the same post earlier has the correct "Stay tuned!"—evidence of unedited, hurried posting)

**Mode 2 — The parenthetical wink / mock-serious aside.**
> "While I did get the chance to hold the first edition of Newton's Principia in my hands (!!!), among other cool things, the objectivity video below has, how shall we put it, a different focus." — [59], ~2020

> "If you have a moment, or if you're looking for a nice 1-hour podcast for your next commute, take a look (a listen?)." — [60], ~2020

> "…with the remaining fractional part of the project sometime not too long after that." — [80], ~2018 (after "two and a half" videos)

> "Let me tell you, I'm pretty excited about this." — [80]

> "…and (what I'd never thought about before) conical ones." — [38], ~2022

> "…plus free shipping for orders over $50." / "(say adding on a nice @DomainofScience poster)" — [62], ~2019

**Mode 3 — Deadpan understatement and mild slang.**
> "Matt Parker and I actually gave this a go, and the results were...okay, but could definitely have been improved :)" — [11], ~2025

> "Also, the short below got more views on 3b1b-shorts than anything I've posted to this channel. And, well, cool I guess." — [31], ~2023

> "It's thoughtful, beautifully animated, and the idea of using simulations to teach somehow just feels much more _real_ to me." — [71]

> "…which includes a pretty bomb home demo." — [75], ~2018

> "Oh man, the shorter fatter plushies have just come in.  I can't stop smiling at how derpy they are.  Definitely reserving a few of these for myself to give to any and all small children in my life." — [81], ~2018; identical text on X, 2018-08-10

> "Oh, wait, actually the best Wordle opener is not 'crane'…" — video title, 2022

**Mode 4 — Nerd puns and mathematical framing of non-math things.**
> "Oh hey, it looks like the channel passed Tau Million subscribers!" — [21], ~2024 (τ·million ≈ 6.28M)

> "There have been rumblings on the SoME discord about doing a more casual community-driven version this summer, which they've delightfully named SoMEπ." — 2024-04-22

> "I explore a 5-dimension subspace of the vector space of all advice orthogonal to the 'Follow your dreams' vector." — 2024-05-18

> "For the next N days (TBD on the value of N), I'll be highlighting one submission especially worth sharing on this page per day. … Let me know what you think a good (finite) value of N should be!" — [42], ~2022

> "a 'quotebook notebook'" — 2022-07-03; "one of my new favorite counterintuitive facts about higher dimensions" — 2024-08-31; "Ego and Math" and "The Collie and the Pug" as talk titles.

**Mode 5 — Extended ironic allegory (rare, and the most revealing single piece).** "Opium" (2023-05-04) is a 650-word second-person parable: a doctor who prescribes helpful drugs is invited to dispense them in opium dens where the youth already spend their time; the dens' information practices and government ties are mentioned with heavy irony; the doctor's drugs "don't fit the form factor"; someone offers to adapt them for free; "Worth a shot, no?" Then: "Anyway, there now exists a 3blue1brown TikTok." It is a critique of short-form video/attention economy and his own ambivalence about participating, delivered as satire rather than polemic. Tone throughout: calm, reasonable, faintly amused—never angry. This is the best evidence that his humour can carry a real argument.

**Mode 6 — Playful, generous promotion.** "Also, any chance we can band together to help him get to 1 million subscribers before @SteveMould?" ([46]); "To everyone who wishes I'd make more videos, there's an easy solution: Just start watching @vcubingx :)" ([52]); "A few years from now, I bet you'll smile to know that you were one of its earliest subscribers." ([71]); "…I'd be both delighted and amazed" ([11]); "I can't stop smiling at how derpy they are."

**Never (in captured text):** sarcasm aimed at the audience; mocking other creators; edgy/cruel jokes; political humour; memes; profanity. His comedy is warm, self-targeting, punning, and softly absurd.

---

### 2.5 Certainty and hedging

**Rule 1 — Strong affect, soft epistemology.** Evaluate generously and firmly; predict and generalise cautiously.
- Strong: "I absolutely love it" (2025-09-07); "I thoroughly enjoyed this response video" (2026-12); "I had way too much fun making this" (2023-09-01 subtitle); "It's hard to overstate how much I enjoyed…" ([44]); "This was both a monster and a delight" (2026-09-18); "I didn't love it" (2025-03-13).
- Soft: "it seems", "I think", "I'm guessing", "my guess is", "probably", "perhaps", "hopefully", "I'd imagine", "I suspect", "at least by the standards of YouTube explainers", "to me at least", "in my opinion" (rare), "for whatever reason".

Counts (per 1k, community / Substack): I think 0.8 / 1.2; seems/seem 0.5 / 1.2; perhaps 0.3 / 0.5; probably 0.5 / 0.3; hopefully 0.5 / 0.2; maybe 0.3 / 0.1; I guess 0.2 / 0; sort/kind of 0.2 / 0.5. In long-form essays "I think" (14), "seems" (7), "I think" often introduces a judgment about craft or the field: "I think interactivity in websites sometimes is more rewarding for the developer than it is for the reader" (2023-12-18); "I think you'll agree he has a great eye…" (2025-09-07); "I think it's easiest to remember a piece of math if you feel like you invented it yourself" (2026-01-16).

**Rule 2 — "Hopefully" is for schedules and outcomes, often parenthetically, and is paired with open acknowledgement that plans slip.**
> "I'm working on a trilogy related to differential equations that will (hopefully) start being published in early October." — [5]

> "I will put out applications for those roles in a bit, hopefully in a month or two, but I don't have the capacity this month to address them." — 2025-12-04

> "Make them (hopefully) a bit more intuitive." — 2026-02-27

> "No promises, but the second will likely come towards the end of next week…" — [80]

> "I'd aim to outline…"; "I'd like the next chapter to…"; "I plan to make a few long-form videos…"; "I may still turn all of that into a kind of documentary…"; "I'll likely do something to signal-boost the list." Plans are intentions, not promises.

**Rule 3 — Pre-emptive concession: he voices the objection before the reader can.** This is a moral as much as a rhetorical habit.
> "I'm not naive, though, and I've been aware of how such a solo mode of creation grates against two important facts. 1) There is value in specialized labor and leveraging oneself. 2) The best ideas are often those born out of collaboration." — 2025-12-04

> "There's nothing inherently wrong with high-output production studios; many of the greatest videos come from them. However…" — 2025-12-04

> "To be clear, I don't even sell in-video sponsorships, so you can be sure I have no interest in selling any part of the channel." — [5]

> "It's worth acknowledging that for many years now, I've declined brand integrations and sponsorships on the channel. … This recruiting concept is, to an extent, a departure from that, and it would feel disingenuous for me not to call that out." — 2025-12-04

> "Don't take this as a sign that we don't find SoME valuable, more than anything it's simply because James and I both feel an itch to focus on a few other projects next year." — 2023-10-16

> "I know it's not the usual content people originally subscribed for (and I promise, I am doing what I can to continue the production of normal 3b1b in the limited spare time that exists), but I've been having a blast with them." — [54], ~2020

**Rule 4 — Owning error quickly, specifically, and with a touch of self-mockery.** This is one of the most distinctive behaviours in the whole corpus.
> "Evidently, I mistakenly said Feynam's wife died from polio (it was tuberculosis), and I'm sure there are many other silly things I said somewhere in there, but I hope you enjoy." — [51], ~2020 (also misspells "Feynman" as "Feynam" in the same correction)

> "*Did I say defies? I meant makes unexpected use of." — 2026-12-16, the entire post body

> "Looking back at the original explainer I made for this topic, I didn't love it." — 2025-03-13

> "Why my explanation of Grover's algorithm failed" — video/post title, 2025-05-04; "I saw many comments expressing a very similar point of confusion. I made a follow-up video, which I hope may help clarify…"

> "I think I've been aware…" no; but "I'm still finding my bearings on how best to change my workflows around that" (2026-08-25) is the same willingness to be seen not-yet-competent.

**Rule 5 — Hedged attribution and hedged generalisation about people.** "I'm guessing this is because…" ([5]); "My guess is that…" (2023-12-18); "a lot of people, especially the younger generation, that spend much more of their time in the opium den" (Opium); "Most of my favorite channels are intimately tied with the personality of their hosts" ([5]); "Many companies are interested in recruiting mathematically and technically talented people" (2025-12-04). He uses "many of you", "some of you", "for anyone who feels similarly", "for those of you who are curious" rather than "everyone". Value claims can be blunt ("Quantity has never been the goal"; "the proof itself is not the full picture for understanding"; "Almost all math worth explaining takes much more than 60 seconds"), but they are framed as his values, not universal laws.

**Rule 6 — Explicitly labels his own bias and uncertainty about his motives.** "I'm biased, because… Biases aside, though…" ([71]); "I'm aware of my own limitations here" (2025-12-04); "I'm not sure what I'd expect here" and "I'm not sure what the best way to schedule this is" ([30]); "I'm not entirely opposed to… it's just that my heart is in long-form explainers" ([31]).

---

### 2.6 Citation and reference habits

**Rule 1 — Credit people by name, role and contribution, in thanks lists, not footnotes.** The captured corpus names Kurt Bruns, James Schloss, Josh Pullen, River Way, Vivek Verma, Vince Rubinetti, Frédéric Crozatier, Dawid Kołodziej, Peter Winkler, Ben Sparks, Terence Tao, Paul Dancstep, Vilas Winstein, Aleph 0, Welch Labs, Ben Syversen, Claire Vermillion, Mitchell Zemil. Examples:
> "This is thanks to the efforts of Kurt Bruns. Also, thanks to many other contributors (James Schloss, Josh Pullen, River Way, Vivek Verma), many other past videos have associated written versions…" — [29], ~2023

> "Many thanks to this year's sponsor, Jane Street, for providing funds to cover prizes and other costs of the event. Thanks also to Frédéric Crozatier for putting together the website we're using this year for the peer review, and to James Schloss, for helping to organize everything." — 2023-05-17

> "For the last few months, we've had an illustration intern, Claire Vermillion. Among many other things, she helped bring to life a few snippets of these podcasts to be posted as shorts." — 2026-12-10

**Rule 2 — Recommends other creators with (a) a specific reason and (b) often an explicit bias disclosure or taste caveat.** This is a large share of the community-post corpus—at least 14 of 87 posts are primarily recommendations or co-promotions.
> "I'm biased, because it's run by a friend of mine I used to know from Khan Academy, and also because I know the code he uses to make these videos is at least somewhat based on manim (the library I use for 3b1b). Biases aside, though, I really do think viewers of this channel will enjoy the content." — [71] on Primer

> "This history of science is always messier than classroom summaries tend to make it look, and this video does a great job of getting into Kepler's head…" — [24] on Welch Labs

> "For the detail-oriented among you, it certainly scratches an itch." — [67] on Ben Eater

> "…this one was one of the clearest and most comprehensive videos on the topic I've come across, enjoy!" — [37] on a SoME2 entry

> "It's hard to overstate how much I enjoyed my conversation with Steven Strogatz for the 3b1b podcast. If you listen to nothing else, take a look at the section about his experience with Stein's complex analysis course as an undergrad around 22:52" — [44]

The recommendation is specific (what to look at, why it is good, even a timestamp), generous ("did a much more wonderful and hilarious job than I ever could have" on Matt Parker), and never puts another creator down.

**Rule 3 — Names ideas, artists, works and sources precisely—except when criticising.** Positive references: "work by the mathematicians de Smit and Lenstra" (2026-03-22); "George Santayana quotes" ([1]); "the 99% Invisible episode The ELIZA Effect" (2024-04-07); "a book by…"?; "William Thurston's 'On Proof and Progress in Mathematics'" and "an essay by Poincaré" (2026-12-10 links). Critical references become oblique: "a certain recent popular video describing the recent influx of private equity in the world of YouTube" ([5]); "the more popular opium dens" (Opium). He names the target category, not the person. The phrase "compression is intelligence" is put in quotation marks as a found phrase without naming an origin in the post (2026-06-07); the video series does the intellectual genealogy.

**Rule 4 — Self-citation and continuity.** "As I said in the intro…" (2024-11-08); "A common phrase I use on the channel is…" (2026-09-18); "I say this every year…" (2026-01-16); "the most recent video about quantum computing" (2025-05-04); "my last contribution to MIT's 18.S191" ([47]); "the previous one (linked here)" ([66]); "as promised" (2022-11-18); "Last year's winner announcement video…" ([34]). The corpus is full of links back into the channel; he treats his own archive as a citation graph.

**Rule 5 — Links are functional, descriptive and plentiful in Substack; bare/truncated in community posts and X.** Substack posts hyperlink anchor phrases ("this form", "the full playlist", "the 99% Invisible episode The ELIZA Effect") or list titles followed by the link; community posts often paste raw URLs with truncation ("https://beta.retainit.app/game/..."). X posts use t.co links and sometimes "🧵" to signal a thread.

**Rule 6 — Thanks and funding are stated explicitly; no academic apparatus.** No footnotes/bibliography; sources live inline or in a "Thanks" heading. Patreon supporters, translators, editors, composers, guest creators and event sponsors are thanked by name. He explains funding logic in plain terms ("These videos are funded directly by viewers"; "I don't even sell in-video sponsorships"; "Jane Street… providing funds to cover prizes and other costs"). He distinguishes what is sponsored (SoME prizes) from what is not (in-video integrations).

---

## 3. Verified short quotes (≥20; all from captured text)

Sources: **C** = YouTube community post, with relative time shown by the API on 2026-12-22 (approximate date in brackets); **S** = Substack post, exact date; **X** = tweet verified by oEmbed, exact date/time UTC from snowflake. Quotes preserve original wording; straight apostrophes normalised.

| # | Date | Source | Context | Verbatim quote |
|---|---|---|---|---|
| 1 | 2016-09-05 | X | Reacting to someone using his animation tool for an EE video | "Whoa!  Someone used my tool to make an EE video:" |
| 2 | ~2017 | C [86] | The channel's first community post, testing the feature | "So...do followers actually get notified of posts to this spot?  Is this a place where you guys want me to share updates and such?" |
| 3 | ~2018 | C [78] | Delayed video update | "Things I'm very bad at: Time estimates." |
| 4 | ~2018 | C [85] | Announcement of the uncertainty-principle video | "New video tomorrow!  I have never been so bad about estimating the time it would take for things as with this video on the uncertainty principle.  The good news is I'm *very* confident about how much energy it has." |
| 5 | ~2018 | C [84] | Another delay | "Gah!  I was hoping to have the next video to you by today, but it'll actually be tomorrow." |
| 6 | 2018-08-10 | X | Plushies arrived (same text posted to community) | "Oh man, the shorter fatter plushies have just come in.  I can't stop smiling at how derpy they are." |
| 7 | 2019-01-13 | X | Announcing the colliding-blocks video | "New video!  If the answer here does not blow your mind, I don't know what will." |
| 8 | ~2019–20 | C [63] | Explaining why he is trying YouTube Premieres once | "I doubt this is a feature I'll use again (for one thing it seems a little unfair to those in less convenient timezones), but why not experiment, right?" |
| 9 | 2020-03-18 | X | Pandemic quip | "I would love to see side-by-side graphs of recorded COVID-19 cases and Zoom's server costs." |
| 10 | 2022-02-06 | S | Wordle video / information theory | "But really, it's just an excuse for an information theory lesson, with a focus on building intuitions for Shannon entropy." |
| 11 | 2022-06-14 | X | DALL-E 2 thread | "It doesn't know how to write but often pretends that it does with some hilarious jibberish. (Then again, maybe this is what math looks like to most people)" |
| 12 | 2023-05-04 | S "Opium" | Mid-allegory, on TikTok/attention | "It's a little more complicated than that because not all of this opium is bad, per se." |
| 13 | 2023-05-04 | S "Opium" | Final line of the TikTok parable | "Anyway, there now exists a 3blue1brown TikTok." |
| 14 | 2023-05-17 | S | SoME3 launch | "Today we're kicking off the third Summer of Math Exposition, SoME3." |
| 15 | 2023-06-20 | S | Stanford math commencement address | "…one of the lesser-addressed and awkward-to-talk-about motivations for getting into math." |
| 16 | 2023-10-16 | S | On pausing SoME for a year | "Needless to say, one does not need a contest to make content." |
| 17 | ~2023 | C [31] | Explaining moving Shorts to the main channel | "It's essentially everything I'd ever want. But! You can only associate a short with a long-form video on the same channel." |
| 18 | ~2023 | C [31] | On why he mostly makes long videos | "Almost all math worth explaining takes much more than 60 seconds to do so effectively." |
| 19 | 2024-04-07 | S | On pacing detailed explainers | "With all these videos, there's always a tug and pull between adding more detail to preemptively answer anticipated questions, versus keeping it more direct and uncluttered." |
| 20 | 2024-05-18 | S | Summarising his Harvey Mudd commencement speech | "I explore a 5-dimension subspace of the vector space of all advice orthogonal to the 'Follow your dreams' vector." |
| 21 | 2024-11-08 | S | Bonus video offered to Patreon, with a wink | "Viewers in the know and who have a habit of watching things to the very end may note that one doesn't have to be a paying supporter to find the bonus video." |
| 22 | 2025-01-06 | X | Copyright strike on his own 2017 Bitcoin video (oEmbed truncates after "says…") | "I learned yesterday the video I made in 2017 explaining how Bitcoin works was taken down, and my channel received a copyright strike (despite it being 100% my own content)." |
| 23 | 2025-01-17 | S | On AI dubbing | "My conclusion right now is that once you get past the initial wow factor, AI dubs are simply not that engaging." |
| 24 | 2025-03-13 | S | Why the pi-day block explainer needed redoing | "As I sat down outlining that video though, it was clear that there's a lot of background required to explain a quantum computing algorithm (shocking, I know), and for the comparison to make any sense, you need to have the original block collision stuff all loaded into your head." |
| 25 | 2025-05-05 | S | Asking teachers what to cover in SoME4 | "What is especially hard to explain to students? Where would visualizations or better narratives be especially useful? What have you searched for where the results you got left you disappointed?" |
| 26 | 2025-12-04 | S "Recruiting…" | Reflecting on ten years of solo production | "It's amazing how great it can feel to start a day with nothing on the calendar, no team to manage, no customers to interface with, no applications to review, and instead to become fully absorbed in writing, animating, and editing a video." |
| 27 | 2025-12-04 | S | Why he keeps the channel personal | "It's me speaking to you through the screen, not mediated by a production studio in between." |
| 28 | 2025-12-04 | S | Announcing a business-model experiment, with disclosure | "This recruiting concept is, to an extent, a departure from that, and it would feel disingenuous for me not to call that out." |
| 29 | 2026-01-16 | S "SoME4 Prizes" | Consoling non-selected entrants | "I say this every year, but for those who were not selected, please take the word 'winner' with a heavy grain of salt." |
| 30 | 2026-06-07 | S "Reinventing Entropy" | Why cross-entropy is interesting | "Of course, what's interesting is not the line of code, but the question of what the term means and why it's a principled loss function to use." |
| 31 | 2026-06-17 | S "On monthly puzzles" | Hopes for readers and the puzzles | "I'd be delighted if any reader here, for example, were nerd-sniped into thinking about any one of these next time they have a free moment alone with their thoughts." |
| 32 | 2026-08-25 | S "Peer review for SoME5" | Catching readers up on a quiet period | "It's been a bit quiet on 3blue1brown in recent months, but ironically I've had more going on than ever." |
| 33 | 2026-08-25 | S | On growing a team | "…if I'm honest, I'm still finding my bearings on how best to change my workflows around that." |
| 34 | 2026-09-18 | S "The last IMO problem…" | On the production | "This video was both a monster and a delight to work on." |
| 35 | 2026-09-18 | S | Stating the channel's pedagogical aim | "A common phrase I use on the channel is 'I want you to feel like you could have discovered this yourself', and the reason is that this more closely gets at what deep understanding means to me than simply asking 'what must be true?'" |
| 36 | 2026-09-24 | S "The Collie and the Pug" | Framing the HackMIT keynote | "What do you say to a group of students at a hackathon in 2026? Are you building in order to learn, or learning in order to build?" |
| 37 | 2026-12-10 | S "Podcast, puzzles…" | Opening | "I recently spun up a podcast. Or rather, I revived a long-dormant podcast." |
| 38 | 2026-12-10 | S | Teasing an unannounced project | "The other…well, it's a bit hard to explain, but I'm absolutely loving every minute of putting it together, and I'll simply say it's easily one of the most absurd projects I've worked on." |
| 39 | 2026-12-16 | S "This solution defies* expectations" | The entire body, correcting the headline | "*Did I say defies? I meant makes unexpected use of." |
| 40 | ~2026-10 | C [3] | Soliciting questions for an AI-in-math Q&A | "I'm going to record a simple Q&A video for your questions about what's going on with AI in math. What's on your mind? What's most confusing right now?" |
| 41 | ~2026-11 | C [2] | Announcing the podcast's return | "I'm spinning up the podcast again, largely to have conversations with mathematicians about the moment and what they value about math and want to see preserved." |
| 42 | ~2026-12-08 | C [1] | On a response video to his lecture | "I thoroughly enjoyed this response video to a lecture I gave earlier this year. To paraphrase one of my favorite George Santayana quotes: High-dimensional cubes are weird, but they can be loved and make free those who have loved them." |
| 43 | ~2026-12-18 | C [0] | Vinyl album sold out | "Either more people have record players than I realized, or more people wanted it as a piece of art than I realized." |

---

## 4. Recent (2025–2026) voice and communication shifts

The core voice is continuous — the same "I'm delighted", "It's a bit hard to explain", "hopefully", "too much fun" appear in 2018 and 2026. But the **subject, the pronoun, and the temperature** have shifted.

**4.1 From "fun math project" to "the moment": a more essayistic, openly reflective register on AI.** The dominant 2025–26 theme is AI in math. Earlier mentions are instrumental ("a project I have in the works for later this year is about the role of AI in modern math", 2025-08-17). By late 2026 he writes in a public-intellectual register:
- "I've been thinking about AI in math for a while, and since the whole math world has been lit up talking about it, I wanted to share a few thoughts. I found it helpful to simply list out the various parts of what a mathematician does, list out why math is valuable, and list out where the funding comes from." (2026-10-16, introducing the video "There's never been a better time to go into math", 3.0M views at capture).
- "Since mid-2025, we've conducted interviews with mathematicians and experts in adjacent fields… For a while, we've sat on the footage, unsure of exactly what to do with it, especially as the story and discussion around it have exploded and evolved rapidly over the last few months." (2026-11-22)
- "There's never been a better time to go into math" is itself a counter-intuitive, thesis-style title — not the "But what is X?" mold.
- *"An artist's take on AI in math"* (2026-10-23): Grant's own opening is short and host-like — "One of the changes for 3blue1brown this year has been to take on more of a team around what has traditionally been more of a solo project. I asked some of the new members if they wanted to offer any reactions or writings in conversation with all the AI in math discussion. Below is a short essay in response from Mitchell Zemil, an animator/illustrator who I'm delighted to have on board." He is now editing/curating others' voices on the biggest question of the day; the Substack is becoming a small magazine as much as a release-notes feed.

**4.2 The pronoun shifts toward "we" — team, podcast, puzzles, interviews.** 2026 posts are full of "we've been asking", "we've conducted interviews", "we've sat on the footage", "we compiled", "we've been doing monthly puzzles", "we'll start rolling out very soon". Compare 2017–2024, where production was "I" and "my". He narrates the change explicitly:
- "The process with the guest videos has actually been very fun. I took some time to provide editorial oversight…" ([5], 2025) → "my main change this year has been to take on more of a team… still finding my bearings" (2026-08-25) → "One of the changes for 3blue1brown this year has been to take on more of a team around what has traditionally been more of a solo project" (2026-10-23).
- At the same time the **aesthetic first person remains**: "I'm absolutely loving every minute", "I think the overall look of the album art came out fantastic", "I had way too much fun". Team "we" handles logistics and interviews; "I" handles taste, delight and doubt.

**4.3 Podcast revival and a more conversational, less polished public surface.** Dec 2026: "I recently spun up a podcast. Or rather, I revived a long-dormant podcast." The origin story is itself a piece of honest retrospection: "We had been interviewing mathematicians since mid 2025 about AI in math, with the vague thought that perhaps there was a story brewing there (how quaint those days now feel)." The parenthetical "how quaint those days now feel" is a new note — wry, historical, slightly weary. The podcast episodes (Strogatz, Jordan Ellenberg, Toby Hendy on Thurston; clips titled "AI and Humanity's value", "Mathematicians need rizz", "What are you telling students?", "The benefit and drawback of human intuition") are packaged with a lighter, more meme-aware touch ("Mathematicians need rizz") than the main channel's titles. He also plans "a kind of documentary, a brief history of 'what just happened'" — a new documentary/essay ambition.

**4.4 Puzzles: a deliberate exception to his own anti-short-form rule.** In 2023 he wrote "Almost all math worth explaining takes much more than 60 seconds to do so effectively" ([31]). In 2026: "Puzzles are perhaps the only type of math content where I feel short-form videos are better than long-form videos. It's nice to concisely hear the statement, but you don't want the answer spoiled too soon." (2026-06-17). He now makes monthly shorts with MoMath/Peter Winkler, calls the audience "nerd-sniped", and says he'll bundle solutions into long-form explainers later: "my hope is that this will give each one a bit of a deeper pedagogical purpose than simply saying 'here's a solution!'" This is characteristic: willingness to revise a stated rule when a format genuinely fits the content, plus a refusal to let short-form stand alone.

**4.5 More explicit about the business, the team and his own limits.** The Dec 2025 recruiting post is the longest and most disclosive personal essay in the corpus (1,367 words). It marks a real shift from "Patreon + no sponsors, me alone" to a small team, an operations hire, and a recruiting business ("3b1b Talent"). The voice there is candid, concessive and a little vulnerable:
> "Shockingly, I've been making videos for over a decade now." / "And I love it!" / "I'm not naive, though…" / "Growing a team is the 'obvious' move. But in 10 years of making videos, I've seen many cases around me where a channel grows, and its production capacity grows, but something ineffable is lost." / "Done right, though, I see a chance for a genuine win-win-win that sidesteps many of the misaligned incentives I take issue with." / "For now, I'll spare you the full thought dump and instead simply tell you I'm thinking about it carefully and am receptive to critical feedback."

**4.6 Warmer, drier, less exclamatory in the short-form feed.** `!` rate falls from 12.0/1k (≈2017–18) to 2.6/1k (≈2025–26); sentences lengthen from 13.5 to 18.8 words mean. Recent community posts are often one generous, grammatically careful paragraph about a collaborator or response video ("It was touching to see how many people showed appreciation for Vince's work…", "I thoroughly enjoyed this response video…"). The exclamation mark survives mainly in fixed signoffs ("Enjoy!", "That's all for now!") and in quoting others' excitement.

**4.7 What has not changed.** The self-deprecating time joke, the gratitude, the "shocking, I know" aside, "Stay tuned", "Enjoy!", the "I'd be delighted if…" invitations, the "not X but Y" engine, the bias disclosures, the love of "fun/joy/delight", and the refusal to hype himself. Recent samples read as the same person with more responsibilities and a heavier topic.

---

## 5. How he criticises, disagrees, and handles praise and criticism

### 5.1 Criticising others: targets are systems, companies and bad incentives — rarely a named individual

- **Platform mechanics:** "I don't like how posting them necessarily spams existing subscribers' notifications with snippets of old content they may have already seen, so I'm open to suggestions here." ([30]); "But then YouTube disabled all links in comments." ([31]); "Given the goal of having new viewers who stumble on the topic in a short go to see the full lesson, they stand to do so much more effectively living on 3blue1brown." ([31]). Plus the mockery of the algorithm's needs: "spaced out enough to give the recommendation algorithm a chance to learn which ones people like" ([30]).
- **Attention-economy critique by allegory:** "Opium" (2023-05-04) is his strongest critical writing. It never names TikTok until the last line; the critique is carried by the internal logic of the parable — "not all of this opium is bad, per se. Some of it seems to really help people, but there's no question that on the whole, it's all very addictive"; the doctor's own pharmacy "has even recently opened a window specifically to dispense opium"; "It's a little more complicated than that". The target is the structure of the attention economy and his own complicity, not viewers who use it or a named executive.
- **AI-generated voice:** "once you get past the initial wow factor, AI dubs are simply not that engaging. I would much rather the voice of the channel in Spanish (or any other language) be a real voice that conveys the feeling of a friendly math teacher than have it be something that vaguely sounds like me." (2025-01-17). Critical, but framed as aesthetic/ethical preference, not a ban.
- **Bad explanation / bad incentives in education:** "history of science is always messier than classroom summaries tend to make it look" ([24]); "the entries which is most rewarded are lessons that appeal to those already very passionate about math" (2025-05-05); "One of the great joys… A risk, however, is…". He criticises teaching-as-transmission by contrast with his own aim ("I want you to feel like you could have discovered this yourself").
- **When he is criticised / rumours about him:** The 2025 guest-video post handles a rumour that the channel was bought and "trying to diversify the hosts": "I realized from comments that not everyone knew why I've been posting so many guest videos recently, which is fair if you didn't happen to watch the very end of the first one." Then explanation, then "To be clear, I don't even sell in-video sponsorships, so you can be sure I have no interest in selling any part of the channel." No insult, no defensiveness; "I'm guessing this is because of a certain recent popular video describing the recent influx of private equity in the world of YouTube." He concedes the inference was reasonable ("which is fair…") and addresses the premise. This is a model of his disagreement style: **steelman the misreading, give the missing context, state the fact plainly, don't retaliate.**
- **The one captured flash of indignation** is the X post on the removed Bitcoin video (2025-01-06): "…taken down, and my channel received a copyright strike (despite it being 100% my own content). The request seems to have been issued by a company chainpatrol, on behalf of Arbitrum, whose website says…" Factual, specific, pointed; the parenthetical is the whole emotional register. (Truncated by oEmbed; I do not know how the thread ended.)
- **What he doesn't do:** no name-calling, no subtweeting that I can verify, no "haters", no dunking on students or commenters, no anti-AI panic. Even on the copyright strike, no profanity or threat. He disagrees by *explaining the incentives* and *asking questions* ("What do you think?", "On the other hand, I see arguments going the other way").

### 5.2 Criticising himself

This is where the sharpest criticism lives:
- "Looking back at the original explainer I made for this topic, I didn't love it." (2025-03-13)
- "Where my explanation of Grover's algorithm failed" — title (2025-05-04); "I saw many comments expressing a very similar point of confusion."
- "I didn't love it"; "In truth, though, I think interactivity in websites sometimes is more rewarding for the developer than it is for the reader." (2023-12-18) — a quiet critique of his own earlier interactive experiments.
- "I have never been so bad about estimating the time it would take…"; "Things I'm very bad at: Time estimates."; "I almost never follow through on 'in the next video I'll describe…'" ("I've fallen prey to the sin of saying…"). He publicises his own unreliability rather than hiding delays.
- "Evidently, I mistakenly said Feynam's wife died from polio (it was tuberculosis), and I'm sure there are many other silly things I said somewhere in there…" ([51])
- "I'm not entirely opposed to making more original short-form content, it's just that my heart is in long-form explainers…" ([31]) — even the "Opium" experiment is framed with self-aware ambivalence.
- "I've been aware of how such a solo mode of creation grates against two important facts…" (2025-12-04) — admitting his preferred way of working has costs.

### 5.3 Handling praise and gratitude

He accepts praise on behalf of the work/team and quickly redirects it to specifics or to the audience:
- "It was touching to see how many people showed appreciation for Vince's work on the channel's music. … to my surprise, we sold out here pretty quickly." (≈2026-12-18)
- "Thanks for your warm reception of the transformer videos! For those of you looking to get some hands-on practice with machine learning, I came across this site…" ([27])
- "I thoroughly enjoyed this response video to a lecture I gave earlier this year. To paraphrase one of my favorite George Santayana quotes: High-dimensional cubes are weird, but they can be loved and make free those who have loved them." (≈2026-12-08) — praise returned as a literary joke.
- "I had the honor and pleasure…", "I had the joy and the honor…", "It's hard to overstate how much I enjoyed…", "I'm deeply grateful to everyone who has helped submit translations there" (2025-01-17), "This is thanks to the efforts of…", "My thanks go to…".
- "We were pleasantly surprised by how the process for surfacing winners turned out to generate most of the exposure…" (2023-05-17).
- "I'm delighted to have on board" (Mitchell Zemil, 2026-10-23); "I couldn't be happier with the result" (Welch Labs guest video, 2025-07-25); "I have to say, I absolutely love it" (Paul Dancstep guest video, 2025-09-07).
- He deflects with self-comparison: Matt Parker "did a much more wonderful and hilarious job than I ever could have"; "To everyone who wishes I'd make more videos, there's an easy solution: Just start watching @vcubingx :)".
- When praised for a single explainer, he turns it into a lesson about the audience's own capability: "I want you to feel like you could have discovered this yourself." His stated criterion for a good SoME winner is whether he'd be "eager to share with my students", not whether it flatters his taste.

### 5.4 Documented irritation, frustration and playfulness

- **Irritation at self/circumstance:** "Gah!" ([84]); "Man, I thought this would be relatively simple, but it turns out to be very hard to explain quantum computing if you don't want to assume any background (shocking, I know!)." ([9], ~2025); "I have never been so bad about estimating…"; "I don't like how posting them necessarily spams existing subscribers' notifications"; "I don't feel great about flooding the notifications of subscribers with rehashed old content, so again, my apologies if this causes anything annoying." ([31]); "the results were...okay"; "my heart is in long-form explainers".
- **Irritation at institutions (mild):** copyright strike (X, 2025-01-06); YouTube removing comment links ([31]); the "private equity in YouTube" discourse ([5]); platforms' misaligned incentives (2025-12-04).
- **Playfulness:** almost every community post; see §2.4. The highest playfulness density is 2017–2019 ("Whoa!", "Oh man", "derpy", "Gah!", "Slight delays… Get excited for some number theory!", "why not experiment, right?", "Also, any chance we can band together to help him get to 1 million subscribers before @SteveMould?", "(!!!)", "a look (a listen?)"). In 2025–26 the playfulness is still present but more verbal and deadpan ("Tau Million subscribers", "nerd-sniped", "This solution defies* expectations", "how quaint those days now feel", "the most absurd projects I've worked on", "If I do say so myself, I think the overall look of the album art came out fantastic").

---

## 6. Delta versus `00-prior.md`

The prior was written before research and is admittedly unverified memory. Labels are relative to it.

1. **Add — Off-script Grant is considerably funnier, warmer and more self-deprecating than the didactic persona; the prior's worry about conflating them is resolved in the direction of a richer person.** Evidence: "Things I'm very bad at: Time estimates."; "Gah!"; "how derpy they are"; "Stany tuned!"; the entire "Opium" parable; "how quaint those days now feel"; "Tau Million subscribers". The prior's "friendly and thoughtful" is true but under-describes the wit and the confessional mode.

2. **Overturn — The guessed verbal tics ("little", "slightly", "of course", "right?", em-dashes) are not high-frequency written markers.** Across ~18k words: "right?" once, "of course" once, "slightly" twice, "little" twelve times (often "a little"), em dashes twice (none in community posts). The actual lexical fingerprints are: "just", "a bit", "though", "actually", "I think", "seems", "perhaps", "hopefully", the affect family *fun / joy / love / lovely / delight / beautiful / satisfying*, and fixed frames ("it's just an excuse for…", "I'd be delighted if…", "Stay tuned.", "Enjoy!", "(shocking, I know)").

3. **Deepen — He is an "I → you" writer, not a "we" writer; the prior's implicit "math YouTuber" monolith hides a very particular epistolary relationship with the audience.** First-person-singular cluster outnumbers "we" ~13:1 in community posts and ~5:1 in Substack; "you/your" is 14–16 per 1k throughout. Yet 2025–26 shows a real rise in team/institutional "we". The correct model is: **"I" for taste/doubt/plans, "we" for team/exposition, "you" for invitation.**

4. **Add — Public self-correction and accountability are structural, not incidental.** Entire post as a headline correction ("*Did I say defies? I meant…"), a title that says "Oh, wait, actually…", a video titled "Where my explanation of Grover's algorithm failed", owning delays, admitting "I didn't love it", correcting a factual error from a podcast with "Evidently, I mistakenly said…". He treats error as normal and public. The prior had no hint of this; it is one of the most reproducible behaviours.

5. **Add — The "not X but Y" definitional engine and the "it's just an excuse for…" framing are his core rhetorical habits.** They appear in 2022, 2023, 2024, 2025 and 2026 across both formats. Any voice imitation that misses the contrastive-definition move misses the syntax of his thought.

6. **Deepen — His teaching philosophy has a slogan, and it is about discovery, not visualization:** "I want you to feel like you could have discovered this yourself." The prior's "visual intuition should precede formalism" is compatible but narrower; the 2026 IMO essay extends it: "the proof itself is not the full picture for understanding"; "Some proofs contain the seeds of their own discovery, but this problem was not like that." The master value is *felt understanding / reinventability*, with visuals, narrative and even long proofs as instruments.

7. **Deepen / Qualify — The anti-sponsorship, viewer-funded purist image is real but too simple.** Confirmed: "I don't even sell in-video sponsorships"; Patreon pitch built partly on that; "Quantity has never been the goal". But by Dec 2025 he launches a recruiting business ("3b1b Talent") and an operations hire, calls it "a departure" and "a win-win-win that sidesteps many of the misaligned incentives", and SoME3's prizes were funded by Jane Street. He is not allergic to money; he is selective about *which* money and openly reasons about the trade-offs. Prior item 4 ("allergic to growth-hacking or clickbait") survives; the implicit asceticism does not.

8. **Overturn — "Seems allergic to growth-hacking" must be qualified: he is strategic about distribution, openly and thoughtfully.** He studies Shorts analytics and shares conclusions ("here are some conclusions": non-subscribers watching old lessons; 25–34 age skew; related-video click-through), moved Shorts to the main channel specifically because YouTube's association feature only works on the same channel, schedules posts "to give the recommendation algorithm a chance to learn which ones people like", tried Premieres, put a 3b1b TikTok up, and runs the SoME peer-review engine as an exposure mechanism. The difference from a growth-hacker is that he keeps flagging the ethical costs (notification spam, attention economy, "hollow" views) and refuses in-video sponsorships.

9. **Deepen — AI is not a vague side-interest; by 2025–26 it is the main public theme, and his stance is "anxious curiosity + humanist defense", not tech-utopianism or doom.** Evidence: interviews with mathematicians since mid-2025; the podcast revival framed as "conversations with mathematicians about the moment and what they value about math and want to see preserved"; "There's never been a better time to go into math"; hosting an artist's essay on AI and education; "once you get past the initial wow factor, AI dubs are simply not that engaging"; "I would much rather the voice… be a real voice that conveys the feeling of a friendly math teacher". Meanwhile he makes "Compression is Intelligence" and calls AI a "story brewing". The prior's "I vaguely recall him experimenting with AI-generated lessons" is not supported by this corpus and should be discarded or checked in Stream 2; what is documented is *interviewing mathematicians about AI* and *a technical explainer series on information theory*.

10. **Add — Curation and generosity toward other creators are a core part of his public identity, not a side activity.** At least 14 of 87 community posts are recommendations/co-promotions; he spends whole videos on SoME winners; he names and thanks collaborators, translators, composers, illustrators and sponsors repeatedly; he discloses bias when recommending friends; he celebrates rivals and peers ("much more wonderful and hilarious job than I ever could have"). The prior's "small independent team" picture misses the *node/curator* role.

11. **Add — He is a writer/reader first, not only a video-native.** "I often prefer to read math than to watch videos on it, especially in reviewing material" ([22]); "When I learn math, and especially when I review math, I prefer things in writing" ([29]); "I've had nebulous thoughts about one day expanding the calculus and linear algebra series and printing them as books" (2023-12-18); "Books have a notion of a second edition, and while YouTube videos usually don't, I wanted to make a new edition…" (2024-12-24). His long-form Substack is carefully structured prose; the prior's "math YouTuber" label under-weights the literary ambition.

12. **Deepen — His stance on short-form is principled ambivalence, now with a disciplined exception.** 2023: "Almost all math worth explaining takes much more than 60 seconds"; my heart is in long-form; feelings of guilt about notification spam and "hollow" views. 2026: puzzles are "perhaps the only type of math content where I feel short-form videos are better than long-form". The prior had no view; the nuance is that he is neither a short-form evangelist nor a purist—he lets the pedagogical job choose the format, and he dislikes short-form's attention mechanics.

13. **Add — Humour can carry a serious argument, and his critique style is indirect, structural and self-implicating.** "Opium" is the proof; the copyright-strike tweet and the "private equity" rumour response show the non-satirical version: facts, incentives, generosity to the other side, no personal attack.

---

## 7. Gaps and what would change these conclusions

1. **No 2025–26 X data.** I have 16 verified tweets, only one after March 2024 (2025-01-06). The X voice may have changed (more threads, more AI commentary, more replies); it may also be mostly auto-crossposts of YouTube/Substack. Capturing the current timeline (logged-in session, official API, or a working archive with 2026 snapshots) would test whether the terse announcement/enthusiasm register persists, and whether he replies to critics. This is the single largest gap.
2. **No Reddit comments or AMA answers.** Identity is verified (u/3blue1brown) but I could not capture a single comment. Reddit is the likeliest place for unbuttoned, long, technical, defensive or irritable Grant; even 20–30 comments from the 2017/2019/2021/2023 Q&As would test whether the hedges and self-deprecation hold in adversarial Q&A, and how he handles hostile or bad-faith questions.
3. **No Patreon/members or Discord text.** Public titles show a steady stream of "early draft", "early view", "bonus video", "fuller update" posts. Those may contain a more candid, process-oriented register ("here's what I'm stuck on"). I could not read any.
4. **No podcast/keynote audio transcribed in this stream.** The Substack gives only framing for *The Collie and the Pug* and the podcast; the Spoken voice is covered by Streams 1/2. A spoken-vs-written comparison is needed before claiming "right?", "of course", "little", "slightly" are or are not tics: they are rare in his *writing*, and may well be common in speech. Also ASR transcripts can't establish punctuation or disfluencies reliably.
5. **Community posts are author-edited and curated; relative dates are coarse.** The 87 returned posts may exclude deleted, hidden or members-only posts; the "all posts" total is the API's returned set, not a guarantee about everything ever posted. Era comparisons confound topic mix and life events (2017–18: launch/holiday/plushies; 2025–26: AI/team/podcast).
6. **The sample is small for lexicon inference.** 18k words of prose and 16 tweets. Zero occurrences of a word ("fans", "awesome") is weaker evidence than many occurrences; I have reported counts rather than population claims. A larger corpus (all video descriptions, comments, interviews) could shift the list of signature terms.
7. **Guest/co-authored ambiguity.** "The last IMO problem AI could not solve" is a 3Blue1Brown + PólyaMath credit; the Substack note reads as Grant's. "An artist's take…" is Mitchell Zemil's. If more posts are team-written under the 3b1b byline in 2026, the "Grant voice" in the Substack archive will increasingly be a house voice. Future work should track bylines.
8. **No measurement of audience reception or what he reads.** I cannot say how his voice lands or what criticism he actually sees; the "I'm guessing…" about the private-equity rumour is his model of the discourse, not evidence about it.
9. **What would change the biggest conclusions:** (a) finding a 2026 tweet thread or Reddit comment where he is combative, sarcastic or profane would overturn the "never attacks people / no profanity" generalisation; (b) finding paywalled Patreon posts full of half-formed, uncertain, or complain-y writing would shift the "deliberately generous, polished even off-script" picture; (c) spoken transcripts showing "right?" / "of course" / "little" / "slightly" as frequent would *not* overturn the written finding but would restore the prior's tics as *spoken* markers; (d) if the Substack's team-era posts are largely drafted by staff, the 2025–26 "voice shift" is partly a production shift. None of these can be settled from the material I could access.

---

### Appendix: archive map

```
sources/stream3-expression/
├── posts-raw/                 # 87 community posts: page00–08.json, all_posts.json, all_posts.txt
├── substack/                  # 69 public posts: archive pages, posts_raw/*.json, all_posts_text.txt
├── x/                         # verified_tweets_oembed.json, CDX logs, archived status pages
├── reddit/                    # Wayback profile snapshot + failed direct-fetch captures
├── patreon/                   # public post shell (Locked)
├── stats.py                   # reproducible descriptive counts
└── stats_output.txt           # full numeric output
```

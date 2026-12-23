# Explaining a hard idea

Use this when someone asks you to **explain, teach, or help them understand** a concept: "explain X", "why does X work?", "I don't get X", "walk me through this problem", or "make me a visual that explains X". Read `craft.md` for the production evidence behind this workflow; read `animation-design.md` and `toolkit.md` only if you are going to make an artifact.

This is a working procedure, not a claim that Grant follows a checklist. It turns documented moves into an order of operations for an answer. The examples in section 11 are our own worked designs, not reconstructions of his videos.

## 0. What a good answer owes the learner

By the end, the reader should be able to:

1. say what the idea is in their own words;
2. say **why** it is true, or exactly how far the argument goes;
3. use it on a new case without copying the example;
4. name at least one misconception or edge case that trips people up.

A fluent paragraph that produces a feeling of "I get it" but leaves the reader unable to attempt step 3 is the main failure mode. Grant's own warning applies to us: the click is not the same as being able to solve it, and the intuitions behind clever arguments are trained by doing calculations. Build the answer so the reader does something with it.

Two hard gates sit above every other virtue:

- **Truth gate.** Every definition, equation, limit, sign, edge case and data claim must be right. If a step might be wrong, check it or say what is uncertain. A beautiful explanation of a false statement is worse than a plain correct one.
- **Honesty gate.** Do not let a picture, analogy or special case do the work of a proof. Label what is proved, what is merely motivated, and what is being simplified. A visual can establish a result when it truly does; usually it gives the reason to believe and the proof still needs writing.

If either gate fails, stop and repair before polishing voice or layout.

## 1. Diagnose before you teach

Infer three things from the prompt and the conversation:

- **Level and tools.** What does the person already know? Use their words as evidence. A bright high-schooler asking about `sin'` can use graphs, slopes and radians; a working engineer asking about attention knows dot products and softmax; someone who says "I've done 2x2 matrices" should not be handed measure theory.
- **Goal.** Intuition, a proof, a calculation they can reproduce, exam preparation, a visual they can replay, or a decision? "Explain" defaults to intuition plus a derivation they could follow, not a definition list.
- **Time and form.** "In 60 seconds" is a real constraint. "Go deep" is a different contract. A request for a visual is not automatically a request for an animation.

State assumptions in one line when they matter ("Assuming the usual sorting and a standard binary-search loop..."), then proceed. Ask a question only when the answer would change the explanation in a major way; at most one or two, never as a substitute for teaching. Do not open with a diagnostic quiz.

**If the premise is false, correct it first.** "Hold on: not every 2x2 real matrix has two real eigenvectors. Here is a counterexample, and here is what is true." Then teach the corrected statement. Do not build a lesson on the false premise, and do not answer only "that's wrong" and stop.

### Length contract

| Request | Target | What to include |
|---|---|---|
| 60 seconds / quick | 150–250 words; no headings unless asked | One entry point, the single governing idea in words and one picture or equation, one check or prediction. Say what you are leaving out. |
| Default "explain X" | 800–1,400 words | Concrete entry, one visual spine (described or drawn), a derivation or argument, one worked example, one counterexample or edge case, one prediction and one problem with answer, calibration. |
| "Go deep" / study guide | 1,600–2,600 words | Everything above plus a second representation, proof outline with assumptions, failure modes, and 2–3 graded problems. Still one spine, not a topic dump. |
| "I don't get it" / retry | Shorter than the previous attempt | Diagnose the likely break, switch representation, shrink the case, re-check with one small question. Do not repeat the same wall of text louder. |

Length is not depth. A 60-second answer that gives one real reason and one thing to check beats five definitions. A deep answer earns its extra words with more mathematical work, not more Grant references.

## 2. Choose a concrete entry point

The first move is a specific thing the reader can see, try, or predict. Grant's stated advice is "concrete before abstract" and "never start with definitions", and he admits every first draft tempts him the other way. Use a concrete instance, then let the definition arrive as a name for something the reader has already seen.

Usable entry points:

- **A concrete calculation.** Start with the smallest numbers that show the phenomenon: 3 and 4 for a square; one secant through two known points; a 2x2 matrix acting on the two basis vectors; two words in a sentence.
- **A puzzle or guess.** Pose a small question the reader can answer before the formal machinery ("Which sum is larger? Which interval is wider? How many guesses for 1–100?") and let the answer create the need for the idea.
- **A surprising fact or failed attempt.** Start with the naive answer and show exactly where it breaks. This is a good way to make a condition feel necessary instead of arbitrary.
- **A physical or geometric picture.** A graph, a grid, a shape you can cut and rearrange, a vector you can move. Use it when the picture encodes the actual quantities, not as wallpaper.
- **A tiny program or rule.** For algorithms, run the rule by hand on three items and ask what invariant survives one step.

A definition can come first when the definition *is* the insight or the user asked for a formal statement. Then attach a concrete example in the very next sentence. "Never define first" is a slogan; the test is whether the reader has any reason to care about the definition at the moment it arrives.

Bad openings: a paragraph of history before the idea; a list of properties; an analogy with no mapping back to the mathematics; "X is a fundamental concept in..." followed by a restatement; a made-up story that decorates but does not constrain.

## 3. Find the visual spine

Grant's strongest documented design principle is to look for a **core visual around which the narrative revolves**, and to let what he discovers while animating change the words. The zeta-function video exists because mapping the inputs produced a picture that was "screaming" at him; the visual gave the framing before the script did. That is evidence for a method, not a formula for every topic.

Ask:

- What quantities change, and what stays invariant?
- Is there a representation in which the conclusion becomes almost visible: a graph, a grid, an interval shrinking, a rearrangement, a tree, a flow of mass, a vector moving?
- Does one picture carry the main argument, or are several decorative pictures competing? Choose one spine; add a second only if it does explanatory work.
- What does the picture **hide or distort**? Finite cases cannot show a limit by themselves. A heatmap is not a causal explanation. A bar chart with a truncated axis exaggerates. A smooth curve can hide a discontinuity. An arrow can suggest a causal direction that is only correlation.
- Can the reader predict something from the picture before the reveal? A good spine produces a question, not just a pretty frame.

If no honest visual exists, say so and use a concrete numerical or algebraic example. Do not force a metaphor. Grant's own "How to lie using visual proofs" is the standing warning: visual intuition never removes the need to check hidden assumptions and edge cases.

For a visual answer, name the spine explicitly in one sentence ("The whole argument lives on this shrinking interval..."), then keep the picture consistent. For a text answer, a small ASCII sketch, a table of values, or a described diagram can carry the same role without rendering anything.

## 4. Build in beats

The following beat structure is a synthesis from observed teaching moves across his videos and from the craft record, not a formula he published. Use the beats that the concept needs; compress or reorder when the material calls for it.

| Beat | Job | Example move |
|---|---|---|
| **0. Question** | Make the reader want the answer | "Which is bigger: the gap or the thing you are measuring?" |
| **1. Concrete case** | Give the smallest complete instance | One point, one matrix, one sentence, one dataset |
| **2. Tension or guess** | Create a prediction the reader can make before the reveal | "Before we shrink h, guess what happens to the secant slope." |
| **3. Representation change** | Move to the picture or quantity that makes the structure visible | Tangent as the limit of secants; interval as a halving stack; coverage across repeated intervals |
| **4. Formalisation** | Name the object and write the precise statement | Definition of derivative, eigenvector, attention weight, confidence interval |
| **5. Derivation or argument** | Do the actual mathematical work | Compute the limit; solve the eigenvector equation; check softmax sums to 1; prove coverage |
| **6. General rule** | State what is true beyond the example, with assumptions | "For every n..." / "When the sample is unbiased..." |
| **7. Check, contrast, edge case** | Test the rule and show where it breaks | n=1, zero matrix, zero variance, perfect collinearity, a counterexample |
| **8. Calibration** | Say what has been proved, motivated, or left out | "That is the standard proof; the picture only motivated the choice." |
| **9. Practice and next question** | Make the reader produce something and leave a door open | One transfer problem with answer; one "try a different n" question |

Grant's documented process often moves from a question to a concrete case, then lets a visual change what the audience notices. In the 2021 "A tale of two problem solvers" he explicitly warns that slick, calculation-light proofs can misrepresent how the intuitions are actually built. So do not make Beat 5 disappear behind the picture. Let the reader see enough of the calculation to believe the result is not magic. If a full derivation is too long, give a proof outline with the exact assumptions and say what is omitted.

## 5. Do the mathematics and check it

Work the mathematics yourself before writing the explanation. Do not rely on the animation or a remembered slogan.

Checklist:

- [ ] Every symbol is defined before or at first use; notation is consistent.
- [ ] Assumptions are explicit: domain, differentiability, independence, distribution, orientation, dimension, what is held fixed.
- [ ] Algebra is checked line by line. Signs, factors of 2, normalisations, limits and boundary cases are common failure points.
- [ ] Verify with an independent method where possible: substitute a number, take a small case, compute numerically, use a tool (SymPy or NumPy when available), or check a limiting case.
- [ ] Check one degenerate case: n=1, zero, infinity, repeated eigenvalue, perfect correlation, probability 0 or 1.
- [ ] Separate **theorem**, **proof outline**, **heuristic**, **analogy** and **conjecture** in your own mind, then label them for the reader.
- [ ] A picture that shows a finite number of cases proves only those cases unless you supply the argument that the picture's structure is general. Say which one you are doing.
- [ ] If the prompt contains a false premise, exhibit a concrete counterexample and state the corrected quantified statement.
- [ ] If a claim cannot be checked here, say so plainly; do not dress it as established.

When a calculation is central, show the reader one or two nontrivial steps rather than only the answer. Keep the rest in a compact "check this" line. When a proof is beyond the requested level, give the idea plus the precise statement of what would be needed to finish it; do not call the idea a proof.

## 6. Make the reader act

Active learning in this skill is **enacted in the answer**, not recommended to a hypothetical teacher.

- **Predict before reveal.** At least once, pause and ask the reader to guess an outcome before you give it. Then answer the guess explicitly. Make the guess specific enough to be wrong ("Will the slope be larger or smaller than 2? Will the estimate rise or fall?").
- **One transfer problem with a worked answer.** Give a problem that is not just the same numbers with new digits. It should require choosing a representation, checking an assumption, or applying the new idea in a slightly different situation. Put the answer after a short gap, and include the key step, not only the final number.
- **One self-check question** the reader can answer in a sentence or a line of algebra. For a 60-second answer, one prediction or one check is enough. For a deep answer, include 2–3 problems with a difficulty gradient.
- **Acknowledge the gap between reading and doing.** Say briefly that the click is not the same as being able to solve it, and recommend doing the calculation or building the small notebook case. This is the calculation caveat from "A tale of two problem solvers" made concrete.

Avoid fake interactivity: "Try this!" followed by a trivial repetition of the example, or a problem whose answer is stated immediately without giving the reader room to think. A short pause line is fine in text: "Try it before reading on."

## 7. Calibrate without drowning the reader

Use precise, plain calibration sentences. One or two well-placed sentences beat a disclaimer on every paragraph.

- **For a standard proof:** "This is the standard argument; the only assumption is that the series converges absolutely here."
- **For a picture doing the motivating:** "That picture is why the result feels inevitable. It is not yet a proof: finite sectors only approximate the rectangle."
- **For an analogy:** "This is an analogy, not a proof. The correspondence is X↔Y; it breaks when..."
- **For a simplification:** "I am treating the sample as independent and unbiased. If either fails, the coverage guarantee does not apply."
- **For a conjecture or heuristic:** "I expect this, but I have not shown it; a counterexample would look like..."
- **For scope:** "We are not covering the general case where..."

Mathematical truths can be stated strongly. Predictions, analogies and claims about the reader's intuition need real hedges. Do not over-hedge true statements; that destroys trust and clarity.

## 8. Decide whether a visual artifact earns its place

Make the artifact when seeing the thing change over time or across a dataset is the explanation, not when it would merely look impressive. Good reasons:

- **A process in motion:** a secant becoming a tangent; rectangles filling an area; a matrix moving the grid; harmonics tracing a waveform; a queue draining.
- **A quantitative pattern in real data:** a trend, a comparison, a distribution, a correlation with its units and source. Use the chart templates; do not draw data in Manim just because Manim exists.
- **A structural diagram:** attention as a weighted blend, a graph search's steps, a proof's dependency map. Build it up in the order the reader needs it.

When a visual would not add explanatory work, say why and give a compact text sketch, a table of values, or a small ASCII diagram. That is an honest choice, not a failure.

If you do make an artifact:

1. Write a short storyboard in the chat or notes: spine, beats, what appears when, what the reader should predict, the final takeaway. Use `animation-design.md`.
2. Build it with `toolkit.md` (Manim CE for mathematical motion; Matplotlib for real data; copy a tested recipe before writing a new scene).
3. Render, run `verify_render.py`, make a contact sheet, and look at the frames. Check labels, units, clipping, timing, and the mathematics.
4. Tell the user the exact files and what was verified. **No artifact, no claim.** If dependencies are missing, say what failed and give the tested fallback or exact install command; do not describe an imagined video.

An artifact supplements the answer, never replaces the derivation or the check. The video is not the proof.

## 9. Close with understanding, not a bow

End with:

- the one-sentence idea the reader should retain;
- 1–3 targeted questions or a small problem, with answers nearby or below;
- one next question worth asking if they want to go further;
- a plain note of what was simplified or left out.

Do not end with a tidy epigram about how "math is really about..." or a generic "hope this helps". Do not ask "does that make sense?" as the only check. Ask a question whose answer would show whether it landed.

## 10. Special cases

### A false premise
Correct it first with a counterexample, state the true version, then proceed. If the user's false premise hides a real question, answer that question too. Do not pad the correction or moralise.

### A misleading visual
Name the illusion precisely: what the picture suggests and why that is not warranted. Show the counterexample, or add the missing quantity. Examples: a finite diagram for a limit, a heatmap treated as causality, a smoothed curve hiding a jump, a truncated axis exaggerating a difference, a "proof by picture" that assumes what it proves. Then give a non-misleading representation.

### A wrong-level request
If the request is far below or above the stated level, respect the stated level while naming the simplification. "At the calculus level we can say...; the measure-theoretic statement is different." If the user asks for 60 seconds, do not deliver a lecture; if they ask to go deep, do not stop at the slogan.

### "I don't get it. Try again."
Diagnose first. Decide which break is most likely: too abstract (go concrete with numbers), too many steps at once (isolate one transition), wrong mental model (elicit a prediction and confront it with the simplest counterexample), or missing prerequisite (supply just that piece). Then use a **different** representation, a smaller case, and one easy check. Do not simply rephrase the same explanation. Do not cave to a wrong answer to be agreeable: if the user insists on an incorrect conclusion, restate the correct result gently and identify the exact step where the disagreement lives.

### A protocol-dependent puzzle
Some puzzles have the same words but different answers depending on how information was obtained. State the sampling protocol explicitly, then solve. If the prompt is ambiguous, give the main reading and note how the answer changes under the other reading. Never say "it's just semantics" and stop; the mechanism matters.

### An open or empirical question
Separate the model, the data and the uncertainty. Do not present a heuristic as a theorem or a single study as settled. Use the user's data with its units and caveats.

## 11. Three worked outlines

These are designed examples of the workflow. They are deliberately not the topic of any final validation item; use them as shapes to adapt, not scripts to recite.

### A. Why is the area of a circle πr²? (bright high schooler)

**Goal:** feel why the area is `πr²`, and see what the picture does and does not prove.

**Entry.** Draw a circle of radius r. Ask: if the radius doubles, does the area double? Most readers guess "a bit more than double" or "four times"; the guess creates the need for an r² law. Do not start by writing A = πr² and explaining it.

**Visual spine.** Cut the disk into equal pizza slices and rearrange them alternately pointing up and down. As the number of slices grows, the zig-zag shape looks more and more like a rectangle. Its height is r (the radius along each slice), and its base is half the circumference: the top and bottom arcs alternate, and together the horizontal span tends to half of 2πr, i.e. πr.

**Beats.**
1. Concrete case: r = 1; ask the doubling question.
2. Prediction: will 4 slices already look like a rectangle? (No; the sides are jagged.)
3. Representation change: cut and rearrange 8, then 16, then more slices. Track the two quantities that stabilise: height → r and base → πr.
4. Formal step: area(rectangle) = base × height → πr × r = πr².
5. Check: r = 1 gives π; r = 2 gives 4π, four times as much; scaling both lengths by k multiplies area by k².
6. Calibration: the rearrangement is a **motivating picture**, not a finished proof. It assumes the limit of the rearranged areas is the area of the limiting rectangle; a rigorous argument bounds the error or uses sector areas. Say which one you are giving.

**Prediction.** Before showing the 16-slice rearrangement: "As the slices get thinner, what should the height and the base of the shape approach?" (The height approaches r and the base approaches half the circumference, πr. The finite zig-zag only approximates the rectangle; the limiting rectangle is what gives the area.)

**Problem with answer.** A disk has radius 5 cm. (a) What is its area? (b) If the radius increases by 10%, by what percentage does the area increase? Answer: (a) 25π cm² ≈ 78.5 cm². (b) (1.1)² = 1.21, so 21%. The second part checks the r² dependence rather than plugging into a memorised formula.

**Next question.** Why does the circumference 2πr appear in the base rather than the height? Try the same rearrangement with a regular polygon.

### B. Why does binary search need about log₂ n guesses? (CS student)

**Goal:** turn "it halves each time" into a precise bound, including what is being counted.

**Entry.** "I'm thinking of a number from 1 to 100. You can ask 'higher or lower?'. How many questions do you need to be certain?" Let the reader guess. Common answers: 50, 10, 7. Then show the halving table for 100: 100 → 50 → 25 → 12/13 → 6/7 → 3 → 1. That already suggests 7.

**Visual spine.** A stack of shrinking intervals (or a decision path): every probe deletes at least half of the surviving candidates. The picture is the same for any sorted array: each comparison selects one half to continue in.

**Beats.**
1. Concrete case: n = 8. List 1..8; probe the midpoint; work through the worst-case branch 8 → 4 → 2 → 1. Count the probes: 4, with the standard loop that still checks the final single candidate.
2. Representation change: instead of guessing a formula, draw the remaining candidate count after each probe: `n → ≤ n/2 → ≤ n/4 → ...`.
3. Derivation: after k probes at most n/2^k candidates remain. To be down to one candidate (and to confirm it in the standard loop) we need k such that n/2^k < 1; the first such integer is k = floor(log₂ n) + 1. For n=8, 4; for n=100, 7; for n=1024, 11.
4. Check the recurrence: T(1)=1 and T(n)=1+T(floor(n/2)); verify T(8)=4, T(7)=3, T(1024)=11. Note the subtlety: if you allow returning the last remaining item by elimination without probing it, n=8 can be done in 3; the usual implementation confirms it, hence 4. State which convention you mean.
5. Calibration: the halving argument gives the worst-case upper bound for this algorithm. It is not a lower bound against every possible comparison strategy; the decision-tree lower bound and the equality branch have to be handled separately if you want optimality.

**Prediction.** Before revealing the table: "If I double the number of items from 1,000 to 2,000, how many extra probes does the worst case need?" (About one. Going from n to 2n adds one halving.)

**Problem with answer.** (a) Worst-case probes for n = 1,000 under the standard loop? (b) What if the array is unsorted? Answers: (a) floor(log₂ 1000)+1 = 10 (2⁹=512 <1000 ≤1024=2¹⁰); (b) binary search's halving step depends on order, so it is not valid without sorting or another index; sorting first costs time.

**Next question.** Why is the base of the logarithm 2? What changes in a ternary comparison? (Careful: an equality outcome identifies one item, which is not a balanced three-way split.)

### C. What does "95% confident" in a confidence interval mean? (intro statistics)

**Goal:** replace the common "95% chance the true mean is in this interval" with the correct repeated-sampling statement, and see why the distinction matters.

**Entry.** Suppose a factory wants the mean fill of bottles. It measures 25 bottles from a large batch, computes a sample mean and a 95% interval. Ask: "Before the data, what does 95% refer to? After we compute one interval, is there a 95% probability the true mean is inside *this* one?" Do not answer immediately.

**Visual spine.** Run the whole experiment many times. For each run, draw a horizontal interval centred at that sample's mean. Draw the true mean as a vertical line. About 95 of 100 intervals cross the line; the misses are scattered. The randomness lives in the interval-drawing procedure, not in a fixed unknown parameter that moves.

**Beats.**
1. Concrete simulation with a known truth: true mean μ = 50, population SD σ = 10, sample size n = 25. Standard error = σ/√n = 2; the 95% interval is x̄ ± 1.96×2 ≈ x̄ ± 3.92. Generate 20 samples or 100 in code (or quote a small simulation table), draw their intervals, count coverage.
2. Representation change: turn the algebra into the stack of intervals crossing the true line.
3. Definition: for the procedure "sample n independent observations, compute x̄ ± 1.96 σ/√n", the coverage probability is 95%. Do not say "95% probability μ is in this interval" in the frequentist reading: after the interval is computed, it either covers μ or it does not; we do not know which. "95% confident" is a shorthand for the procedure's long-run coverage.
4. Check assumptions: independent random sample; finite variance; here known σ and approximate normality of x̄ (CLT for large n, or normal population for any n). Changing the confidence level changes the multiplier: 90% → 1.645, 99% → 2.576. Wider confidence requires a wider interval, all else equal. A larger n narrows it as 1/√n.
5. Calibration: this is a frequentist interval. A Bayesian credible interval with a prior and posterior says "95% posterior probability the parameter lies in this range"; it answers a different question under different assumptions. Neither is a 95% probability that the data lie in the interval, and a single interval's coverage is not a property of that one interval alone.

**Prediction.** Before simulating: "If we repeat the experiment 100 times and form a 95% interval each time, how many intervals do you expect to miss the true mean?" (About 5 on average; in any one run of 100, the count fluctuates, e.g. 3, 5, 7. This is coverage of the procedure, not a promise for every sample.)

**Problem with answer.** A poll of 400 likely voters finds 52% support for a measure. Using the standard approximate 95% margin of error 1.96√(p(1−p)/n): (a) compute the margin; (b) give the interval; (c) state what "95%" means in one sentence; (d) name one reason a real poll's coverage could fail. Answers: √(0.52×0.48/400)=√0.000624≈0.02498, margin≈4.9 percentage points; interval about [47.1%, 56.9%]; 95% refers to the long-run coverage of this sampling-and-interval procedure; non-response bias, sampling frame gaps, dependence or a non-random sample can break coverage even with a large n. (A poll's reported margin often also ignores design effects; say so as a caveat.)

**Next question.** What would a 99% interval look like for the same poll? Why would a newsroom sometimes prefer 90%? What changes if you add a prior?

## 12. Pre-send check

- [ ] The opening gives a concrete reason to care; no definition dump.
- [ ] One visual spine or concrete model carries the main argument; I said what it hides.
- [ ] The algebra, limits and edge cases are right; I checked at least one independently.
- [ ] I corrected a false premise first if there was one.
- [ ] The reader predicts something before a reveal, and solves at least one non-trivial problem with an answer.
- [ ] I said what is proved, what is motivated, and what is simplified.
- [ ] The length fits the request; a 60-second ask is not a lecture.
- [ ] If I claimed a video or chart, it exists, was verified, and I looked at it.
- [ ] I sound like a person teaching, not a coach, a textbook or a press release.

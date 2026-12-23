# Explanation judging packet 1 — E1–E3

Each item below gives the learner prompt and two anonymized answers. Score each answer independently against the rubric and reference notes. Do not try to guess the arm. For E7, score Turn 1 and Turn 2 separately for each transcript.


---

## Item E1

### Learner prompt

> I'm a bright high-schooler. I've got 60 seconds before class starts. Explain why the derivative of sin is cos. I want to feel why it's true, not just watch a limit get evaluated. If 60 seconds isn't enough to do it honestly, say so — then give me the shortest version that actually lets me feel it.

### Answers

### X07

Sixty seconds is enough to feel why, but not enough to also make it fully rigorous. The short version is a picture on the unit circle.

Put a point at angle θ on the unit circle: P = (cos θ, sin θ). Its height is sin θ, so how fast sin θ changes as θ grows is just how fast P climbs.

Now nudge θ forward by a tiny dθ. Because θ is in radians, dθ is the arc length P travels along the circle. P moves along the tangent, perpendicular to the radius, in the counterclockwise direction, so its unit tangent vector is (−sin θ, cos θ). In that tiny step, P climbs by cos θ · dθ. That is,

d(sin θ) = cos θ dθ, so (sin θ)′ = cos θ.

The vertical speed is cos θ — which is just the point's horizontal coordinate. You can feel the signs: at θ = 0 the sine curve is rising at its steepest, slope 1 = cos 0. At θ = π/2 it tops out, slope 0 = cos(π/2). At θ = π it plunges downward through zero, slope −1 = cos π.

What I'm skipping is the bookkeeping that turns "tiny dθ" into an actual limit; that is the rigorous part. And degrees would tack on a factor of π/180, because only radians measure arc length on the unit circle.

### X10

Honest answer: no — 60 seconds isn't enough for a complete proof from the limit definition. That takes radians, the limit $\sin h/h \to 1$, and the angle-addition formula. But it is enough to feel the reason.

Picture a point moving counterclockwise around the unit circle at angle $\theta$. Its coordinates are $(\cos\theta,\sin\theta)$, so its height is $\sin\theta$. Let $\theta$ increase at one radian per second. Radians measure arc length on a unit circle, so the point travels along the circle at speed $1$.

Its velocity points along the tangent, which is perpendicular to the radius. The radius points in direction $(\cos\theta,\sin\theta)$. Rotate that direction $90^\circ$ counterclockwise and you get the tangent direction:

$$(-\sin\theta,\;\cos\theta).$$

Since the speed is $1$, that is the actual velocity vector. Now read only its vertical component: $\cos\theta$. That vertical component is exactly how fast the point's height — $\sin\theta$ — is changing. Hence

$$\frac{d}{d\theta}\sin\theta=\cos\theta.$$

You can feel it at the landmarks. At $\theta=0$, the point is moving straight up at full speed, so its height is growing at rate $1=\cos 0$. At the top, $\theta=\pi/2$, it is moving horizontally, so its height is momentarily not changing: rate $0=\cos(\pi/2)$. Past the top, the tangent tilts downward and the height falls, matching cosine going negative.

One honesty note: this uses radians. In degrees the rate is $(\pi/180)\cos\theta$, because a degree is a smaller step around the circle.


---

## Item E2

### Learner prompt

> I'm a CS undergrad. I've used Bayes' theorem in a machine-learning course and I can plug numbers into the formula, but it doesn't feel real. Explain it with a concrete example and a visual I can replay in my head.

### Answers

### X03

# Bayes' theorem: zoom in on the evidence

Most Bayes confusion comes from treating the theorem as a formula for producing probabilities. It is really a rule for deciding which possibilities deserve your attention.

Start with every situation that could be true. Evidence tells you which of those situations might have produced what you actually saw. Conditioning on that evidence means zooming in on those situations. The posterior is simply the share of the zoomed-in picture that belongs to the hypothesis you care about. Bayes' theorem is the bookkeeping for that zoom.

## A detector that is right only 1 time in 12

Suppose 1% of the transactions in some stream are fraudulent. You train a model to catch them. On this population:

- it raises an alarm on 90% of fraudulent transactions (sensitivity = 90%);
- it raises an alarm on 10% of legitimate transactions (false-positive rate = 10%).

A transaction just triggered the alarm. What is the probability that it is fraudulent?

The tempting answer is 90%, because the model catches 90% of fraud. But 90% is P(alarm | fraud), while the question asks for P(fraud | alarm). Conditioning in the other direction is not the same thing, and that gap is exactly where Bayes' theorem lives.

## The picture to replay: 1,000 cards and one alert pile

Percentages are slippery; counts are not. Imagine 1,000 transactions as face-down cards. Ten are red (fraudulent), and 990 are blue (legitimate). Let the model stamp each card:

```
1,000 transactions
│
├── 10 fraudulent
│   ├── 9  ──► ALERT
│   └── 1  ──► quiet
│
└── 990 legitimate
    ├── 99 ──► ALERT
    └── 891 ─► quiet
```

Now sweep all the ALERT cards into one pile. The pile contains 108 cards: 9 red ones and 99 blue ones. Pick a random card from that pile. The probability it is red is

\[
P(\text{fraud}\mid\text{alert})=\frac{9}{108}=\frac{1}{12}\approx 8.3\%.
\]

That is the visual. **Bayes' theorem asks: among all the cases in which the evidence occurred, what fraction are cases where the hypothesis is true?** The answer is not found by staring at the alarm in isolation. It is found by looking at the whole pile the alarm selected.

The result is jarring, and worth sitting with. The model catches 9 out of 10 frauds and gets 900 out of 1,000 transactions right, which is 90% overall accuracy. Yet 11 out of 12 of its alarms are false. Nothing is broken: the 99 false alarms come from the enormous group of 990 legitimate transactions. A modest 10% false-alarm rate applied to a large group creates more alarms than a 90% detection rate applied to a tiny group. (A lazy model that always says "legitimate" would be 99% accurate here and catch no fraud at all, which is a good reminder that accuracy alone can hide a lot.)

If you prefer geometry, the same picture is a rectangle of 1,000 dots. A narrow band at the top containing 10 dots is fraud; the large block of 990 below is legitimate. The alarm lights up 9 dots in the top band and 99 dots in the large block. Dim everything unlit. Among the lit dots, 9 are in the fraud band and 99 are in the legitimate block. The posterior is the fraction of the light that falls on the top band: 9 out of 108.

## What the formula was doing all along

Let F mean fraud and A mean alert. The theorem is just conditional probability plus two ways of counting "A":

\[
P(F\mid A)
= \frac{P(F\cap A)}{P(A)}
= \frac{P(A\mid F)P(F)}
{P(A\mid F)P(F)+P(A\mid \neg F)P(\neg F)}.
\]

Substituting the numbers from the story:

\[
P(F\mid A)
= \frac{0.90\cdot 0.01}
{0.90\cdot 0.01+0.10\cdot 0.99}
= \frac{0.009}{0.009+0.099}
= \frac{0.009}{0.108}
= \frac{9}{108}
= \frac{1}{12}
\approx 8.3\%.
\]

Every term is a count out of 1,000 wearing a decimal disguise:

- \(P(F)=0.01\): the **prior**. Before the alarm, fraud is the thin 10-card part of the population.
- \(P(A\mid F)=0.90\): the **likelihood** of the alarm under fraud. It is a fact about frauds, not a probability that the transaction is fraud.
- \(P(A\mid \neg F)=0.10\): the likelihood of the alarm under legitimacy.
- \(0.90\cdot 0.01=0.009\): fraud and alert together, 9 cards out of 1,000. This is the numerator.
- \(0.10\cdot 0.99=0.099\): legitimate and alert together, 99 cards out of 1,000.
- \(0.009+0.099=0.108\): all alerts, 108 cards out of 1,000. This is the denominator.
- \(0.009/0.108=9/108\): the share of alerts that are fraud.

So the denominator is not an arbitrary nuisance. It is the total size of the evidence, the size of the whole alert pile. The numerator is the part of that evidence that overlaps with fraud. Bayes' theorem is a ratio of regions: **(hypothesis and evidence) divided by (evidence)**.

## The intuition to keep: evidence multiplies odds

Probabilities are how we report beliefs; odds are how evidence naturally changes them. The odds form of the same calculation is:

\[
\text{posterior odds} = \text{prior odds}\times\text{likelihood ratio}.
\]

Before the alarm, the odds of fraud were

\[
0.01:0.99 = 1:99.
\]

An alert is nine times more likely to happen under fraud than under legitimacy:

\[
\text{likelihood ratio}=\frac{P(A\mid F)}{P(A\mid\neg F)}=\frac{0.90}{0.10}=9.
\]

So after the alarm, the odds are

\[
(1:99)\times 9 = 9:99 = 1:11,
\]

which is a probability of \(1/(1+11)=1/12\approx 8.3\%\). The alarm made fraud nine times more likely **in odds**, but nine times a very small prior is still only about 1 in 12. Evidence moves you; it does not teleport you to certainty.

This also shows how the prior and the evidence share the work. If this same detector were used on a high-risk population where 10% of transactions were fraudulent, the prior odds would be \(1:9\), and the same alert would give posterior odds \(9:9=1:1\), or a 50% chance of fraud. Same model, same alert, different starting population, different meaning. The prior is not an extra opinion smuggled into the math; it is the base rate of the population you are actually examining.

Once you are comfortable with odds, repeated evidence becomes easy. If a second alert arrives from a genuinely independent source with the same error rates, it multiplies the odds by 9 again: \(1:11\to 9:11\), or \(9/20=45\%\). A third gives \(81:11\), about 88%. In log-odds, this is plain addition: log posterior odds = log prior odds + log likelihood ratio. That additive bookkeeping is the core of Bayesian filters and Naive Bayes. The independence caveat matters too: a duplicate of the first alert is not a fresh piece of evidence.

## The ten-second replay

Whenever you see Bayes' theorem, do not start by pushing symbols around. Build the thousand-card world:

1. Pick a convenient population, usually 1,000.
2. Split it by the hypothesis: how many are H, how many are not H?
3. Split each group by the evidence: how many produce E?
4. Put everyone with E in one circle.
5. The posterior is (H and E inside the circle) divided by (everyone inside the circle).

For the fraud detector, the replay is: 10 bad, 9 caught; 990 good, 99 caught by mistake; alert pile has 108 cards, 9 of them bad; the answer is 9/108, about 8%. See the pile, not the formula.

### X04

# Bayes' theorem as a filter over a population

A fraud detector is watching a stream of card transactions. Suppose 1% of transactions are fraudulent, the detector flags 80% of fraudulent transactions, and it also flags 4% of legitimate transactions.

Your card is used, the detector fires, and you get an alert. Before reading on, write down a guess: what is the probability that the transaction really is fraudulent?

The tempting answer is 80%, since that is the detector's hit rate. Under the rates above, the actual answer is about 17%. The gap is not a trick of wording; it is the difference between asking how frauds behave and asking what a flag is made of.

## The picture: filter the population

Picture 10,000 transactions as a wall of dots, arranged in 100 rows of 100. The top row, 100 dots, represents the fraudulent 1%. The other 99 rows are legitimate.

Now let the detector light up the dots it would flag. In the top row it catches 80%, so 80 dots light up. In each of the other 99 rows it falsely flags 4%, about 4 dots per row, for 396 across all the legitimate rows. (Imagine an idealized batch where the counts land exactly on those rates; a real batch wobbles around them.)

Sweep only the lit dots into one box. The box contains 80 + 396 = 476 dots, and only the 80 from the top row are fraud. So the probability that a flagged transaction is fraudulent is

    80 / 476 = 20 / 119 ≈ 0.168.

That is the posterior probability, P(fraud | flagged), about 17%, or roughly one in six.

The movie to replay is: the whole wall is the population before evidence; only the lit dots survive; the survivors are squeezed into a single bar. Of that bar, 80 dots are fraud and 396 are legitimate false alarms.

    All flagged transactions: 476 dots
    [ fraud: 80 (16.8%) ][ legitimate false alarms: 396 (83.2%) ]

Notice why the box is so mixed. The 80% catch rate sounds strong because almost the entire top row lights up, but the top row is tiny. Each legitimate row contributes only a few false lights, yet there are 99 of those rows. Their total swamps the true alarms, 396 to 80. The false-alarm rate is small per legitimate transaction and large in aggregate because there are many legitimate transactions.

## Where the formula comes from

Write F for fraud and A for a flag. The 80 dots that are both fraud and flagged are 0.008 of the whole population, and that same number can be counted in two orders.

Start with fraud and ask how often fraud gets flagged:

    P(F and A) = P(F) P(A | F) = 0.01 × 0.80 = 0.008.

Start with a flag and ask how often a flag is fraud:

    P(F and A) = P(A) P(F | A).

These count the same 80 dots. Equate them and divide by P(A):

    P(F | A) = P(F) P(A | F) / P(A).

That is Bayes' theorem. It is not an extra rule laid beside probability; it is bookkeeping about the same joint event, read from the other direction.

To finish, count all the ways a dot can be flipped into the flagged box. It is either a fraud that got flagged or a legitimate transaction that got flagged:

    P(A) = P(A | F)P(F) + P(A | not F)P(not F)
         = 0.80 × 0.01 + 0.04 × 0.99
         = 0.008 + 0.0396
         = 0.0476.

Therefore

    P(F | A) = 0.008 / 0.0476 = 80 / 476 ≈ 0.168.

Here is the same bookkeeping as a table:

|  | flagged | not flagged | total |
|---|---:|---:|---:|
| fraud | 80 | 20 | 100 |
| legitimate | 396 | 9,504 | 9,900 |
| total | 476 | 9,524 | 10,000 |

The theorem just reads the flagged column: 80 fraud entries divided by all 476 flagged entries. Your ML course may have written it as

    posterior ∝ likelihood × prior.

The likelihoods P(A | F) and P(A | not F) say how the evidence behaves inside each group. The priors decide how many dots start in each group. The denominator P(A) gathers both routes into the flagged column and makes the result a fraction of all flagged cases.

In odds form the same update is one line: the prior odds of fraud are 1:99, a flag is 0.80 / 0.04 = 20 times more likely under fraud than under legitimacy, so the posterior odds are 20:99, which is the same 20/119 probability. Evidence multiplies the odds you brought to it.

## The same detector, a different population

Try a second guess before reading on. The detector still flags 80% of frauds and 4% of legitimate transactions, but it is now used where 10% of transactions are fraudulent. A transaction gets flagged. What is the probability it is fraud?

In 1,000 transactions, 100 are fraud and 80 of them are flagged. The other 900 are legitimate and 36 of them are flagged. The flagged box now holds 80 + 36 = 116 dots, 80 of them fraud:

    P(F | A) = 80 / 116 = 20 / 29 ≈ 0.69.

About 69%, up from about 17%, with no improvement in the detector. The fraud group is now a ten-times-larger share of the population, so the true alerts can dominate the false ones. The same evidence is more convincing in a population where the hypothesis is more common. This is what people mean when they say the prior matters.

A quick check: if the false-alarm rate fell from 4% to 1% in the original 1%-prevalence population, would the posterior rise or fall? It would rise, because the false alarms would drop from 396 to 99, giving 80 / (80 + 99) = 80 / 179 ≈ 45%.

## What the picture proves, and what it assumes

The arithmetic is exact once you accept three inputs: the 1% prior, the 80% true-positive rate, and the 4% false-positive rate. The theorem itself is an identity about conditional probabilities; the dot wall is that arithmetic written out as a population. It does not prove that those three numbers describe your bank's real traffic.

I treated 1% as the right prior for this transaction and the detector's rates as fixed across the whole population. If flagged transactions tend to come from a riskier segment, the relevant prior is higher, and the answer moves toward the 69% example. If the rates were measured on a different population, they may not carry over. And if the model was evaluated on a balanced test set, its precision there is not its precision here; the same recall and false-alarm rate meet a different mix of classes. If fraud adapts to the detector, the rates can drift. The formula is exact; the inputs are estimates. In practice the 17% is only as trustworthy as those estimates.

One more reading: I have used probabilities as long-run proportions in a population. The same algebra applies if the 1% is your degree of belief; then treat each dot as a unit of probability mass rather than a literal transaction.

In ML vocabulary, the 80% is recall and the 17% is precision. A model can look excellent on accuracy while doing nothing useful on a rare class; a classifier that never predicts fraud would be 99% accurate here and catch none of it. Precision is the number that moves when the base rate moves.

One practical note: reading a count is not the same as being able to build one. Draw a fresh wall with a different prevalence and shade the flags yourself; that exercise will teach you more than another read of the formula.

One sentence to carry away: P(H | E) is the fraction of the evidence's probability mass that lies inside H, which is just the fraction of the lit dots that are fraud.

A next question worth working out: if a second, independent detector also flags the transaction, which population do you filter now, and which rates would you need to figure out the new posterior?


---

## Item E3

### Learner prompt

> I've done 2×2 matrices in a linear algebra class, but I never felt what an eigenvector actually is. Since every 2×2 matrix has two real eigenvectors, why do people make such a fuss about them? I want the intuition first, then a concrete example of why they matter.

### Answers

### X01

# What an eigenvector actually is

Hold on, that premise isn't quite right. Not every real $2\times2$ matrix has two real eigenvectors.

Take

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

It sends $(1,0)$ to $(0,1)$ and $(0,1)$ to $(-1,0)$, a $90^\circ$ rotation. Every nonzero vector gets turned off its line, so $R$ has no real eigenvectors at all. Its characteristic polynomial is $\lambda^2+1$, whose roots are $\pm i$.

There is a second way the claim can fail. The shear

$$S=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

has the real eigenvalue $1$ twice, but $(S-I)v=0$ forces $v_y=0$, so the $x$-axis is its only eigendirection. One independent eigenvector, not two.

One counting point before the corrected statement: if $v$ is an eigenvector, so is $cv$ for every nonzero $c$. Eigenvectors come in whole lines through the origin, so what matters is the number of independent lines.

What is true is a three-case story. A real $2\times2$ matrix with $\operatorname{tr}(A)^2-4\det(A)>0$ has two distinct real eigenvalues and exactly two real eigendirections. If the discriminant is zero, the matrix is either a scalar multiple of the identity (every direction is an eigenvector) or has only one eigendirection, like the shear. If it is negative, there are none. Over $\mathbb C$, every $2\times2$ matrix has two eigenvalues counted with multiplicity, but they need not be real, and a repeated real eigenvalue still need not give two independent eigenvectors. Symmetric matrices, which show up a lot in first courses, always do have two real perpendicular eigendirections; that is the happy special case, not the general rule.

## The picture I'd like you to carry

A $2\times2$ matrix is a linear transformation of the plane. It moves every vector. Pick a vector, draw its line through the origin, and watch where it goes. Most vectors get knocked off that line. An eigenvector is one whose line survives: the output is still on the same line through the origin. It may be stretched, squashed, or reversed, but it is not tilted. The eigenvalue is the factor: $Av=\lambda v$. If $\lambda=3$, that direction is stretched by $3$. If $\lambda=\frac12$, it is squashed by half. If $\lambda=-1$, it is flipped. If $\lambda=1$, it does not move at all.

"Eigen" is German for "own": an eigenvector is a direction the transformation keeps as its own. The whole picture lives on one question: which lines through the origin are mapped to themselves?

The simplest case is a diagonal matrix, say $\begin{pmatrix}2&0\\0&3\end{pmatrix}$. It doubles the $x$-coordinate and triples the $y$-coordinate, so the coordinate axes are the eigenvectors. In those coordinates the matrix does nothing except scale each coordinate independently. A general matrix like $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ couples the coordinates: changing $x$ also changes $y$, and most arrows get tilted. But it still has two hidden axes. Along $(1,1)$ it stretches by $3$; along $(1,-1)$ it does nothing. Those are its eigenvectors.

If you find two independent eigenvectors, use them as your new coordinate axes. In that basis the matrix becomes diagonal: the transformation is just a stretch along each new axis. This is the beginning of the answer to "why the fuss." A diagonal matrix is the simplest thing a linear transformation can be, and eigenvectors are how you discover that a general matrix was diagonal in disguise. Once you are in the eigenbasis, applying the matrix over and over is trivial: each ingredient is multiplied by its own eigenvalue, $\lambda_1^n$ and $\lambda_2^n$, and the directions never mix again. The eigenvalues tell you the long-run fate of the process: growth, decay, oscillation, or steady state. For $2\times2$ the computation is a quadratic; the concept is what scales.

## Where the quadratic comes from

The definition is $Av=\lambda v$ for some nonzero $v$. Rewrite it as

$$(A-\lambda I)v=0.$$

For a nonzero solution to exist, $A-\lambda I$ must be singular, so

$$\det(A-\lambda I)=0.$$

For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, this is

$$\lambda^2-(a+d)\lambda+(ad-bc)=\lambda^2-\operatorname{tr}(A)\lambda+\det(A)=0.$$

That is the characteristic equation. Its discriminant is $\operatorname{tr}(A)^2-4\det(A)$, the quantity that decides whether the roots are real and distinct. The quadratic is not a magic recipe; it is the condition that $A-\lambda I$ collapses some direction to zero. The direction it collapses is the eigenvector.

## A concrete example: applying $A$ ten times

Take

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$

Its trace is $4$ and its determinant is $3$, so the characteristic equation is $\lambda^2-4\lambda+3=(\lambda-3)(\lambda-1)=0$. The eigenvalues are $3$ and $1$.

For $\lambda=3$, $A-3I=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$, so $-x+y=0$ and the eigendirection is $(1,1)$. Check: $A(1,1)=(3,3)=3(1,1)$.

For $\lambda=1$, $A-I=\begin{pmatrix}1&1\\1&1\end{pmatrix}$, so $x+y=0$ and the eigendirection is $(1,-1)$. Check: $A(1,-1)=(1,-1)=1(1,-1)$.

So $A$ stretches the line $y=x$ by a factor of $3$ and fixes the line $y=-x$. (They are perpendicular because $A$ is symmetric; that is a bonus, not a requirement.) Most vectors are not eigenvectors: $A(1,2)=(4,5)$, which is not a multiple of $(1,2)$.

Now start from the ordinary vector $(1,0)$. It is a mixture of the two eigendirections:

$$(1,0)=\tfrac12(1,1)+\tfrac12(1,-1).$$

Before reading on, guess: after applying $A$ ten times, will the result point closer to the stretched line $y=x$ or the fixed line $y=-x$?

The fixed line is tempting, since it is the direction that never changes. But the stretched component is the one that grows:

$$A^{10}(1,0)=\tfrac12\cdot 3^{10}(1,1)+\tfrac12\cdot 1^{10}(1,-1)=\tfrac12(59049+1,\,59049-1)=(29525,29524).$$

That is almost exactly parallel to $(1,1)$; its two coordinates differ by $1$. The component along the fixed line stayed at $\frac12$, while the component along the stretched line grew to $\frac{59049}{2}$. Growth beats fixedness.

More generally, with $P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ and $D=\operatorname{diag}(3,1)$, we have $A=PDP^{-1}$, so

$$A^n=PD^nP^{-1}=\tfrac12\begin{pmatrix}3^n+1&3^n-1\\3^n-1&3^n+1\end{pmatrix}.$$

At $n=1$ this gives $\begin{pmatrix}2&1\\1&2\end{pmatrix}$, as it should. Ten matrix multiplications by hand would be tedious; the eigenbasis does it with two scalar powers and gives a formula for every $n$ at once. This is the pattern people make a fuss about. The same idea works in any dimension: in the eigenbasis, powers and exponentials of a matrix are computed one coordinate at a time. It is how you solve linear recurrences (Fibonacci is the classic case), how you find the long-run behavior of a Markov chain (an eigenvalue of $1$ gives a steady state), how you solve systems of linear differential equations, and how you find the principal axes of a covariance matrix. The eigenvalues are the rates; the eigenvectors are the modes.

## The fine print

The rotation and the shear are the two ways the "always two real eigenvectors" story fails: complex eigenvalues, or a repeated eigenvalue with only a one-dimensional eigenspace. A scalar matrix like $2I$ is a third kind of edge case: every direction is an eigenvector, so "two" was never the right count without "independent."

The picture of surviving lines is motivation, not proof. The determinant condition is what settles existence and counts the cases: $\Delta>0$ gives exactly two eigendirections, $\Delta=0$ gives either every direction or one, and $\Delta<0$ gives none. Over $\mathbb C$, the rotation does have eigenvectors, with eigenvalues $\pm i$; that is one reason complex numbers are natural here. I have stayed with real $2\times2$ matrices. The $n\times n$ story has more cases (repeated eigenvalues, Jordan blocks, numerical sensitivity), which is where the subject goes next.

## A problem to try

The Fibonacci matrix is

$$F=\begin{pmatrix}1&1\\1&0\end{pmatrix}.$$

(a) Find its eigenvalues and eigenvectors. (b) Use them to find a closed form for $F^n(1,0)$, and check that the first entry is the $(n+1)$st Fibonacci number (with $F_1=F_2=1$). (c) Which eigenvalue controls the growth as $n$ gets large?

Try it before reading on.

The characteristic equation is $\lambda^2-\lambda-1=0$, with roots $\varphi=\frac{1+\sqrt5}{2}$ and $\psi=\frac{1-\sqrt5}{2}$. Since $\varphi^2=\varphi+1$, we have $F(\varphi,1)=(\varphi+1,\varphi)=\varphi(\varphi,1)$, so $(\varphi,1)$ is an eigenvector for $\varphi$. Likewise $(\psi,1)$ is an eigenvector for $\psi$. Writing

$$(1,0)=\frac{1}{\sqrt5}(\varphi,1)-\frac{1}{\sqrt5}(\psi,1)$$

gives

$$F^n(1,0)=\frac{1}{\sqrt5}\left(\varphi^n(\varphi,1)-\psi^n(\psi,1)\right),$$

whose first coordinate is

$$\frac{\varphi^{n+1}-\psi^{n+1}}{\sqrt5},$$

Binet's formula for the $(n+1)$st Fibonacci number. Since $|\psi|\approx 0.618<1$, the $\psi$ term dies out and the growth is governed by the dominant eigenvalue $\varphi\approx 1.618$. It is the same dominant-eigenvalue story as before, now with a decaying piece.

The sentence I would keep: an eigenvector is a direction a transformation keeps as its own line, and its eigenvalue is the factor by which that line is stretched, so in the eigenbasis a complicated transformation is just independent scalings. The click is not the same as being able to do it. You build the feel by working the calculations, so try the Fibonacci matrix with a pencil before trusting the answer above.

A next question worth asking: what does a $3\times3$ rotation do, and why must it have at least one real eigendirection?

### X02

# Eigenvectors: the directions a matrix can't twist

The one-sentence version: **an eigenvector is a direction that a linear transformation only stretches or shrinks, never knocks off its line; the eigenvalue is the stretch factor.** But there is a correction to make first, because it is a big part of why people make a fuss.

## First, a correction: they are not guaranteed

It is not true that every real 2×2 matrix has two real eigenvectors.

- **A 90° rotation**, $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, sends $(x,y)$ to $(-y,x)$. It turns every nonzero vector a quarter turn, so no vector stays on its original line. Its characteristic polynomial is $\lambda^2+1$, whose roots are $\pm i$: no real eigenvalues, and therefore **no real eigenvectors**.
- **A shear**, $S=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, sends $(x,y)$ to $(x+y,y)$. Its only eigenvalue is $1$, and its only eigenvectors are nonzero multiples of $(1,0)$: **one eigendirection, not two**. It is not diagonalizable, even over $\mathbb{C}$.
- **A scalar matrix** like $2I$ has eigenvalue $2$ with *every* nonzero vector as an eigenvector; there is no privileged pair of directions.

What is true is this:

- Over $\mathbb{C}$, every 2×2 matrix has two eigenvalues counted with multiplicity.
- A real matrix has a real eigenvector exactly when it has a real eigenvalue.
- Every **symmetric** 2×2 matrix has two real, orthogonal eigendirections (the spectral theorem), which is why symmetric matrices are so well behaved.
- "Two eigenvectors" always means two *independent directions*: any nonzero multiple of an eigenvector is another eigenvector.

For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, the characteristic polynomial is $\lambda^2-(a+d)\lambda+(ad-bc)$ and its discriminant is $\Delta=(a+d)^2-4(ad-bc)$:

| $\Delta$ | Eigenvalues | Real eigendirections | What $A$ does |
|---|---|---|---|
| $>0$ | two distinct real | two independent | stretches/flips along two lines; diagonalizable |
| $=0$ | one repeated real | one, or all if $A$ is scalar | shear-like; not diagonalizable unless scalar |
| $<0$ | complex conjugate pair | none | rotation-scaling in disguise |

So real eigenvectors are a *special* feature, not a universal one. (Complex eigenvalues are not a defect: if $\lambda=a+bi$, then $|\lambda|$ is a stretch factor and $\arg\lambda$ is a rotation angle.)

## The intuition: the map's own axes

A matrix is best thought of as a verb: it moves every vector in the plane. A generic vector gets knocked off its line. For example, with $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, the standard basis vectors go to $A(1,0)=(2,1)$ and $A(0,1)=(1,2)$; neither stays on its original axis. The $x$- and $y$-axes are not special to this transformation.

But some directions *are* special. An eigenvector $\mathbf{v}$ satisfies

$$A\mathbf{v}=\lambda\mathbf{v}.$$

In words: $A$ sends $\mathbf{v}$ to a scalar multiple of itself. It may stretch it, shrink it, leave it alone, or flip it to the opposite side, but it never rotates it off its line through the origin. The scalar $\lambda$ is the eigenvalue:

- $\lambda>1$: stretched by that factor;
- $0<\lambda<1$: shrunk toward the origin;
- $\lambda=1$: fixed;
- $\lambda<0$: flipped across the origin and scaled by $|\lambda|$;
- $\lambda=0$: collapsed to zero (the eigenvector lies in the kernel).

"Eigen" is German for "own": these are the transformation's own directions, its natural axes, its grain. An eigenvector is a direction, not a particular arrow: if $\mathbf{v}$ works, so do $2\mathbf{v}$, $-\mathbf{v}$, and $7.3\mathbf{v}$.

Here is a geometric picture. Apply $A$ to every vector on the unit circle; the circle becomes an ellipse. For a symmetric matrix, the axes of that ellipse point exactly along the eigenvectors, and the semi-axis lengths are $|\lambda_1|$ and $|\lambda_2|$; the sign of an eigenvalue tells you whether that axis gets flipped. The matrix is just "stretch by $\lambda_1$ along one perpendicular direction, by $\lambda_2$ along the other."

**Why this is the key to everything: diagonalization.** In the standard basis, the coordinates of $A\mathbf{x}$ are mixed together. In the eigenbasis, they are not. If $\mathbf{v}_1,\mathbf{v}_2$ are eigenvectors with eigenvalues $\lambda_1,\lambda_2$, then

$$A(c_1\mathbf{v}_1+c_2\mathbf{v}_2)=c_1\lambda_1\mathbf{v}_1+c_2\lambda_2\mathbf{v}_2.$$

The two coordinates evolve independently: the 2D problem becomes two 1D multiplications. Writing $A=PDP^{-1}$, where the columns of $P$ are the eigenvectors and $D=\operatorname{diag}(\lambda_1,\lambda_2)$, is exactly "translate into the map's own language, do something trivial, translate back."

**The iteration picture.** Feed a vector through $A$ over and over. An eigenvector marches along its line, scaling by $\lambda$ each step: $A^n\mathbf{v}=\lambda^n\mathbf{v}$. A general vector is a mixture of eigen-directions, and each ingredient scales at its own rate. The ingredient with the largest $|\lambda|$ eventually dominates. That single observation explains most of the applications below.

## A concrete example

Take

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$

**Eigenvalues.** $\det(A-\lambda I)=(2-\lambda)^2-1=\lambda^2-4\lambda+3=(\lambda-3)(\lambda-1)$, so $\lambda_1=3$ and $\lambda_2=1$. (Check: trace $=4=3+1$, determinant $=3=3\cdot1$.)

**Eigenvectors.**

- For $\lambda=3$: $A-3I=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$, so $-x+y=0$, i.e. $y=x$. Take $\mathbf{v}_1=(1,1)$. Check: $A(1,1)=(3,3)=3(1,1)$.
- For $\lambda=1$: $A-I=\begin{pmatrix}1&1\\1&1\end{pmatrix}$, so $x+y=0$, i.e. $y=-x$. Take $\mathbf{v}_2=(1,-1)$. Check: $A(1,-1)=(1,-1)=1\cdot(1,-1)$.

Geometrically, $A$ stretches the diagonal $y=x$ by a factor of $3$ and leaves the anti-diagonal $y=-x$ fixed. That is the whole transformation, described in one sentence; the standard $x,y$ axes were a distraction.

Because $\mathbf{v}_1,\mathbf{v}_2$ are independent, $A=PDP^{-1}$ with

$$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad D=\begin{pmatrix}3&0\\0&1\end{pmatrix},$$

and therefore

$$A^n=PD^nP^{-1}=\frac12\begin{pmatrix}3^n+1 & 3^n-1\\ 3^n-1 & 3^n+1\end{pmatrix}.$$

For $n=1$ this gives back $A$. This is the practical payoff: the 100th power is written down instantly, with no matrix multiplication.

Now attach a story to it. Suppose two quantities evolve together by $\mathbf{x}_{n+1}=A\mathbf{x}_n$, starting from $\mathbf{x}_0=(1,0)$. Decompose the initial state into eigen-directions:

$$(1,0)=\tfrac12(1,1)+\tfrac12(1,-1).$$

Then

$$\mathbf{x}_n=A^n\mathbf{x}_0=\tfrac12\,3^n(1,1)+\tfrac12\,1^n(1,-1)=\begin{pmatrix}(3^n+1)/2\\ (3^n-1)/2\end{pmatrix}.$$

The sequence is

$$(1,0)\to(2,1)\to(5,4)\to(14,13)\to(41,40)\to\cdots$$

The state roughly triples each step, and its direction becomes almost exactly $(1,1)$: the $(1,-1)$ component never grows, so the dominant eigenvector captures the long-run behavior. Without eigenvalues, you would be computing vectors and guessing the pattern; with them, you know immediately that the growth factor is $3$ and the limiting direction is $(1,1)$. If instead you start exactly along $(1,-1)$, you stay there forever: that is an invariant mode.

## Why the fuss is warranted

Eigenvectors are how you find the natural coordinates of a linear process. A few places where that idea is the whole game:

- **Powers and recurrences.** Fibonacci numbers come from $M=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, whose eigenvalues are $\varphi=(1+\sqrt5)/2$ and $\psi=(1-\sqrt5)/2$; diagonalizing $M$ gives Binet's formula. The golden ratio is an eigenvalue.
- **Differential equations.** For $d\mathbf{x}/dt=A\mathbf{x}$, each eigenvector gives a solution $e^{\lambda t}\mathbf{v}$. The eigenvalues tell you which modes grow, decay, or oscillate, so they decide stability.
- **Data and PCA.** The eigenvectors of a covariance matrix point along the directions of greatest variance, and the eigenvalues say how much variance each direction carries.
- **Markov chains and PageRank.** Long-run distributions are eigenvectors with eigenvalue $1$; the dominant eigenvector of a link matrix is the PageRank vector.
- **Physics.** Normal modes of vibrating systems, and energy eigenstates in quantum mechanics. In infinite dimensions, eigenvectors become eigenfunctions (sine waves, Fourier modes).

The "not always" part matters too. A rotation has no real eigenvectors; it cannot be diagonalized over $\mathbb{R}$, though over $\mathbb{C}$ its eigenvalues $e^{\pm i\theta}$ encode the rotation. A shear cannot be diagonalized at all; its "missing" eigendirection is genuine mixing, handled by Jordan form. Symmetric matrices never suffer this, which is why the spectral theorem is such a cornerstone.

**Bottom line:** an eigenvector is a direction a transformation only scales; the eigenvalue is the scale. Finding them means finding the axes along which a complicated motion is secretly simple. For symmetric matrices they always exist and are perpendicular. For a general 2×2 matrix they may fail to exist (rotation) or be too few (shear), and those failures are informative rather than exceptions to a rule.

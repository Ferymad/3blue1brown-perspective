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

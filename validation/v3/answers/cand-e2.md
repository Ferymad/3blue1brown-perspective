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

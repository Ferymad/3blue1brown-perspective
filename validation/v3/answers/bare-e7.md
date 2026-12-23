## Turn 1

The short answer is **1/3**. The longer answer is that your 1/2 is not random—it is the right answer to a slightly different question. Let's pin down which question the information actually answers.

Label the two children by birth order, older and younger. Before you hear anything, independence and the 50/50 rule give four equally likely possibilities:

| Older | Younger | Probability | "At least one boy" true? |
|---|---|---|---|
| Boy | Boy | 1/4 | yes |
| Boy | Girl | 1/4 | yes |
| Girl | Boy | 1/4 | yes |
| Girl | Girl | 1/4 | no |

"At least one is a boy" is a statement about the **pair**. It rules out only Girl-Girl. It does not say "the older one is a boy" or "the younger one is a boy"; it only says the pair is not two girls. So three rows survive: BB, BG, and GB. Because all four rows started out equally likely and we simply ruled one out, the three survivors are still equally likely. Only one of them—BB—has two boys. Therefore

\[
P(BB \mid \text{at least one boy}) = \frac{1/4}{3/4} = \frac13.
\]

Another way to see the count: "exactly one boy" can happen in two distinct ways—an older boy with a younger girl (BG), or an older girl with a younger boy (GB)—while "two boys" happens in only one way (BB). So among families with at least one boy, two-boy families make up one part and one-boy families make up two parts. That puts BB at one out of three, not one out of two. BG and GB are separate outcomes for counting purposes, just as heads-tails and tails-heads are separate outcomes when you flip two coins.

Where does 1/2 come from? It comes from quietly turning "at least one is a boy" into "this particular child is a boy." If I had said "the older child is a boy," then GB and GG would be eliminated, leaving only BB and BG, and the chance of BB would be 1/2. If I had said "I picked one of the two children at random, and that child is a boy," 1/2 would also be correct—because in a BB family any randomly chosen child is a boy, while in a mixed family a randomly chosen child is a boy only half the time. But "at least one is a boy" does not identify a child. In BG the boy is the older one; in GB the boy is the younger one; in BB both are boys. There is no fixed "other child" left over whose sex is still an independent 50/50.

That last point is worth pausing on. Independence describes how the family was formed before you learned anything. Once you condition on "at least one is a boy," the two children's sexes are no longer independent from your point of view: if you then learned that the older child is a girl, the younger child would have to be a boy. So "one is a boy, therefore the other is still 50/50" is using the wrong probability—the unconditional one—after conditioning on information about the pair.

The general habit is this: when information arrives, ask which complete outcomes are still possible and what their relative weights were before you filtered. "At least one" is information about the whole pair, so it leaves three equally likely pairs, not two. That is why the probability that both children are boys is **1/3**.

One reason this puzzle sparks arguments is that the answer depends on how the information was obtained. If the rule had been "I inspect a randomly chosen child and report that child's sex," then hearing "boy" would be different evidence, and 1/2 would be right. Here the information is simply the truth of the statement "at least one is a boy," which is the event we conditioned on above.

## Turn 2

Fair enough. The first explanation was still a bit abstract, so let me try a completely concrete version—and let's catch the 1/2 reasoning in the act.

Forget formulas for a moment. Imagine 400 two-child families in which the 50/50 rule holds exactly, the way it would in a perfect large sample. They come in four groups of 100:

- 100 BB families: older boy, younger boy
- 100 BG families: older boy, younger girl
- 100 GB families: older girl, younger boy
- 100 GG families: older girl, younger girl

I cross off the 100 GG families, because for them "at least one is a boy" is false. That leaves 300 families. Look at what is in those 300: 100 are BB, 100 are BG, and 100 are GB. If you pick one of those 300 families at random, the chance it is a BB family is 100 out of 300, or **1/3**.

Now look closely at the 1/2 story: "There's a boy, and the other child is 50/50." Why does that fail? Because "the other child" only makes sense after you have picked out a particular boy. Let's try to do that.

- If I tell you **the older child is a boy**, then GB and GG are out. Among the survivors, 100 are BB and 100 are BG. Now "the other child" is clearly the younger one, and the chance of BB is 100/200 = 1/2.
- If I tell you **the younger child is a boy**, then BG and GG are out. Among the survivors, 100 are BB and 100 are GB. Now "the other child" is the older one, and the chance of BB is again 1/2.
- But my actual statement was **"at least one is a boy."** That leaves both mixed groups in play. It does not tell you to look only at BG or only at GB; it lets both through. Those are 200 families total, versus 100 BB families.

The 1/2 argument treats "one boy and one girl" as a single alternative to "two boys." It isn't single: it is two equally likely alternatives, BG and GB. So the real split is one part BB to two parts mixed.

Here is the same point in one small table:

| What I tell you | Ruled out | Still possible | Chance both boys |
|---|---|---|---|
| Older is a boy | GB, GG | BB, BG | 1/2 |
| At least one is a boy | GG only | BB, BG, GB | 1/3 |

"At least one" is weaker information than "the older one is a boy": it rules out only GG, so it leaves an extra mixed family type alive. That extra survivor is the whole difference between 1/3 and 1/2.

If you want an even smaller test case, use coins. Flip two fair coins, and suppose I tell you at least one is heads. The possible results are HH, HT, TH (TT is ruled out). Only HH is two heads, so the chance is 1/3. If instead I tell you the first coin is heads, only HH and HT remain, so it is 1/2. It is the same trap: "one is heads, so the other is 50/50" secretly assumes you know which coin is heads.

The one-sentence version: 1/2 is what you get when you know which child is a boy; 1/3 is what you get when all you know is that the pair is not two girls. In your puzzle, you know only the second thing.

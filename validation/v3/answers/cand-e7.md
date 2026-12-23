## Turn 1

Your 1/2 is not a silly answer. It is the right answer to a slightly different sentence, and the whole puzzle lives in the difference.

Let me give you a prediction to make first. In a two-child family, which is more common: two boys, or one boy and one girl? Take a moment to guess before reading on. My guess is that "about equally common" feels natural. In fact, one boy and one girl is twice as common as two boys. That asymmetry is the whole problem.

Write the children in birth order, older first. There are four possible families, and because each birth is an independent, equally likely boy or girl, all four are equally likely:

| older | younger | family |
|---|---|---|
| B | B | two boys |
| B | G | one of each |
| G | B | one of each |
| G | G | two girls |

Each row has probability 1/4. Notice that "one boy and one girl" fills two rows. It matters which child is the boy, even if it does not matter when you are only counting. "Two boys" fills one row.

Now use the fact I gave you: at least one of the children is a boy. That eliminates the last row, GG, and nothing else. What remains is

BB, BG, GB.

These three rows were equally likely before, and the same condition has been applied to each, so they are still equally likely. Each now carries probability 1/3. Only one of them is BB. Therefore

P(two boys | at least one boy) = (1/4)/(1/4 + 1/4 + 1/4) = 1/3.

You were not choosing between "two boys" and "one boy and one girl" with equal odds. You were choosing among three equally likely arrangements, and two of them contain one child of each sex. That is why the answer is not 1/2.

So where does the 1/2 come from? I think it comes from quietly turning my statement into one about a particular child. The thought is something like: "Fine, one of them is a boy. Call him the boy. The other child is still a fair coin flip." That would be exactly right if I had singled out a child for you. But "at least one is a boy" does not single anyone out. It tells you something about the pair.

The contrast makes this sharper. Suppose I had said:

"The older child is a boy."

Then only BB and BG survive. GB is ruled out because its older child is a girl, and GG is ruled out too. Two equally likely rows remain, one of them BB, so the probability would be 1/2. If I had said "the younger child is a boy," the survivors would be BB and GB, and again it would be 1/2. Or if you had met one of the children, chosen at random, and seen that it was a boy, the answer would also be 1/2. That last procedure makes BB twice as likely as BG or GB to produce the boy you met: a BB family has two boys to choose from, while a mixed family has only one. Either way, some particular child has been singled out. "At least one is a boy" keeps both BG and GB alive, because it does not tell you whether the boy is the older or the younger child.

A concrete count might help. Imagine 400 two-child families. About 100 would be BB, 100 BG, 100 GB, and 100 GG. I tell you the family has at least one boy, so you cross out the 100 all-girl families. Three hundred remain. One hundred of those are BB. So the chance is 100/300 = 1/3. Among those same 300 families, 200 have one boy and one girl. If you bet on "one of each" against "two boys," you should win twice as often, so your fair payout would be twice the stake, not the same.

Here is a new case to try. A family has three children, each an independent, equally likely boy or girl. I tell you at least one is a boy. What is the probability that all three are boys? Try it before reading on.

There are 2^3 = 8 equally likely birth orders: BBB, BBG, BGB, BGG, GBB, GBG, GGB, GGG. "At least one boy" removes only GGG, leaving 7. Only one of those 7 is BBB. So the probability is 1/7. If instead I had said "the oldest is a boy," the other two children would still be independent coin flips, so the probability of all boys would be 1/4. Once again, naming a particular child leaves fewer cases alive than a condition on the whole family.

A quick self-check: if I tell you the middle child is a boy, what is the probability that all three are boys? It is 1/4, because the oldest and youngest are still independent fair flips. If your instinct on the "at least one" version is 1/2, ask yourself which child it was that I supposedly identified. I never identified one.

The idea to keep is this: condition on exactly what the sentence rules out. "At least one is a boy" rules out only the all-girl family; it does not pick a boy and hand him to you. In the surviving list, BB is one equally likely arrangement, while "one boy and one girl" is two arrangements, not one.

One caveat about the wording, since this puzzle is famous for being slippery: the 1/3 answer treats my sentence as plain information, the way a truthful answer to "Is at least one of them a boy?" would be. If the person telling you had a choice about which true fact to mention and chose "at least one is a boy" only in some families and not others, the choice itself could carry extra information, and some reporting rules do lead to 1/2. For example, if parents of mixed-sex families decided by a coin flip which sex to mention, then hearing "at least one is a boy" would give 1/2. For the puzzle as stated, where the information is simply that the family is not GG, the answer is 1/3. The reason your 1/2 felt natural is not that the calculation is beyond you; it is that you were answering a question in which a particular boy had been pointed out. Nothing in "at least one" does that pointing.

## Turn 2

Let me try a different way in. I think the sentence that needs shaking loose is this one: "Okay, one of them is a boy, so the other one is a coin flip." That sentence is one small step away from right. It is right if I have handed you a particular boy. I never did. Let me show you what that looks like instead of saying it again.

Imagine I put three cards on the table. Each card stands for one of the kinds of two-child family that has at least one boy:

Card 1: two boys.

Card 2: an older boy and a younger girl.

Card 3: an older girl and a younger boy.

Those are the three possibilities left once "at least one is a boy" rules out the all-girl family. They are equally likely: they come from the four equally likely birth orders by deleting only GG. Now I ask you to pick one card without looking. What is the chance you pick Card 1? One out of three. That is the entire answer. The mixed-sex case is not one card; it is two cards, depending on which child is the boy.

Now try the "other child" thought on each card. On Card 3, the boy is the younger child, and the other child is his older sister. On Card 2, the boy is the older child, and the other child is his younger sister. Only on Card 1 is the other child a boy. So in two of the three cases, the child who is not the boy is a girl. The "other child is a girl" outcome is twice as common as "the other child is a boy," because there are two different ways for the boy to have a sister. One way to have a brother, two ways to have a sister. Hence 1/3, not 1/2.

Here it is as a bet, which makes the same point with money. Suppose I choose one of the three cards at random behind my back. I offer you this wager: if it is Card 1, you win $10; if it is Card 2 or Card 3, I win $10. Would you take it? If you thought the chance of two boys was 1/2, this would look fair. But I win on two cards and you win on one, so I would win twice as often as you. You should only accept if your win pays $20 rather than $10. Your 1/2 was charging even odds for an event that happens one time in three.

Here is the easiest check of where the missing case went. Suppose instead I tell you, "The older child is a boy." Which cards survive? Card 1 and Card 2. Card 3 is gone because its older child is a girl. So for that sentence the answer really is 1/2. The two sentences sound close, but they leave different cards on the table: "the older child is a boy" throws away Card 3, while "at least one is a boy" keeps it. That is the only difference between the two problems.

So the next time 1/2 feels obvious, pause and ask: "Which boy am I talking about?" If you find yourself pointing to one, notice that I did not point. I told you something about the family as a whole: it is not the all-girl family. Three cards fit that description, and only one of them has two boys.

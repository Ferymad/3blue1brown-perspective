# What the attention heatmap is actually showing

You've probably seen the picture: tokens down the left, the same tokens across the top, a grid of cells, some bright, with a caption saying the model is "looking at" those tokens. The picture is worth taking seriously, because it is a real intermediate quantity inside the model, not an illustration. But the caption compresses three things. A transformer has no single gaze: it has many heads at many layers, each producing its own grid for each prompt. A bright cell is a mixing proportion, not a measure of importance. And the thing being mixed, the value vector, is not in the picture at all. The quickest way to see what the cells mean is to compute one by hand.

## Three tokens and one heatmap

Take the tokens "the", "cat", "sat", and one head with two dimensions (d_head = 2). At this layer each token has a vector x_i in the residual stream. A head doesn't compare those vectors directly. It multiplies each one by three learned matrices:

```
q_i = W_Q x_i        (query: what position i is looking for)
k_i = W_K x_i        (key:   what position i advertises)
v_i = W_V x_i        (value: what position i hands over if chosen)
```

The names come from database lookup, but there is no stored table; keys and values are computed on the fly from the tokens. Query and key live in a d_head-dimensional space where a dot product is supposed to mean "this key matches this query". The value is what actually gets passed along.

I picked these numbers so the arithmetic stays clean. No trained model has exactly these values; the shapes, not the digits, are the point.

| token | q (query) | k (key) | v (value) |
|---|---|---|---|
| the | (1, 0) | (1, 0) | (1, 0) |
| cat | (0, √2) | (0, 1) | (0, 1) |
| sat | (√2, 0) | (−1, 1) | (1, 1) |

For each query i and key j, the head computes `s_ij = (q_i · k_j) / √d_head`. The dot product is large when the query and key point in similar directions. The √2 division is the standard 1/√d_head scaling, which I'll come back to. Since this is a decoder-only model, position i may only read positions j ≤ i. Positions to the right get score −∞ before the softmax, which becomes weight zero. That is the causal mask.

The scores come out as:

```
                 key: the    cat    sat
query: the          0.71     -∞     -∞
       cat          0.00     1.00   -∞
       sat          1.00     0.00  -1.00
```

Row "sat", for instance, is q_sat = (√2, 0) dotted with the three keys and divided by √2: 1.414/1.414 = 1, 0, and −1.414/1.414 = −1.

Now softmax each row separately: exponentiate and divide by the row's sum. The −∞ cells become 0:

```
                 key: the    cat    sat
query: the          1.000    0      0
       cat          0.269    0.731  0
       sat          0.665    0.245  0.090
```

That matrix is the heatmap. Rows sum to 1. Row "the" has to put everything on "the", the only token it can see. Row "cat" splits 26.9% / 73.1% between "the" and "cat". Row "sat" is 66.5% "the", 24.5% "cat", 9.0% "sat". Shade the cells by these numbers and you have the picture, for three tokens and one head. The upper right is blank because of the mask; in an encoder-only model like BERT there is no causal mask and the matrix is full.

The weights are only half the operation. The other half is what gets mixed. The output at "sat" is

```
o_sat = 0.665·v_the + 0.245·v_cat + 0.090·v_sat
      = 0.665·(1, 0) + 0.245·(0, 1) + 0.090·(1, 1)
      = (0.755, 0.335).
```

The outputs at "the" and "cat" are (1.000, 0.000) and (0.269, 0.731). Each row is a recipe; the value vectors are the ingredients. Row i says what fraction of each allowed token's value goes into the blend at position i. The output is a new vector, not a token, and it is added back to the residual stream at position i for later layers to read.

Two things are worth noticing. Nothing in this calculation knows that "sat" is a verb or "the" an article; the head only dots queries with keys and averages values. Whatever linguistic competence shows up in a real head was learned by adjusting the matrices so useful matches score high and useful content lands in the values. And softmax runs across a row: row sums are 1, column sums need not be. The first column here sums to about 1.93, so a bright column means many queries draw from that token, not that it is globally important.

## From one head to the whole model

For a whole sequence, stack the T token vectors into X (T × d_model). Then

```
s_ij = q_i · k_j / √d_head
a_ij = exp(s_ij) / Σ_{j' ≤ i} exp(s_ij')
o_i  = Σ_{j ≤ i} a_ij v_j
```

or, as matrix operations:

```
Q = X W_Q^T,  K = X W_K^T,  V = X W_V^T
S = Q K^T / √d_head,  with -∞ above the diagonal
A = softmax(S), applied row by row
O = A V.
```

This is scaled dot-product attention. The heatmap is A; the tensor your layer returns is O, not A. For one new token during generation, you compute its query and its own key and value, compare the query against the keys of all positions up to and including itself, and take the weighted sum of the values. Earlier rows don't change in a causal model, because they only depended on earlier positions. That's what the KV cache stores.

The learned parameters are W_Q, W_K, W_V; the heatmap is not a parameter. It is computed fresh from each input. That is what content-dependent means here: the pattern of connections is chosen by the tokens, not fixed in advance. The same weights on a different prompt give a different matrix.

A real layer has H heads, not one, each with its own W_Q^h, W_K^h, W_V^h, usually with d_head = d_model / H. A 7B-class model might have d_model = 4096, H = 32 heads of size 128, and 32 layers. Each head computes its own A and O_h. The O_h are concatenated, mixed by a learned W_O, and added to the residual stream: x_i ← x_i + W_O [O_i^1; ...; O_i^H]. Then comes normalization and a position-wise MLP. In a standard block, attention is the only operation that mixes across positions; the MLP works one position at a time, and the residual stream is the shared state every layer reads and writes.

So a 32-layer, 32-head model produces 1,024 matrices of size T × T for a single prompt. At T = 2,000 that is over four billion cells, about two billion in the unmasked lower triangle. A heatmap in a blog post is one head at one layer, or some average. It cannot be "the model's attention" in the singular, because there is no such object.

A few design notes:

- **Why separate Q and K?** The score should say whether position j has what position i is looking for. Using the same vector on both sides, x_i · x_j, only says the two token states look alike. It cannot express "I am a pronoun looking for a singular antecedent" or "I am a verb looking for my subject", where one side asks and the other advertises. Two projections let a token be a good key for one query and a poor key for another, so the dot product becomes a learned compatibility test rather than raw similarity.
- **Why divide by √d_head?** If q and k have roughly independent entries of variance 1, their dot product has variance d_head, so its standard deviation grows like √d_head. At d_head = 128, unscaled scores have standard deviation around 11, and gaps of a few units saturate softmax: one weight goes to 1, the rest to nearly 0, and gradients to the unchosen keys vanish. Dividing by √d_head brings the score scale back near 1. It is a conditioning device; some models add learned temperatures or normalizations on top.
- **Why softmax?** It makes weights positive and summing to 1, differentiably, and only differences within a row matter, since a constant shift cancels. It lets a head be sharp or diffuse. A hard argmax would choose one position and discard the rest, and you could not train through the choice in the usual way. A softmax-weighted sum is a convex combination of the values, so the output stays inside their convex hull rather than growing with sequence length.

A dot product has no idea which token came first. Position is injected separately, in current LLMs usually by rotating q and k by position-dependent angles (RoPE), which is what makes "look at the token just before me" learnable.

## Reading a real heatmap

With that in hand, here is the checklist I run on any attention picture.

1. **What layer and head is it? If it is an average, over what?** Averaging can hide the story. Suppose head 1 puts all its weight on "trophy" and head 2 all its weight on "suitcase"; the averaged row shows a calm 50/50 split, while the computation had two sharp reads, concatenated and mixed later by W_O. Averaging layers is worse, since layer 4 and layer 20 are not working in the same basis. In PyTorch's nn.MultiheadAttention, weights from need_weights=True are averaged across heads unless you pass average_attn_weights=False; Hugging Face's output_attentions=True gives one matrix per layer per head. The plot you saw may already be an average.
2. **Which axis is query and which is key?** Usually rows are the queries and columns are the keys, but some plots transpose. For decoder-only self-attention, row i should only be lit in columns ≤ i. A picture that is not lower triangular is not causal self-attention, or it is an encoder, or it is not raw weights.
3. **Is it raw attention or something rolled up?** Some maps are raw A; others are attention rollout or gradient-based attribution, which combine layers or ask about influence on the output. They answer different questions.
4. **Where are the bright cells?**

A few patterns recur, though none is a law. In many models, lots of early heads are local: the diagonal or the stripe just below it is bright, so each token mostly reads itself and its neighbours. Other heads, often in the middle layers, pick up relations: a verb on its subject, a pronoun on a candidate antecedent, an adjective on the noun it modifies. In "The trophy didn't fit in the suitcase because it was too big", a head's row for "it" may be spread over "trophy" and "suitcase", with the balance being what the model has to resolve.

There is also the induction pattern: if A appears again after an earlier "A B", the head at the second A attends back to the B that followed the first A, letting the model copy what followed A last time. Researchers have linked such heads in small models to in-context learning. Don't over-read the labels, though: a head can behave differently on different prompts, most heads have no tidy job description, and the labels are things observers attach afterward.

You may also see a bright first column even when the first token is boring punctuation. In some autoregressive models, some heads dump attention there as a no-op, or "sink", because softmax has to put its weight somewhere even when the row has nothing useful to read. It is a reminder that weight is a routing fact, not the model telling you the token matters.

## What the heatmap hides

Here is a question to predict before reading on. Go back to the toy matrix. Keep the queries and keys exactly as they are, so the heatmap stays identical, but change the value of "the" from (1, 0) to (0, 0). What is the new output at "sat"? And what does the heatmap now say about the model's behavior at "sat"?

The new output is 0.245·(0, 1) + 0.090·(1, 1) = (0.090, 0.335). The heatmap has not changed. Row "sat" still says 66.5% from "the", and the contribution from "the" is zero. Push it the other way: set v_the = (100, 0), and the same row produces an output of about (66.6, 0.335), weights unchanged. A cell reading 0.665 can mean a huge contribution or none. The weight gives the fraction; the value gives what is being mixed.

That is the cleanest counterexample I know to reading attention weights as importance, and it is not confined to toy numbers. A trained head can put nearly all its weight on a token whose value is small or cancelled after W_O and the rest of the network. Conversely, a token can matter a great deal while having small weight in the head you are looking at, because another head or a later layer reads it; and the current token sits in the residual stream directly, without needing to be attended to. Attention weights are an intermediate routing quantity, not a causal account of the final prediction. The phrase "attention is not explanation" is, at the mechanism level, just this: A is a matrix inside the computation, not the computation's conclusion.

The rest of the network is hidden too. This head's output is added to the residual stream, mixed with other heads through W_O, then read again by the next layer and the MLP. Later components can amplify, overwrite, or ignore it. And the values are where the content lives; they carry "trophy", "suitcase", or "the previous token was a noun" into the readout. The heatmap never shows them.

## A few checks

Here is a quick calculation to see whether the softmax part has landed. A row has scores (2, 0) over two keys. What are the weights? What happens if you add 5 to both scores, and what happens if you double both scores?

The weights are e²/(e² + 1) = 7.389/8.389 ≈ 0.881 and 1/8.389 ≈ 0.119. Adding 5 gives (7, 5); the common factor e⁵ cancels, so nothing changes. Doubling gives (4, 0): 54.598/55.598 ≈ 0.982 and 0.018. Scaling the scores sharpens the distribution; shifting them does nothing. That is why softmax depends on differences and on the scale of the scores, and why the 1/√d_head factor matters.

A transfer question. A heatmap from a translation model has 6 rows and 11 columns, rows sum to 1, and there is no visible triangular structure. Is this self-attention on one sequence? What are the rows and columns, and what does a bright cell at row 3, column 7 mean?

Almost certainly cross-attention: the rows are the six target (decoder) positions, the columns are the eleven source (encoder) positions. Row 3 is the query from the third target token, column 7 is a source token's key, and the cell is the fraction of this head's value mixture at target position 3 that came from source position 7. A rectangular matrix rules out plain self-attention; a square one would not prove it, since source and target can have equal length. In an encoder-decoder model, the decoder's own self-attention is the causal square one; this one is where the target reads the source.

If you want to feel the mechanism rather than just read it, the whole head fits in a notebook:

```python
import numpy as np

def softmax(z):
    z = z - z.max(axis=-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=-1, keepdims=True)

# x: T x d_model; Wq, Wk, Wv: d_head x d_model
q, k, v = x @ Wq.T, x @ Wk.T, x @ Wv.T        # each T x d_head
scores = q @ k.T / np.sqrt(d_head)             # T x T
scores += np.triu(np.full_like(scores, -np.inf), k=1)  # causal mask
A = softmax(scores)                            # the heatmap
out = A @ v                                    # T x d_head, then concat + W_O
```

Set one row of v to zero and watch out change while A stays fixed. Remove the causal mask and see the upper triangle fill in. Scale the scores by 0.1 or 10 before the softmax and watch the rows flatten or sharpen. Reading gives you the click; typing it and breaking it is what makes the click stick.

## What I simplified

The toy numbers are engineered. The named head roles are patterns observers have found in some models, not a parts list every transformer has. I described standard decoder-only attention with one key/value projection per head. Encoder-only models drop the causal mask; encoder-decoder models add cross-attention where K and V come from the encoder. Grouped-query attention, sliding windows, attention biases, and extra normalizations change the bookkeeping, not the core picture. FlashAttention computes the same A and O without storing the full T × T matrix, an efficiency trick rather than a different mechanism. And some pictures labeled "attention" are rolled-up or attribution scores rather than raw A, so check the caption.

The sentence I would keep: attention is a learned, content-dependent weighted average. A query from position i is dotted with the keys of the positions it may see, a row-wise softmax turns those scores into fractions summing to one, and the output is those fractions applied to the values. The heatmap is that matrix of fractions for one head at one layer. It is a real window into the mechanism, and not a picture of the model's gaze, its importance judgments, or its final answer.

The question I would ask next: what is actually in the value vectors, and how would you test whether a bright cell matters? Ablate it: zero the value at the attended position, or the head's output, and see whether the prediction changes. Then ask which later components read what this head wrote into the residual stream. That is where a single matrix turns into a circuit.

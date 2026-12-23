# Explanation judging packet 2 — E4–E5

Each item below gives the learner prompt and two anonymized answers. Score each answer independently against the rubric and reference notes. Do not try to guess the arm. For E7, score Turn 1 and Turn 2 separately for each transcript.


---

## Item E4

### Learner prompt

> I'm a working software engineer. I know dot products and softmax, and I've used transformer APIs, but I've never really understood what attention is doing. I saw a heatmap that shows which tokens the model "looks at." Explain how attention works, and use that heatmap idea to show me what's going on. I want the real mechanism, not just the metaphor.

### Answers

### X05

# Attention, from the inside out

The heatmap you saw is not an illustration someone drew to describe the model. It is a plot of an actual matrix the model computed, usually called an **attention matrix** or **attention pattern**. For a fixed head in a fixed layer, "token i looks at token j" has an exact meaning: the query vector built from position i had a high dot product with the key vector built from position j; the row-wise softmax therefore assigned a large weight to j; and j's value vector consequently made up a large fraction of what that head mixed into position i.

The rest of this answer unpacks that sentence, derives the matrix, works through a small example, and then reads a heatmap cell by cell, including the ways the "looks at" metaphor misleads.

## 1. The setup: one vector per token, and a need to move information between positions

A transformer does not see words. It sees token IDs from a tokenizer: common words may be one token, rarer words are split into subword pieces, and there may be special tokens such as BOS. An embedding matrix maps each ID to a vector of length `d_model`; positional information is added or injected too. For a prompt of T tokens, a layer starts with a matrix `X` of shape `T × d_model`, one row `x_i` per position. That row is often called the **residual stream** at position i: the model's current working state for that token, which each block reads from and writes back to.

A transformer block has two main operations. The MLP applies the same small network to each row independently; it never moves information between positions. Attention is the cross-position operation: every position gathers a weighted mixture of information from some positions and adds the result back into its own row. For the prefix "The cat sat on the mat because it was", the representation at "it" has to pick up something from "cat" (or "mat") to support a good guess at the next word. Attention is how information gets from one position's row to another's.

A quick word on order: the attention formula below sees only a set of rows, with no built-in left-to-right notion. Order enters through positional encodings. GPT-2 adds learned position embeddings at the input. RoPE (used in Llama and many recent models) rotates queries and keys by position-dependent angles, so the dot product depends on relative offset. ALiBi adds a distance-dependent bias to the scores. Causal models also explicitly restrict which positions may be seen. These details explain why real heatmaps are full of diagonal and local patterns.

## 2. One head, line by line

Fix one layer and one head in that layer. The layer input is `X` with shape `T × d_model` and rows `x_i`. The head has three learned weight matrices `W_Q`, `W_K`, `W_V`, each of shape `d_model × d_head`. It forms:

```
Q = X W_Q        K = X W_K        V = X W_V          (each T × d_head)
```

`Q`'s i-th row is the query `q_i`; `K`'s j-th row is the key `k_j`; `V`'s j-th row is the value `v_j`. In GPT-2 small, `d_model = 768` and `d_head = 64`; Llama 3 8B uses `d_model = 4096` and `d_head = 128`. Each head works in a much smaller subspace than the residual stream. (Some implementations fuse the three projections into one `d_model × 3·h·d_head` matrix; the arithmetic is identical.)

For an allowed pair of positions (i, j):

```
S_ij = (q_i · k_j) / √d_head                  scale the dot product
A_ij = exp(S_ij) / Σ_{j′ ∈ J(i)} exp(S_ij′)    softmax over allowed keys j′
o_i  = Σ_{j ∈ J(i)} A_ij v_j                  weighted average of values
```

In matrix form: `S = Q Kᵀ / √d_head`, then `A = softmax_rows(S)`, then `O = A V`. `S` is often called the attention scores or attention logits; `A` is the attention weights and is what heatmaps plot. Finally the head projects back to the model width and adds to the residual: `x_i ← x_i + o_i W_O`, where its output projection `W_O` has shape `d_head × d_model`. (In a multi-head layer, the per-head `W_O` blocks together form one big output projection; see Section 5.) Layer normalization, biases, dropout, and residual scaling vary by architecture; none of them alter this core recipe. When Q, K, and V all come from the same `X`, this is **self-attention**; when Q comes from a different sequence than K and V, it is **cross-attention**.

### Queries and keys: where the scores come from

The score is a dot product between `q_i`, a learned linear function of position i's current vector, and `k_j`, a learned linear function of position j's. High score means the two vectors point in compatible directions in the head's learned feature space. Since both are linear in the inputs,

```
S_ij ∝ q_i · k_j = x_iᵀ (W_Q W_Kᵀ) x_j .
```

So each head is a learned, generally asymmetric, rank-at-most-`d_head` bilinear way of comparing two token representations. A useful mnemonic: the query is "what this position is trying to find," the key is "what this position offers as a match." These are roles assigned by the arithmetic, not human-designed meanings. Training never says "this direction means pronoun antecedent"; gradient descent adjusts `W_Q` and `W_K` because certain alignments help lower the downstream loss.

Keeping `W_Q` and `W_K` separate matters: it lets "i finds j relevant" be true without "j finds i relevant" being true, and it lets the features used for matching differ from the features used for deciding relevance. Keeping `W_V` separate matters for a related reason: what you match on (the key) need not be what you retrieve (the value).

### Why divide by √d_head

If the components of `q_i` and `k_j` are roughly independent with variance around 1, their dot product is a sum of `d_head` terms and has standard deviation around `√d_head`. Without the division, logits would spread out more as heads get wider; the softmax would approach a one-hot vector, and its gradients would become small. Dividing by `√d_head` keeps the logit scale roughly independent of head size. It acts like a fixed inverse temperature: if a trained head produces large-norm queries and keys, its distribution will be sharper; if small, flatter. In the toy example below, dropping the `√2` would turn weights `(0.102, 0.848, 0.050)` into `(0.047, 0.936, 0.017)`.

### Masking: which positions are in `J(i)`

Before the softmax, scores for disallowed positions are set to `−∞`. Since `exp(−∞) = 0`, those positions get zero weight and drop out of the denominator as well. In a decoder-only language model (GPT, Llama, and most chat models), position i may attend only to `j ≤ i`; the future is masked out. In a bidirectional encoder such as BERT, all real tokens are allowed. In cross-attention, queries come from the target/decoder sequence and keys/values from the source/encoder sequence, so rows and columns can have different lengths. Padding masks and sliding-window masks are further variants; all of them simply change the allowed set `J(i)`.

### Softmax: the heatmap is a row of probabilities

You already know softmax; the only thing to pin down is the axis. It is applied independently to each row i, across the key positions j. Row i is therefore a probability distribution over allowed positions: all entries are in `[0, 1]` and `Σ_j A_ij = 1`. That is what makes the heatmap row-normalized. It is a distribution over *where to take values from*, not a distribution over vocabulary items or meanings.

### Values: what actually gets moved

The output row is `o_i = Σ_j A_ij v_j`. This is a convex combination of value vectors: it lies in their convex hull. If one weight is near 1, the head's output is nearly that token's value vector (a soft copy); if weights are spread, it is a blend. The values are not raw word embeddings or the token vectors themselves; `v_j` is a learned projection of position j's contextualized vector. Also note the direction of dependence: `A` is computed from `Q` and `K` alone. The values do not decide who attends to whom. If you changed `V` while holding `Q` and `K` fixed, the heatmap would not move; only the mixture would change. During training, of course, all four projections are shaped together by the loss.

## 3. A small worked example

Pretend the prompt has three tokens, `The cat sat`, and focus on the last token, `sat`, in a head with `d_head = 2`. (Real heads are 64 or 128 dimensional; two keeps the arithmetic visible. The vectors below are hand-chosen; a trained model learns its own. Real tokenizers may also split words; here each word is one token.)

Let the query at `sat` be `q_sat = (2, 1)`, and let the keys be:

| key token `j` | `k_j` | `q_sat · k_j` | divided by `√2` | `exp(logit)` | weight `A_sat,j` |
|---|---|---|---|---|---|
| The | (1, 0) | 2 | 1.414 | 4.113 | 0.102 |
| cat | (2, 1) | 5 | 3.536 | 34.313 | 0.848 |
| sat | (0, 1) | 1 | 0.707 | 2.028 | 0.050 |

The exponentials sum to about `40.455`, giving the weights in the last column (they sum to 1). Suppose the value vectors are `v_The = (0, 1)`, `v_cat = (1, 0)`, `v_sat = (0, -1)`. Then

```
o_sat = 0.1017·(0,1) + 0.8482·(1,0) + 0.0501·(0,-1)
      ≈ (0.848, 0.052) .
```

As one row of a heatmap, this is approximately `The 0.10, cat 0.85, sat 0.05`: a bright cell at `(sat, cat)`. The reading: at this head and layer, the query at `sat` matched the key at `cat` most strongly, so about 85% of the head's output at `sat` is cat's value vector (projected by `W_O`). Notice what this does and does not say: it says nothing yet about whether `cat` is important for the final next-token prediction. That depends on what `v_cat` encodes, how `W_O` maps it, and what later layers do with it.

## 4. Reading the heatmap

A full self-attention heatmap is `T × T`: one row per query position and one column per key position. Row i shows how position i distributes its value-mixing weight; column j shows which queries pull from position j. Cell `(i, j)` is `A_ij`. Most visualizations use rows as queries and columns as keys, but check the axis labels. Color is `A_ij`, possibly on a transformed scale.

### A synthetic heatmap you can completely decode

The following matrix is hand-designed, not measured from a trained model. Take six tokens `The cat sat on the mat` and a causal head in which every position after the first puts 60% of its weight on itself and 40% on the immediately preceding token; the first position puts 100% on itself.

| query ↓ \ key → | The | cat | sat | on | the | mat |
|---|---|---|---|---|---|---|
| The | █ 1.00 | · | · | · | · | · |
| cat | ▒ 0.40 | ▓ 0.60 | · | · | · | · |
| sat | · | ▒ 0.40 | ▓ 0.60 | · | · | · |
| on | · | · | ▒ 0.40 | ▓ 0.60 | · | · |
| the | · | · | · | ▒ 0.40 | ▓ 0.60 | · |
| mat | · | · | · | · | ▒ 0.40 | ▓ 0.60 |

Every row sums to 1. The upper-right triangle is empty because this is a causal decoder: those keys are in the future. The bright band immediately below the main diagonal is the routing rule: each position pulls 40% of its value mixture from its predecessor. Reading row `sat` literally: `o_sat = 0.4 v_cat + 0.6 v_sat`. Real previous-token heads are noisier versions of this kind of pattern; the point is that a stripe in a heatmap is a routing rule you can read directly.

### Common patterns and what they mean mechanically

| What the picture shows | Mechanical reading | What it is often associated with |
|---|---|---|
| Bright main diagonal | Row i puts much of its weight on column i: the token's query matches its own key | Self-mixing / default retention; common in many heads and layers |
| Bright band one cell below the diagonal | Row i pulls from i−1 | Previous-token heads, documented in GPT-2 and other transformers; useful for local syntax and shifting information forward |
| Bright band at some fixed offset k | Row i pulls from i−k | Positional / local heads; often shaped by positional encodings |
| A bright first column (or a few fixed columns) across many rows beyond the first | Many different queries allocate mass to one token | **Attention sink** / BOS token: softmax must put mass somewhere, and a head may learn to dump unused mass on a token whose value acts as a near no-op or bias |
| Scattered bright cells that line up when a pattern repeats | At a repeated `A`, the query matches the token that followed the previous `A` | **Induction / copying heads**: a known circuit behind in-context pattern completion |
| Bright cells chosen by content | The query matches keys that carry relevant learned features | Retrieval, coreference, or semantic heads; e.g., "it" pulling from "cat" |
| A nearly uniform row | All allowed keys have similar scores | Broad averaging; may be a smoothing operation or an unselective head |

A few well-documented cases make the table concrete. In GPT-2, researchers have found **previous-token heads** whose rows put large weight on the preceding token, and **induction heads** that attend from a token to the token that followed its previous occurrence. In a repeated sequence like `... A B ... A`, an induction head's row at the second `A` has a bright cell at the earlier `B`; that lets the model copy `B` as a prediction for what comes after the second `A`. This is one of the clearest known mechanisms for in-context learning (Olsson et al., 2022). **Attention sinks** appear in many decoder models, especially with long contexts: the first token or a small set of initial tokens absorb a large share of attention across many rows. A bright sink cell does not mean the first token is semantically central; it often functions as a harmless place to put probability mass that a head does not need (Xiao et al., 2023).

### A semantic row: "it" and its antecedent

Now consider a different head on "The cat sat on the mat because it was tired." A coreference-like head might have a row at `it` with something like 0.55 on `cat`, 0.25 on `mat`, and the remaining 0.20 spread over itself and other positions. (Again, invented numbers for a hypothetical head; the point is the reading.) Then `o_it` is a blend whose largest component is `v_cat`: the head is moving a large fraction of cat's value vector into the `it` position. For this to help predict `tired`, `v_cat` must encode something useful and `W_O` plus later layers must write it into the residual in a usable form. The heatmap shows the routing; the value projection and output projection supply the content. The classic visualization in which the row for "it" puts weight on "animal" is this kind of pattern.

### What the shape tells you

- Square, upper-right triangle empty: causal decoder-only self-attention. Each row sees only itself and earlier tokens.
- Square, full: bidirectional self-attention, typical of encoder models such as BERT. (Prefix-LM or other hybrid masks exist and produce other shapes.)
- Rectangular: cross-attention. Rows are target/decoder positions; columns are source/encoder positions. The row at a translated word shows which source words its query draws from. A tool may transpose this; read the labels.
- One row rather than a square: likely a single query token's row, or an average over positions.

Also remember that the axes are tokens, not words: subword pieces, leading spaces, punctuation, and special tokens (BOS/EOS) can be cells. A bright first column may simply be a BOS sink.

## 5. One heatmap is one head in one layer

A layer does not have one attention pattern; it has `h` of them. Each head `h` has its own `W_Q`, `W_K`, `W_V`, produces its own `A` and output `O`, and all heads read the same layer input `X`. The head outputs are concatenated along the feature dimension to `T × (h·d_head)` and passed through the layer's output projection `W_O` of shape `(h·d_head) × d_model`, then added to the residual. Equivalently, split `W_O` into per-head blocks and sum the projected outputs. Usually `d_head = d_model / h`.

For scale: GPT-2 small has 12 layers, 12 heads per layer, `d_model = 768`, and `d_head = 64`, so one forward pass computes 144 attention matrices, each `T × T`. The original Transformer base used `d_model = 512`, 8 heads of size 64 per layer. Grouped-query attention (used by Llama 3 8B, for example: 32 query heads, 8 key/value heads) makes several query heads share a set of keys and values to shrink the KV cache; each query head still gets its own attention pattern over the shared keys.

Here is a compact PyTorch sketch of multi-head attention, including the tensor you would plot:

```python
import torch

def attention(X, Wq, Wk, Wv, Wo, n_heads, causal=True):
    """X: (T, d_model). Wq, Wk, Wv: (d_model, n_heads*d_head).
       Wo: (n_heads*d_head, d_model). Returns (output, per-head A)."""
    T, _ = X.shape
    Q, K, V = X @ Wq, X @ Wk, X @ Wv
    d_head = Q.shape[1] // n_heads

    # (T, h*d_head) -> (h, T, d_head)
    Q = Q.view(T, n_heads, d_head).transpose(0, 1)
    K = K.view(T, n_heads, d_head).transpose(0, 1)
    V = V.view(T, n_heads, d_head).transpose(0, 1)

    scores = Q @ K.transpose(-2, -1) / d_head ** 0.5       # (h, T, T)
    if causal:
        future = torch.triu(
            torch.ones(T, T, dtype=torch.bool, device=X.device), diagonal=1
        )
        scores = scores.masked_fill(future, float("-inf"))

    A = torch.softmax(scores, dim=-1)                      # ← the heatmaps
    O = (A @ V).transpose(0, 1).reshape(T, n_heads * d_head)
    return O @ Wo, A
```

This omits normalization, biases, and dropout. A real block typically does something like `X = X + attention(norm(X), ...)`, then `X = X + mlp(norm(X))`, with pre- or post-norm conventions varying by model.

### Why more than one head?

A single softmax row can produce only one weighted average, one routing choice per position. Different heads can route along different learned features at the same time: one may mostly carry the previous token's value forward, another may connect a pronoun to a noun, another may copy from an earlier matching pattern. Splitting the model width into several smaller heads also costs about the same number of attention parameters as one wide head (`4·d_model²` per layer for Q, K, V, and O projections when `h·d_head = d_model`), while giving several independent comparisons and value channels. Some trained heads are specialized; others are redundant or only loosely interpretable.

### Later layers attend over contextualized vectors

The input to layer 1 is essentially token embeddings plus positional information. The input to layer `ℓ` is the residual stream after earlier blocks have added their attention outputs and MLP transformations. So a key at layer 20 is not a lookup of the word "cat"; it is a projection of a vector that may already encode that this cat is the subject, that cats are animals, and whatever earlier heads decided was worth writing there. That is why deep-layer heatmaps can look semantic while early-layer ones often look positional or local. A late-layer row at `it` attending to the `cat` position is matching against a learned, context-dependent representation of that position; it does not mean the key literally stores the word "cat."

The "Transformer Circuits" framing (Elhage et al., 2021) gives names to the two halves of this: the **QK circuit** (the `W_Q`, `W_K` weights and the computation that produces `A`) decides the attention pattern, and the **OV circuit** (the `W_V`, `W_O` weights and how values are written) decides what content is moved. The heatmap visualizes the first half. The second half is where the effect on the model's behavior is realized.

### Where training comes in

No one codes these routing rules. Random initializations plus gradients from the task loss adjust all four projections. If sending information from the previous token helps lower next-token cross-entropy, gradient descent tends to make `q_i` align with `k_{i−1}`; if copying the token that followed an earlier occurrence of the same token helps, it tends to strengthen an induction circuit; heads for which no useful signal emerges may stay noisy, be pruned, or get repurposed. The heatmap is a record of a learned strategy, not a hand-written algorithm.

### From attention to the next token

After the last layer, the final residual at the last position is normalized and multiplied by an unembedding matrix (often tied to the token embedding matrix) to produce logits over the vocabulary; softmax gives the next-token distribution. Every head in every layer contributed an additive write along the way. For predicting the next token, only the last position's final residual goes to the output head, so only the last row of the final layer feeds the logits directly; all earlier rows and all other heads matter indirectly, through the vectors and keys that the last position reads. During training, all rows are computed in parallel with the causal mask, and each row is trained to predict the token after it.

## 6. What the heatmap does not tell you

**A weight is a mixing fraction, not a measure of importance.** Position j contributes `A_ij v_j` to `o_i`. The size and usefulness of that contribution depend on `A_ij`, on the norm and direction of `v_j`, and on what `W_O` and later layers do with it. A large weight on a token whose value carries little relevant signal can have almost no effect; a modest weight on a value pointing in a useful direction can matter a lot. Residual connections and multiple heads provide alternate routes, so a head can look decisive while ablating it changes nothing. Jain and Wallace (2019) showed that attention distributions can be altered substantially without changing predictions. That does not make attention meaningless, but it means a heatmap alone cannot justify "the model predicted X because it looked at token j." You also need to analyze values and output weights, run interventions, or establish a circuit.

**Heads can be redundant or polysemantic.** Some heads can be pruned with little loss on a given task (Voita et al., 2019); one head may participate in several unrelated behaviors; and many patterns resist a tidy human label. Interpretability work tends to find a few clean circuits, such as induction heads, among many messier heads. Labels like "the coreference head" are hypotheses about a mechanism, not built-in facts.

**A heatmap is conditional on input, layer, head, and checkpoint.** The same head can show a crisp pattern on one prompt and a diffuse one on another. Patterns also reflect positional encodings and the mask: some of the diagonal/local structure is built into the architecture. And weights from different layers are not directly comparable, because later layers operate on contextualized vectors and participate in longer computational paths.

**Averaging hides specialization.** If a tool averages over heads (or layers), a sharp previous-token pattern in one head and a sharp semantic pattern in another blur into a vague smear. Each row still sums to 1, but the structure that makes the picture interesting can disappear. Check whether the plot is per-head.

**Check that you are looking at probabilities.** Attention probabilities are nonnegative and each row sums to 1 (over allowed keys). If a heatmap has negative cells or rows that do not sum to 1, it may be plotting pre-softmax logits, a gradient-based attribution, or something else.

## 7. Practical notes for transformer APIs

**Getting the matrix out.** In Hugging Face-style models, `output_attentions=True` returns an `attentions` tuple with one tensor per layer, usually shaped `(batch, heads, T, T)`, after the softmax. For causal models the upper triangle is zeros. Fused kernels such as FlashAttention compute the same operation but do not materialize the full matrix in memory, so they may not expose it; use an eager/attention-returning implementation or compute `Q`, `K`, and `A` yourself from the projections. In PyTorch `nn.MultiheadAttention`, `need_weights=True` returns `attn_output_weights`, but it averages across heads by default; pass `average_attn_weights=False` to get `(batch, heads, T, T)`. Plotting the default average is an easy way to make an interesting heatmap look uninformative.

**`attention_mask` is not the heatmap.** In Hugging Face APIs, `attention_mask` is typically 1 for real tokens and 0 for padding; the causal mask is applied internally for decoder models. In PyTorch, `attn_mask` is an input mask you supply. These arguments control which positions are allowed; the heatmap is the resulting probability matrix after mask and softmax.

**The KV cache is why generation is cheap.** During autoregressive generation, each layer stores the keys and values of all previous tokens. A new token computes only its own query, key, and value; its scores are `q_new · K_cacheᵀ / √d_head` over allowed cached positions; softmax produces one new row per head; the output is a weighted average of cached values; then the new key and value are appended. This is exactly why each generated token adds one row to each head's heatmap and why earlier rows do not change. Grouped-query and multi-query attention shrink the cache by sharing key/value heads across several query heads. The `temperature` you set when sampling is applied to the final output logits; standard attention softmax has its own fixed `1/√d_head` scaling.

**Encoder-decoder models expose both kinds.** T5-style models have bidirectional self-attention in the encoder (full square heatmaps), causal self-attention in the decoder (lower triangular), and cross-attention from decoder positions (rows) to encoder positions (columns). If you inspect a translation model, the cross-attention heatmap is the one that shows which source tokens each target token is drawing from.

## 8. A checklist for the next heatmap

1. **Axes and mask.** Rows = queries, columns = keys? Square lower-triangular (causal), full square (bidirectional), or rectangular (cross-attention)? Are there special tokens or subword pieces on the axes?
2. **Which head and layer?** Is this one head, an average over heads, or an average over layers? What model and checkpoint?
3. **Pick a row.** Read it as a probability distribution over positions. Where is the mass concentrated? Is it one token, a local band, a column that many rows share, or a diffuse spread?
4. **Translate the bright cells.** For row i and bright column j, the head is mixing a large fraction of `v_j` into `o_i`. What does the heatmap say the head is routing?
5. **Then ask about content and effect.** What do the value vectors at those positions encode, what does `W_O` write, and do later layers and other heads read it? That, not the color alone, determines whether "the model looked at X" explains anything about the output.

The single most useful correction to the "looks at" metaphor is this: attention does not choose a token or read a word from memory. It computes, for each position, a convex combination of learned value vectors, with coefficients produced by a row-wise softmax of query-key dot products. The heatmap is that coefficient matrix. Queries and keys determine where each output draws from; values and the output projection determine what is drawn. The first half is visible in the heatmap; the second half is where its effect on the prediction lives.

---

A few references for the empirical claims:

- Vaswani et al. (2017), "Attention Is All You Need."
- Elhage et al. (2021), "A Mathematical Framework for Transformer Circuits," Transformer Circuits Thread.
- Olsson et al. (2022), "In-context Learning and Induction Heads," Transformer Circuits Thread.
- Clark et al. (2019), "What Does BERT Look At? An Analysis of BERT's Attention."
- Voita et al. (2019), "Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned."
- Xiao et al. (2023), "Efficient Streaming Language Models with Attention Sinks."
- Jain and Wallace (2019), "Attention is not Explanation."

### X06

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

Two things are worth noticing. Nothing in this calculation knows that "sat" is a verb or "the" an article; the head only knows how to dot queries with keys and average values. Whatever linguistic competence shows up in a real head was learned by adjusting the matrices so useful matches get high scores and useful content lands in the values. And the softmax runs across the columns of a row: row sums are 1, column sums are not and need not be. The first column here sums to about 1.93. A bright column means many queries draw from that token, not that the token is globally important.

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

- **Why separate Q and K?** The score should say whether position j has what position i is looking for. Using the same vector on both sides, x_i · x_j, would only say the two token states look alike. That is sometimes useful for repetition, but it cannot express "I am a pronoun looking for a singular antecedent" or "I am a verb looking for my subject", where one position asks and the other advertises. Two projections let the same token be a good key for one query and a poor key for another. The dot product is then a learned compatibility test, not raw embedding similarity.
- **Why divide by √d_head?** If the entries of q and k are roughly independent with variance 1, their dot product has variance d_head, so its standard deviation grows like √d_head. At d_head = 128, unscaled scores have standard deviation around 11, and gaps of a few units push softmax into saturation: one weight goes to 1, the rest to nearly 0, and the gradients to the unchosen keys vanish. Dividing by √d_head brings the score scale back near 1. It is a conditioning device, not a theorem; some models add learned temperatures or normalizations on top.
- **Why softmax?** It makes the weights positive and makes them sum to 1, differentiably. Only differences within a row matter, because adding a constant to every score cancels. It lets a head be sharp when it wants to be and diffuse when it isn't sure. A hard argmax would choose one position and discard the rest, and you could not train through the choice in the usual way. A softmax-weighted sum is a convex combination of the value vectors, so the output stays inside their convex hull rather than growing with sequence length.
- **Why a separate value?** "Where to read from" and "what to take" are different questions. The best-matching key may need to pass along transformed content, and the value projection is where that happens.

Order is separate. A dot product has no idea which token came first. Position is injected into the vectors, typically by rotating q and k by position-dependent angles (RoPE) in current LLMs, or by adding positional embeddings. "Attend to the token just before me" is learnable because the dot product of rotated q and k depends on the difference of their positions.

## Reading a real heatmap

With that in hand, here is the checklist I run on any attention picture.

1. **What layer and head is it? If it is an average, over what?** Averaging can hide the story. Suppose head 1 puts all its weight on "trophy" and head 2 all its weight on "suitcase"; the averaged row shows a calm 50/50 split, while the computation had two sharp reads, concatenated and mixed later by W_O. Averaging layers is worse, since layer 4 and layer 20 are not working in the same basis. In PyTorch's nn.MultiheadAttention, weights from need_weights=True are averaged across heads unless you pass average_attn_weights=False; Hugging Face's output_attentions=True gives one matrix per layer per head. The plot you saw may already be an average.
2. **Which axis is query and which is key?** Usually rows read and columns are read, but some plots transpose. For decoder-only self-attention, row i should only be lit in columns ≤ i. A picture that is not lower triangular is not causal self-attention, or it is an encoder, or it is not raw weights.
3. **Is it raw attention or something rolled up?** Some maps are raw A; others are attention rollout or gradient-based attribution, which combine layers or ask about influence on the output. They answer different questions.
4. **Where are the bright cells?**

A few patterns recur, though none is a law. In many models, lots of early heads are local: the diagonal or the stripe just below it is bright, so each token mostly reads itself and its neighbours. Other heads, often in the middle layers, pick up relations: a verb on its subject, a pronoun on a candidate antecedent, an adjective on the noun it modifies. In "The trophy didn't fit in the suitcase because it was too big", a head's row for "it" may be spread over "trophy" and "suitcase", with the balance being what the model has to resolve.

There is also a pattern called an induction head. If a token A appears again after an earlier "A B", the head at the second A attends back to the B that followed the first A, letting the model copy what followed A last time. In small transformer language models, researchers have linked such heads to in-context learning and copying. Don't over-read the labels: a head can behave differently on different prompts, most heads have no tidy job description, and the labels are things observers attach afterward.

You may also see a bright first column even when the first token is boring punctuation. In some autoregressive models, some heads dump attention on the first token as a kind of no-op, or "sink", because softmax has to put its weight somewhere even when the row has nothing useful to read. The first token is not always a sink, and not every model does this, but it is a reminder that weight is a routing fact, not the model telling you the token matters.

## What the heatmap hides

Here is a question to predict before reading on. Go back to the toy matrix. Keep the queries and keys exactly as they are, so the heatmap stays identical, but change the value of "the" from (1, 0) to (0, 0). What is the new output at "sat"? And what does the heatmap now say about the model's behavior at "sat"?

The new output is 0.245·(0, 1) + 0.090·(1, 1) = (0.090, 0.335). The heatmap has not changed. Row "sat" still says 66.5% from "the", and the contribution from "the" is zero. Push it the other way: set v_the = (100, 0), and the same row produces an output of about (66.5, 0.245), weights unchanged. A cell reading 0.665 can mean a huge contribution or none. The weight gives the fraction; the value gives what is being mixed.

That is the cleanest counterexample I know to reading attention weights as importance, and it is not confined to toy numbers. A trained head can put nearly all its weight on a token whose value is small or cancelled after W_O and the rest of the network. Conversely, a token can matter a great deal while having small weight in the head you are looking at, because another head or a later layer reads it; and the current token sits in the residual stream directly, without needing to be attended to. Attention weights are an intermediate routing quantity, not a causal account of the final prediction. You may have seen the phrase "attention is not explanation"; the mechanism-level version is just that A is a matrix inside the computation, not the computation's conclusion.

The rest of the network is hidden too. This head's output is added to the residual stream, mixed with other heads through W_O, then read again by the next layer and the MLP. Later components can amplify, overwrite, or ignore it. And the values are where the content lives; they carry "trophy", "suitcase", or "the previous token was a noun" into the readout. The heatmap never shows them.

## A few checks

Here is a quick calculation to see whether the softmax part has landed. A row has scores (2, 0) over two keys. What are the weights? What happens if you add 5 to both scores, and what happens if you double both scores?

The weights are e²/(e² + 1) = 7.389/8.389 ≈ 0.881 and 1/8.389 ≈ 0.119. Adding 5 gives (7, 5); the common factor e⁵ cancels, so nothing changes. Doubling gives (4, 0): 54.598/55.598 ≈ 0.982 and 0.018. Scaling the scores sharpens the distribution; shifting them does nothing. That is why softmax responds to differences and to temperature, and why the 1/√d_head factor matters.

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

The toy numbers are engineered. The named head roles are patterns observers have found in some models, not a parts list every transformer has. I described standard decoder-only attention with one key/value projection per head. Encoder-only models drop the causal mask; encoder-decoder models add cross-attention where K and V come from the encoder; many modern models use grouped-query attention, sliding windows, attention biases, or extra normalizations. Those change the bookkeeping, not the core picture. FlashAttention computes the same A and O without storing the full T × T matrix; an efficiency trick, not a different mechanism. And some pictures labeled "attention" are rolled-up or attribution scores rather than raw A, so check the caption.

The sentence I would keep: attention is a learned, content-dependent weighted average. A query from position i is dotted with the keys of the positions it may see, a row-wise softmax turns those scores into fractions summing to one, and the output is those fractions applied to the values. The heatmap is that matrix of fractions for one head at one layer. It is a real window into the mechanism, and not a picture of the model's gaze, its importance judgments, or its final answer.

The question I would ask next: what is actually in the value vectors, and how would you test whether a bright cell matters? Ablate it: zero the value at the attended position, or the head's output, and see whether the prediction changes. Then ask which later components read what this head wrote into the residual stream. That is where a single matrix turns into a circuit.


---

## Item E5

### Learner prompt

> Explain why the Fourier transform turns convolution into multiplication. Give me the intuition first, then the outline of the proof. I know basic calculus and what an integral is, but I haven't studied Fourier analysis formally.

### Answers

### X08

# Why the Fourier transform turns convolution into multiplication

## The short answer

Take two functions $f$ and $g$, and form their **convolution**
$$
(f*g)(x)=\int_{-\infty}^{\infty} f(y)\,g(x-y)\,dy.
$$
Convolution is a weighted superposition of shifted copies of $g$. The Fourier transform rewrites a function as a superposition of pure waves $e^{i\omega x}$. A shifted pure wave is still the same wave, only with a different phase. Adding up shifted copies can therefore change a wave's amplitude and phase, but it cannot change its frequency. In the Fourier description, convolution acts on each frequency separately, multiplying its coefficient by one complex number: the Fourier transform of $f$. Thus
$$
\boxed{\ \widehat{f*g}(\omega)=\hat f(\omega)\,\hat g(\omega)\ }.
$$
Below is the intuition, followed by the calculation that makes it precise.

## 1. Intuition

### Convolution is a moving weighted average

Suppose $f$ is nonnegative and its total integral is $1$. Then
$$
(f*g)(x)=\int_{-\infty}^{\infty} f(y)\,g(x-y)\,dy
$$
is an average of $g$ around $x$: the value $g(x-y)$, at distance $y$ from $x$, is given weight $f(y)$. If $f$ is concentrated near $y=0$, the result is close to $g(x)$ with a little local blurring. A box-shaped $f$ gives a moving average; a Gaussian $f$ gives a Gaussian blur. If $f$ consists of two narrow spikes, you get the original signal plus a delayed copy—an echo.

For a general (signed or complex) $f$, the same formula says: take a shifted copy $g(x-y)$ for every $y$, weight it by $f(y)$, and add them up. Two properties matter:

- **Linearity:** $f*(\alpha g+\beta h)=\alpha(f*g)+\beta(f*h)$.
- **Translation invariance:** if $g_a(x)=g(x-a)$ is $g$ shifted by $a$, then
$$
(f*g_a)(x)=\int f(y)g(x-a-y)\,dy=(f*g)(x-a),
$$
so the output is shifted by the same amount.

No position $x$ is special. Convolution is a linear, shift-invariant way of blending a signal.

### A pure wave is unchanged except for amplitude and phase

Here is the picture without formulas. Take a pure cosine wave. Slide it left or right by any amount: it is still a cosine of exactly the same frequency, just with a different phase. Add up shifted copies of that cosine with various weights; the result is again a cosine of that same frequency, with some new amplitude and phase. The copies can reinforce or partly cancel, but they cannot conspire to produce a different frequency.

So if a signal is built out of pure waves and you convolve it with a kernel, each pure-wave ingredient is handled on its own: its frequency stays the same, while its amplitude and phase may change. A general signal is a superposition of waves of many frequencies, so convolution merely adjusts the coefficient of each frequency independently. Adjusting each coefficient independently is exactly what multiplying coefficients means.

Now let us say the same thing in symbols. Recall
$$
e^{i\theta}=\cos\theta+i\sin\theta.
$$
A complex wave $e^{i\omega x}$ has real and imaginary parts that are ordinary cosines and sines of angular frequency $\omega$ (period $2\pi/|\omega|$). A complex coefficient in front of it records both amplitude (its magnitude) and phase shift (its angle). Let
$$
\hat f(\omega)=\int_{-\infty}^{\infty} f(y)e^{-i\omega y}\,dy.
$$
For nice $f$, this is a complex number for each $\omega$, telling how much of frequency $\omega$ is present in $f$, with phase information. Now feed a pure wave into the convolution:
$$
(f*e^{i\omega\cdot})(x)
=\int_{-\infty}^{\infty} f(y)e^{i\omega(x-y)}\,dy
=e^{i\omega x}\int_{-\infty}^{\infty} f(y)e^{-i\omega y}\,dy
=\hat f(\omega)e^{i\omega x}.
$$
The output is the *same* wave $e^{i\omega x}$, multiplied by the single complex number $\hat f(\omega)$. Its magnitude $|\hat f(\omega)|$ is the gain, and its angle is the phase shift. In linear-algebra language, each pure wave is an eigenfunction of convolution, with eigenvalue $\hat f(\omega)$.

For real $f$ and a real cosine, the negative-frequency piece is the complex conjugate of the positive-frequency piece, and the result is
$$
(f*\cos(\omega\,\cdot))(x)
=|\hat f(\omega)|\cos\bigl(\omega x+\arg\hat f(\omega)\bigr).
$$
Same frequency; only amplitude and phase have changed.

(Strictly, $e^{i\omega x}$ does not decay at infinity, so it is not an integrable function. This is an idealized probe, not a literal input. The integral proof below makes the conclusion rigorous for ordinary functions; the wave picture is made rigorous by approximation or distribution theory.)

### Fourier's picture: every signal is a stack of pure waves

The Fourier transform of a signal $g$ is
$$
\hat g(\omega)=\int_{-\infty}^{\infty} g(x)e^{-i\omega x}\,dx.
$$
For sufficiently nice $g$, Fourier inversion rebuilds $g$:
$$
g(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\hat g(\omega)e^{i\omega x}\,d\omega.
$$
So $\hat g(\omega)$ is the continuum version of a coefficient: it gives the complex amplitude and phase of the wave $e^{i\omega x}$ in $g$.

Because convolution is linear, it acts on a superposition of waves one wave at a time. Feeding the inversion formula for $g$ into the convolution and using the calculation above gives
$$
(f*g)(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\hat f(\omega)\,\hat g(\omega)\,e^{i\omega x}\,d\omega.
$$
Compare this with the inversion formula for $f*g$: the coefficient of frequency $\omega$ in the output is $\hat f(\omega)\hat g(\omega)$. That is the convolution theorem. Notice that under the integral sign the frequency variable never changes from $\omega$ to some other value; it is only multiplied by $\hat f(\omega)$.

### Two pictures worth keeping

**Prism and filter.** A prism separates white light into colors. A convolution is then a filter that treats each color independently: it can dim some colors, brighten others, and delay their phases, but it never turns red into blue. In the prism's color coordinates, the filter is just multiplication—$\hat f(\omega)$ is the setting for color $\omega$.

**Polynomials.** For finite lists of numbers, convolution is what you get when you multiply polynomials: if $A(z)=\sum_m a_m z^m$ and $B(z)=\sum_n b_n z^n$, the coefficient of $z^k$ in $A(z)B(z)$ is $\sum_m a_m b_{k-m}$, the convolution of the coefficient lists. Evaluating at a point $z=e^{-i\omega}$ turns the product of the polynomials into an ordinary product of numbers:
$$
\sum_k (a*b)_k e^{-i\omega k}=A(e^{-i\omega})B(e^{-i\omega}).
$$
The discrete Fourier transform does this at the roots of unity; the continuous Fourier transform is the integral version. This is the trick behind using the FFT to multiply huge polynomials or integers: transform, multiply pointwise, transform back.

## 2. The proof

### Setting and conventions

We use angular frequency $\omega$ and the convention
$$
\hat f(\omega)=\int_{-\infty}^{\infty} f(x)e^{-i\omega x}\,dx,
\qquad
f(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\hat f(\omega)e^{i\omega x}\,d\omega.
$$
The convolution is
$$
(f*g)(x)=\int_{-\infty}^{\infty} f(y)\,g(x-y)\,dy.
$$

Assume first that $f$ and $g$ are absolutely integrable:
$$
\int_{-\infty}^{\infty}|f(x)|\,dx<\infty,
\qquad
\int_{-\infty}^{\infty}|g(x)|\,dx<\infty.
$$
This is enough to justify the interchange of integrals below. For the pointwise inversion formula, assume a little more regularity, for example that $f$ and $g$ are smooth and decay rapidly at infinity.

### The calculation

Let $h=f*g$. First, $h$ is integrable:
$$
\int_{-\infty}^{\infty}|h(x)|\,dx
\le \int_{-\infty}^{\infty}\!\!\int_{-\infty}^{\infty}|f(y)|\,|g(x-y)|\,dy\,dx
=\left(\int_{-\infty}^{\infty}|f(y)|\,dy\right)\left(\int_{-\infty}^{\infty}|g(t)|\,dt\right)<\infty.
$$
The equality comes from substituting $t=x-y$ in the inner integral. Consequently the double integral of the absolute value of the integrand below is finite, so Fubini's theorem—the standard theorem allowing two integrals to be swapped when absolute convergence holds—applies.

Now expand the Fourier transform of $h$:
$$
\begin{aligned}
\hat h(\omega)
&=\int_{-\infty}^{\infty} h(x)e^{-i\omega x}\,dx\\
&=\int_{-\infty}^{\infty}\left(\int_{-\infty}^{\infty} f(y)\,g(x-y)\,dy\right)e^{-i\omega x}\,dx\\
&=\int_{-\infty}^{\infty}\!\!\int_{-\infty}^{\infty} f(y)\,g(x-y)\,e^{-i\omega x}\,dy\,dx\\
&=\int_{-\infty}^{\infty} f(y)\left(\int_{-\infty}^{\infty} g(x-y)e^{-i\omega x}\,dx\right)dy\\
&=\int_{-\infty}^{\infty} f(y)\,e^{-i\omega y}\left(\int_{-\infty}^{\infty} g(t)e^{-i\omega t}\,dt\right)dy\\
&=\left(\int_{-\infty}^{\infty} f(y)e^{-i\omega y}\,dy\right)\left(\int_{-\infty}^{\infty} g(t)e^{-i\omega t}\,dt\right)\\
&=\hat f(\omega)\,\hat g(\omega).
\end{aligned}
$$

Here is what happened between the lines:

1. We inserted the definition of $h$.
2. We swapped the $y$- and $x$-integrals. This is legal by Fubini/Tonelli because the double integral of $|f(y)g(x-y)|$ is finite.
3. For fixed $y$, we substituted $t=x-y$, so $x=y+t$ and $dx=dt$, giving
   $$
   \int g(x-y)e^{-i\omega x}\,dx
   =\int g(t)e^{-i\omega(y+t)}\,dt
   =e^{-i\omega y}\int g(t)e^{-i\omega t}\,dt.
   $$
4. The inner integral is now independent of $y$, so it factors out and leaves exactly the definition of $\hat f(\omega)$.

Therefore
$$
\widehat{f*g}(\omega)=\hat f(\omega)\,\hat g(\omega).
$$
Equivalently, applying the inverse transform,
$$
(f*g)(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\hat f(\omega)\,\hat g(\omega)\,e^{i\omega x}\,d\omega.
$$

The only special property of the exponential we used is the exponent law
$$
e^{-i\omega(y+t)}=e^{-i\omega y}\,e^{-i\omega t}.
$$
That identity is the algebraic root of the whole phenomenon: it says that shifting a pure wave only multiplies it by a phase factor, and that is why convolution, which is built out of shifts, merely multiplies Fourier coefficients.

## 3. Reading the result

### The multiplier is a frequency response

The complex number $\hat f(\omega)$ is a frequency-by-frequency instruction:

- $|\hat f(\omega)|$ is the gain at frequency $\omega$: how much that frequency is amplified or attenuated.
- $\arg\hat f(\omega)$ is the phase shift at frequency $\omega$.

A kernel with $\hat f(\omega_0)=0$ removes frequency $\omega_0$ completely. A kernel that is a normalized nonnegative average has
$$
|\hat f(\omega)|\le \int f(y)\,dy=1
\quad\text{and}\quad
\hat f(0)=1,
$$
so it cannot amplify any frequency, and constants pass through unchanged—exactly what one expects from an averaging or blurring operation.

For a Gaussian blur, this is especially visible. With
$$
f_\sigma(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-x^2/(2\sigma^2)},
\qquad
\hat f_\sigma(\omega)=e^{-\sigma^2\omega^2/2}.
$$
The multiplier is close to $1$ for low frequencies and close to $0$ for high frequencies, so the product $\hat f_\sigma\hat g$ suppresses fine detail. Convolving two Gaussians of standard deviations $\sigma$ and $\tau$ gives one of standard deviation $\sqrt{\sigma^2+\tau^2}$, and on the Fourier side this is just
$$
e^{-\sigma^2\omega^2/2}e^{-\tau^2\omega^2/2}=e^{-(\sigma^2+\tau^2)\omega^2/2}.
$$
The blur widths combine, and the frequency multipliers multiply.

### Why shift-invariance is the key

Let $\tau_a g(x)=g(x-a)$ denote shifting by $a$. Then
$$
\tau_a e^{i\omega x}=e^{-i\omega a}e^{i\omega x}.
$$
Every pure wave is an eigenfunction of every shift, with eigenvalue $e^{-i\omega a}$. A convolution with kernel $f$ is a weighted superposition of shifts:
$$
(f*g)(x)=\int f(y)\,\tau_y g(x)\,dy.
$$
So the same waves are eigenfunctions of convolution, with eigenvalue
$$
\int f(y)e^{-i\omega y}\,dy=\hat f(\omega).
$$
In other words, the Fourier modes diagonalize every shift-invariant linear operation: each mode is simply multiplied by its own number, with no mixing between frequencies. Under mild assumptions, the translation-invariant linear operations are precisely convolutions. A general linear operation can mix frequencies and create new ones; a convolution cannot. This is the structural reason the theorem is true.

### Conventions and technical notes

- **Where the $2\pi$ goes.** In our convention the convolution theorem has no extra prefactor. If instead you use ordinary frequency $\xi$ (cycles per unit $x$),
  $$
  \hat f(\xi)=\int f(x)e^{-2\pi i\xi x}\,dx,
  \qquad
  f(x)=\int\hat f(\xi)e^{2\pi i\xi x}\,d\xi,
  $$
  the theorem again reads $\widehat{f*g}=\hat f\,\hat g$ with no extra factor. If you put a symmetric factor $1/\sqrt{2\pi}$ in the forward transform, a factor of $\sqrt{2\pi}$ appears for the unnormalized convolution; some authors absorb it into their definition of convolution. The mechanism is always the same; only where the constant sits changes.
- **Which functions?** The calculation above is rigorous for absolutely integrable functions. For square-integrable signals one defines the transform by a limiting process (Plancherel's theorem), and the product rule holds whenever the convolution is defined, with the appropriate limiting interpretation. For tempered distributions, the same identity holds by duality; for probability measures, "convolution of measures becomes multiplication of characteristic functions" is the same theorem in probabilistic language. Rough or slowly decaying functions require some care, which is why formal manipulation with pure waves is intuition rather than a proof.
- **Symmetry.** Convolution is commutative, so $f$ and $g$ may be interchanged: the multiplier is the Fourier transform of whichever one you regard as the kernel.

## 4. Summary

Convolution is shift-invariant blending. The Fourier transform writes signals as superpositions of pure waves, and pure waves are the eigenfunctions of shifting: a shift only rotates a wave's phase. A weighted sum of shifts therefore multiplies each wave by the weighted average of those phase factors, which is exactly $\hat f(\omega)$. Each frequency passes through independently with its own complex gain, and that independence is pointwise multiplication of spectra. The proof is the same sentence written in integrals: expand the definitions, swap the two integrals (justified by absolute convergence), substitute $t=x-y$, and factor
$$
e^{-i\omega(y+t)}=e^{-i\omega y}e^{-i\omega t}.
$$

### X13

# Why the Fourier transform turns convolution into multiplication

Take a signal \(g(t)\) and a very simple echo box:
\[
(Tg)(t)=\tfrac12 g(t)+\tfrac12 g(t-1).
\]
It averages the signal with a copy of itself delayed by one second.

Feed it a pure oscillation at angular frequency \(\omega\) (radians per second):
\[
g(t)=e^{i\omega t}=\cos(\omega t)+i\sin(\omega t).
\]
If complex exponentials are new, the equality is Euler's formula: \(e^{i\omega t}\) packages a cosine and a sine into one object, and \(e^{i(\alpha+\beta)}=e^{i\alpha}e^{i\beta}\). Complex notation is doing real work here. A shifted cosine becomes a mixture of cosine and sine, while a complex exponential picks up only a scalar factor; real waves are recovered at the end by taking real parts. Then
\[
(Tg)(t)=\tfrac12 e^{i\omega t}+\tfrac12 e^{i\omega(t-1)}
=\underbrace{\tfrac12\left(1+e^{-i\omega}\right)}_{H(\omega)}e^{i\omega t}.
\]
The output is the same wave at the same frequency. The box has only multiplied it by a fixed complex number \(H(\omega)\). Its magnitude sets the new amplitude; its angle shifts the wave in time.

Try a prediction before reading on: which wave does this box erase completely -- one with period \(4\) seconds, \(2\) seconds, or \(1\) second? (A wave of period \(T\) has \(\omega=2\pi/T\).)

Period \(2\) gives \(\omega=\pi\) and \(H(\pi)=\tfrac12(1-1)=0\): the delayed copy is exactly the negative of the current one, so they cancel. Period \(4\) gives \(\omega=\pi/2\) and \(|H(\pi/2)|=1/\sqrt2\), so it survives with about \(71\%\) of its amplitude and a phase shift. Period \(1\) gives \(\omega=2\pi\) and \(H(2\pi)=1\): the signal and its one-second-old copy are identical. The compact form
\[
H(\omega)=\tfrac12\left(1+e^{-i\omega}\right)=e^{-i\omega/2}\cos(\omega/2)
\]
shows the gain \(|H(\omega)|=|\cos(\omega/2)|\); the factor \(e^{-i\omega/2}\) is a half-second phase delay.

## The intuition: a convolution cannot mix frequencies

A general convolution is the same idea with a weight for every possible delay:
\[
(k*g)(t)=\int_{\mathbb R} k(\tau)g(t-\tau)\,d\tau.
\]
The kernel \(k(\tau)\) is the weight assigned to the copy delayed by \(\tau\). If \(k\ge 0\) and \(\int k=1\), this is a moving weighted average of past values. More general kernels subtract, reverse, or complex-weight delayed copies. The echo box is the special case with half a unit of weight at delay \(0\) and half at delay \(1\).

For a fixed frequency \(\omega\), write \(\phi_\omega(t)=e^{i\omega t}\). Feed this pure wave into a general convolution:
\[
(k*\phi_\omega)(t)
=\int_{\mathbb R} k(\tau)e^{i\omega(t-\tau)}\,d\tau
=e^{i\omega t}\int_{\mathbb R} k(\tau)e^{-i\omega\tau}\,d\tau.
\]
The factor \(e^{i\omega t}\) does not depend on \(\tau\), so it comes outside. Name the remaining integral
\[
\hat k(\omega):=\int_{\mathbb R} k(\tau)e^{-i\omega\tau}\,d\tau.
\]
This is the Fourier transform of \(k\) at frequency \(\omega\). The result is
\[
(k*\phi_\omega)(t)=\hat k(\omega)e^{i\omega t}.
\]

That single line is the heart of it. A delay by \(\tau\) turns a pure wave into the same wave multiplied by the phase factor \(e^{-i\omega\tau}\). A weighted sum of delays adds those phase factors into one complex number \(\hat k(\omega)\). The frequency \(\omega\) is untouched. For a real kernel \(k\), if \(\hat k(\omega)=A(\omega)e^{i\varphi(\omega)}\) with \(A(\omega)\ge 0\), then a real cosine or sine of frequency \(\omega\) comes back with the same frequency, amplitude multiplied by \(A(\omega)\), and phase shifted by \(\varphi(\omega)\). No new frequency has been created.

Picture the convolution as laying down shifted copies of the signal and adding them. For a general signal those copies interfere in a complicated way. For a pure wave, every copy is the same wave, only rotated in phase; the pile collapses to one wave times a number.

A general signal is a superposition of these pure waves. Fourier inversion says that, for a sufficiently nice signal,
\[
g(t)=\frac{1}{2\pi}\int_{\mathbb R}\hat g(\omega)e^{i\omega t}\,d\omega,
\qquad
\hat g(\omega)=\int_{\mathbb R} g(t)e^{-i\omega t}\,dt.
\]
Thus \(\hat g(\omega)\,d\omega/(2\pi)\) is the complex weight of the wave at frequency \(\omega\). It is a density in frequency, not a single coefficient -- discrete coefficients appear for periodic signals -- but the reading is the same: \(g\) is a continuous sum of pure waves. Convolution is linear, so act on each wave separately:
\[
\begin{aligned}
(k*g)(t)
&=\frac{1}{2\pi}\int_{\mathbb R}\hat g(\omega)\,(k*\phi_\omega)(t)\,d\omega\\
&=\frac{1}{2\pi}\int_{\mathbb R}\hat g(\omega)\hat k(\omega)e^{i\omega t}\,d\omega.
\end{aligned}
\]
The last expression is the inverse Fourier transform of the pointwise product \(\hat g(\omega)\hat k(\omega)\). By uniqueness of the Fourier transform,
\[
\boxed{\ \widehat{k*g}(\omega)=\hat k(\omega)\,\hat g(\omega)\ }.
\]
Each frequency simply gets multiplied by its own factor \(\hat k(\omega)\). No frequency on the left talks to a different frequency on the right. That is what "pointwise multiplication" means here.

The sentence to keep: **convolution filters each frequency independently, and its Fourier transform \(\hat k(\omega)\) is the complex gain it applies at frequency \(\omega\).**

The argument above is the intuition, not yet a proof: it assumed that \(g\) can be written as a superposition of pure waves and exchanged integrals. The direct proof below avoids both assumptions.

## The proof

Use the convention
\[
\hat f(\omega)=\int_{\mathbb R} f(t)e^{-i\omega t}\,dt,
\qquad
f(t)=\frac{1}{2\pi}\int_{\mathbb R}\hat f(\omega)e^{i\omega t}\,d\omega
\]
for the forward and inverse transforms, and
\[
(f*g)(t)=\int_{\mathbb R} f(\tau)g(t-\tau)\,d\tau.
\]
Assume \(f\) and \(g\) are integrable: \(\int|f|<\infty\) and \(\int|g|<\infty\). Then \(h=f*g\) is defined for almost every \(t\) and is integrable. Compute its transform:
\[
\begin{aligned}
\hat h(\omega)
&=\int_{\mathbb R} h(t)e^{-i\omega t}\,dt\\
&=\int_{\mathbb R}\left(\int_{\mathbb R} f(\tau)g(t-\tau)\,d\tau\right)e^{-i\omega t}\,dt\\
&=\int_{\mathbb R}\int_{\mathbb R} f(\tau)g(t-\tau)e^{-i\omega t}\,d\tau\,dt\\
&=\int_{\mathbb R}\int_{\mathbb R} f(\tau)g(u)e^{-i\omega(u+\tau)}\,du\,d\tau\\
&=\left(\int_{\mathbb R} f(\tau)e^{-i\omega\tau}\,d\tau\right)
\left(\int_{\mathbb R} g(u)e^{-i\omega u}\,du\right)\\
&=\hat f(\omega)\hat g(\omega).
\end{aligned}
\]
The fourth line substitutes \(u=t-\tau\) (so \(t=u+\tau\) and \(dt=du\)). The only non-elementary step is swapping the order of integration in the third line, which is allowed by Fubini's theorem because
\[
\int_{\mathbb R}\int_{\mathbb R}|f(\tau)g(t-\tau)|\,d\tau\,dt
=\left(\int_{\mathbb R}|f(\tau)|\,d\tau\right)\left(\int_{\mathbb R}|g(u)|\,du\right)<\infty.
\]
The factor \(e^{-i\omega t}\) has modulus \(1\), so it does not affect absolute convergence.

Thus \(\hat h=\hat f\hat g\). Equivalently, if the Fourier inversion formula applies to \(h\),
\[
h(t)=\frac{1}{2\pi}\int_{\mathbb R}\hat f(\omega)\hat g(\omega)e^{i\omega t}\,d\omega.
\]
This is the convolution theorem. The direct identity holds for every pair of integrable functions; reading it backward as "convolve in time, or multiply and invert" uses the standard Fourier inversion theorem, which gives the inverse formula for nice functions (for example, smooth rapidly decaying ones) and in limiting senses more generally.

## Checks, conventions, and a common mix-up

- **Where the constants go is only convention.** With the definitions above there is no extra factor in the convolution theorem. If you use ordinary frequency \(\xi\) and \(e^{-2\pi i\xi t}\) in the forward transform, the inverse has no \(1/(2\pi)\), and the product formula still has no prefactor. If you use the symmetric unitary convention with \(1/\sqrt{2\pi}\) in both transform and inverse, the product formula instead reads \(\widehat{f*g}=\sqrt{2\pi}\,\hat f\hat g\). The structural fact is unchanged.
- **Reality check.** For real \(k\), \(\hat k(-\omega)=\overline{\hat k(\omega)}\). So the gain magnitude is even and the phase is odd, and the negative- and positive-frequency pieces combine to give a real output. A pure delay by \(a\) seconds is convolution with a spike at \(a\); its multiplier is \(e^{-i\omega a}\), which has magnitude \(1\) and changes only phase. No delay can change a wave's frequency.
- **Keep convolution and correlation apart.** Replacing \(t-\tau\) by \(t+\tau\) gives correlation, not convolution. For \(R(t)=\int f(\tau)g(t+\tau)\,d\tau\), the substitution \(u=-\tau\) makes \(R=f(-\cdot)*g\), so its transform is \(\hat f(-\omega)\hat g(\omega)=\overline{\hat f(\omega)}\hat g(\omega)\) when \(f\) is real. A product formula still holds, but with a conjugate; it is not the same multiplier.
- **Do not swap the roles casually.** It is not true that \(\widehat{fg}=\hat f\hat g\). Multiplication in time becomes convolution in frequency, with a \(1/(2\pi)\) (under our convention); convolution in time is what becomes pointwise multiplication. The dual statement is usually the next theorem in a Fourier course.
- **How far the identity reaches.** The direct proof covers integrable kernels and signals. The same identity extends by limits and duality to much rougher objects, but those extensions require interpreted limits. Idealized filters with perfectly sharp frequency cutoffs, for instance, are not integrable kernels and fall outside the direct statement. The algebra is identical; the convergence bookkeeping is the extra work.

## A problem to try

Let \(M\) be the one-second moving average
\[
(Mg)(t)=\int_0^1 g(t-\tau)\,d\tau,
\]
which is convolution with \(k(\tau)=1\) for \(0\le\tau\le1\) and \(k(\tau)=0\) otherwise.

(a) Use the eigenfunction calculation to find the multiplier \(H(\omega)\).

(b) Which positive angular frequencies does \(M\) annihilate completely? Explain the answer with a picture of a wave over the one-second window.

(c) Compute \(M(\cos\pi t)\).

Work these out before reading the answers.

### Answers

(a) The multiplier is the Fourier transform of the box kernel:
\[
H(\omega)=\int_0^1 e^{-i\omega\tau}\,d\tau
=\frac{1-e^{-i\omega}}{i\omega}
=e^{-i\omega/2}\frac{\sin(\omega/2)}{\omega/2}\qquad(\omega\ne 0),
\]
with \(H(0)=1\), since the average of a constant is itself.

(b) \(H(\omega)=0\) when \(\sin(\omega/2)=0\) and \(\omega\ne0\), namely at
\[
\omega=2\pi,\,4\pi,\,6\pi,\ldots.
\]
Over a one-second window those waves complete \(1,2,3,\ldots\) full cycles, so their positive and negative parts cancel and the average is zero.

(c) At \(\omega=\pi\),
\[
H(\pi)=e^{-i\pi/2}\frac{\sin(\pi/2)}{\pi/2}=-i\,\frac{2}{\pi}.
\]
Therefore
\[
M(\cos\pi t)
=\operatorname{Re}\!\left(H(\pi)e^{i\pi t}\right)
=\operatorname{Re}\!\left(-i\,\frac{2}{\pi}(\cos\pi t+i\sin\pi t)\right)
=\frac{2}{\pi}\sin\pi t.
\]
The output is a sine of the same frequency with amplitude reduced to \(2/\pi\approx 0.637\), delayed by half a second -- the midpoint of the one-second averaging window.

Next question worth asking: convolution in time became pointwise multiplication in frequency. What does pointwise multiplication in time become? (It becomes convolution in frequency, with the \(1/(2\pi)\) moving to that integral.)

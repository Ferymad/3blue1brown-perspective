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

# Entropy and Cross-Entropy

*What they measure, and why cross-entropy is the loss function so many ML papers minimize.*

Suppose two weather forecasters announce probabilities for tomorrow. Forecaster A says there is a 90% chance of rain; Forecaster B says 60%. It rains. In one sense A did better: rain was barely a surprise to A. But if it had been sunny, A would have been much more embarrassed. We want a score for probabilistic predictions that rewards putting high probability on what actually happens without rewarding overconfidence. Someone who always says 99% should not come out ahead in the long run if the true frequency is only 80%.

Information theory offers a natural score: if you assigned outcome $x$ probability $q(x)$, charge yourself $-\log q(x)$ when $x$ happens, then average over outcomes. That score is **cross-entropy loss**. Its "perfect forecast" version is **entropy**.

## The short answer

- **Surprise.** If you believe outcome $x$ has probability $q(x)$, seeing $x$ should surprise you by $-\log q(x)$. With base-2 logarithms the unit is **bits**; with natural logarithms it is **nats**.
- **Entropy.** For a true distribution $p$, entropy is the average surprise when your beliefs match reality:
  $$H(p)=\mathbb{E}_{X\sim p}[-\log p(X)]=-\sum_x p(x)\log p(x).$$
  It is the uncertainty contained in $p$, and the minimum average number of bits needed to describe draws from $p$.
- **Cross-entropy.** For a true distribution $p$ and a model or forecast $q$, cross-entropy is the average surprise a $q$-believer feels in a $p$-world:
  $$H(p,q)=\mathbb{E}_{X\sim p}[-\log q(X)]=-\sum_x p(x)\log q(x).$$
  It equals $H(p)$ plus a mismatch penalty, the KL divergence $D_{\mathrm{KL}}(p\Vert q)$. It is smallest when $q=p$.
- **As a loss.** A classifier outputs a predicted distribution $q_\theta(y\mid x)$ over labels. For the actual label, the loss is $-\ln q_\theta(y\mid x)$: the negative log-probability the model gave to the right answer. Averaged over the training set, minimizing this cross-entropy is exactly maximizing the likelihood of the observed labels.

The rest of this article builds each statement from the ground up. The only probability notation needed is expectation, $\mathbb{E}_{X\sim p}[f(X)]=\sum_x p(x)f(x)$.

## 1. Surprise is negative log probability

Let $q$ be a probability distribution over possible outcomes. Define the surprise, also called the **surprisal** or **information content**, of outcome $x$ by

$$s_q(x)=-\log_b q(x).$$

The base $b>1$ just chooses units:

- $b=2$: the unit is a **bit**. One bit is the surprise of an event with probability $1/2$.
- $b=e$: the unit is a **nat**. One nat is the surprise of an event with probability $1/e$. Machine learning almost always uses natural logs, so losses are usually in nats. A value in nats converts to bits by dividing by $\ln 2$ (multiplying by $\log_2 e\approx 1.4427$).

Some values, in bits:

| Probability $q(x)$ | Surprise $-\log_2 q(x)$ |
| ---: | ---: |
| $1$ | $0$ |
| $1/2$ | $1$ |
| $1/4$ | $2$ |
| $1/8$ | $3$ |
| $0.1$ | $\approx 3.32$ |
| $0.01$ | $\approx 6.64$ |

Certainty carries no surprise. Rarer events carry more. An event assigned probability zero carries infinite surprise if it happens, which is why a model that puts zero probability on something that can occur is in trouble.

Why use a logarithm rather than, say, $1/q(x)$? Logarithms make independent surprises add:

$$-\log(q(x)q(y))=-\log q(x)-\log q(y).$$

If two independent events each have probability $1/2$, each is one bit of surprise, and together they are two bits. Without the log, surprises would multiply instead of adding. Up to the choice of base, $-\log q$ is essentially the only continuous, decreasing function of probability that is zero at certainty and turns products of independent probabilities into sums. That is the mathematical reason information is measured logarithmically.

**Surprisal is not entropy.** Surprisal is the information in one realized outcome under a belief $q$. Entropy, defined next, is its average over outcomes.

## 2. Entropy: average surprise when $p$ is the truth

For a discrete probability distribution $p$,

$$H(p)=\mathbb{E}_{X\sim p}[-\log p(X)]=-\sum_x p(x)\log p(x).$$

With the convention $0\log 0=0$ (since $p\log p\to 0$ as $p\to 0$).

Here the same distribution $p$ plays both roles: outcomes occur with frequencies $p$, and you are surprised according to $p$. So $H(p)$ is the **average surprise built into the distribution itself**. A few equivalent readings:

- **Uncertainty before observing $X$.** A point mass on one outcome has entropy $0$: you already know what will happen. A fair coin has entropy $1$ bit. Among distributions on $K$ outcomes, the uniform distribution has the largest entropy, $\log K$.
- **Average information gained from observing $X$.** Before the observation you have $H(p)$ bits of uncertainty; afterward you have none. On average, $X$ delivers $H(p)$ bits.
- **Uncertainty is a property of the whole distribution, not of one draw.** A 90/10 coin is quite predictable, yet the rare outcome still delivers a lot of surprise when it happens. Entropy averages the common, unsurprising draws against the rare, very surprising ones.

Some examples in bits:

| Distribution $p$ | Entropy $H(p)$ |
| --- | --- |
| One outcome certain | $0$ bits |
| Fair coin $(0.5,0.5)$ | $1$ bit |
| Biased coin $(0.9,0.1)$ | $\approx 0.469$ bits |
| Fair 8-sided die | $3$ bits |
| Uniform over $K$ outcomes | $\log_2 K$ bits |

For the 90/10 coin, $-0.9\log_2 0.9\approx 0.137$ bits and $-0.1\log_2 0.1\approx 0.332$ bits. The common outcome is only slightly surprising, the rare outcome is very surprising, and the average is about $0.469$ bits, substantially less than a fair coin's one bit.

Entropy is not variance or standard deviation. It does not depend on the numerical values of the outcomes, only on their probabilities, and it is measured in bits or nats, not in the units of the random variable.

### The coding picture

There is a useful thought experiment behind the word "information." Suppose you want to communicate outcomes drawn from $p$ as binary strings. Give an outcome $x$ an idealized codeword of length $-\log_2 p(x)$ bits. Likely outcomes get short codewords; rare outcomes get long ones. Then the expected message length is

$$\sum_x p(x)\bigl(-\log_2 p(x)\bigr)=H(p).$$

Shannon's source-coding theorem makes this precise: $H(p)$ is the fundamental lower bound on average code length per outcome, and practical schemes such as arithmetic coding over long blocks can approach it arbitrarily closely. Codewords are fractional in this idealized accounting, but the average is what matters.

So entropy is simultaneously the uncertainty in $p$ and the optimal average number of yes/no answers needed to describe a draw from $p$. For a distribution on several random variables, the same definition applies to the joint distribution. Independent variables have additive entropy; correlations reduce it, because knowing one variable tells you something about the other. For predicting a label $Y$ from an input $X$, the relevant quantity is the *conditional* entropy $H(Y\mid X)$: how much uncertainty about the label remains after seeing the input.

## 3. Cross-entropy: scoring $q$ in a $p$-world

Now split the roles. Let $p$ be the true distribution of outcomes, and let $q$ be a model, forecast, or codebook that may be wrong. Cross-entropy is

$$H(p,q)=\mathbb{E}_{X\sim p}[-\log q(X)]=-\sum_x p(x)\log q(x).$$

The average is weighted by the true frequencies $p(x)$, but the logarithm comes from the prediction $q(x)$. That is the "cross" in cross-entropy: one distribution decides how often each outcome occurs, and another supplies the surprise. Some authors write $H(p,q)$; in information theory the same symbol is sometimes reserved for joint entropy, so context matters.

If $q$ assigns high probability to outcomes that happen often under $p$, cross-entropy is low. If $q$ is frequently surprised by reality, cross-entropy is high. If $q=p$ on all outcomes with positive probability, then $H(p,p)=H(p)$.

### The key identity

For any two distributions on the same outcomes,

$$H(p,q)=H(p)+D_{\mathrm{KL}}(p\Vert q), \qquad D_{\mathrm{KL}}(p\Vert q)=\sum_x p(x)\log\frac{p(x)}{q(x)}.$$

The term $D_{\mathrm{KL}}(p\Vert q)$ is the **Kullback–Leibler divergence**, or relative entropy. It is always nonnegative, and is zero only when $p$ and $q$ agree on every outcome (assuming $q(x)>0$ whenever $p(x)>0$). If $q$ assigns probability zero to an outcome that $p$ says can occur, then $H(p,q)$ and $D_{\mathrm{KL}}(p\Vert q)$ are infinite.

This identity is the heart of the matter:

$$\underbrace{H(p,q)}_{\text{average surprise under }q}=\underbrace{H(p)}_{\text{intrinsic uncertainty of truth}}+\underbrace{D_{\mathrm{KL}}(p\Vert q)}_{\text{extra cost of using }q}.$$

The first term depends only on reality, not on your model. The second term is the avoidable penalty for the model's probabilities differing from reality. For fixed $p$, minimizing cross-entropy is therefore exactly the same as minimizing $D_{\mathrm{KL}}(p\Vert q)$. The best achievable value is $H(p)$, achieved by $q=p$; if the model family cannot represent $p$, the best model is the one closest to $p$ in KL divergence.

The KL penalty is not symmetric: $D_{\mathrm{KL}}(p\Vert q)$ and $D_{\mathrm{KL}}(q\Vert p)$ generally differ. The truth plays a privileged role because that is the distribution that generates the data. In the coding picture, $q$ specifies a codebook with idealized lengths $-\log_2 q(x)$. If outcomes are generated by $p$ and encoded with $q$'s codebook, the average length is $H(p,q)$. Shannon's optimal code for $p$ has average length $H(p)$; every mismatch wastes $D_{\mathrm{KL}}(p\Vert q)$ bits per draw.

### A first example: fair coin, overconfident model

Let the truth be a fair coin, $p=(0.5,0.5)$. Then $H(p)=1$ bit. Suppose a model insists $q=(0.9,0.1)$. Its cross-entropy is

$$H(p,q)=-\tfrac12\log_2 0.9-\tfrac12\log_2 0.1\approx 0.076+1.661=1.737\text{ bits}.$$

The model pays $0.737$ extra bits over the entropy of the truth, and that excess is exactly $D_{\mathrm{KL}}(p\Vert q)$. Notice that the model's *own* entropy is $H(q)\approx 0.469$ bits: the model feels quite certain. Reality keeps disagreeing often enough to make its average surprise larger than that of a model that honestly says 50/50. Low confidence in the model's predictions (low $H(q)$) is not the same thing as being correct or well calibrated.

### A second example: sunny, cloudy, rainy

Suppose the true probabilities are

$$p=(\underbrace{\tfrac12}_{\text{sunny}},\underbrace{\tfrac14}_{\text{cloudy}},\underbrace{\tfrac14}_{\text{rainy}}).$$

Its entropy is

$$H(p)=-\tfrac12\log_2\tfrac12-\tfrac14\log_2\tfrac14-\tfrac14\log_2\tfrac14=\tfrac12+\tfrac12+\tfrac12=1.5\text{ bits}.$$

Compare three models:

| Model $q$ | $H(p,q)$ in bits | Excess over $H(p)$ |
| --- | ---: | ---: |
| A: $(0.50,0.25,0.25)$ | $1.500$ | $0$ |
| B: $(0.40,0.30,0.30)$ | $\approx 1.529$ | $\approx 0.029$ |
| C: $(0.80,0.10,0.10)$ | $\approx 1.822$ | $\approx 0.322$ |

Model A is perfect. Model B is slightly off: it takes some probability away from sunny days and spreads it over cloudy and rainy days, costing about $0.029$ extra bits. Model C is interesting because it gives sunny days *more* probability than the truth does and gets them right the majority of the time. Yet it is badly overconfident: it gives only 10% to cloudy and rainy combined, while they actually occur 50% of the time. Each cloudy or rainy day costs Model C $-\log_2 0.1\approx 3.322$ bits of surprise, which is enough to make its average loss $1.822$ bits, worse than the modestly hedged Model B.

So cross-entropy is not merely a test of whether you rank the likely outcomes correctly. It asks whether the *sizes* of your probabilities match how often events actually occur. Large surprises on events that happen often are expensive, and assigning near-zero probability to a real possibility is the fastest way to make loss large.

## 4. Cross-entropy as the machine-learning loss

Now replace weather outcomes with class labels.

Let $x$ be an input, such as an image or a sentence prefix, and let $y$ index one of $K$ possible labels. A probabilistic classifier does not merely output a guess; it outputs a predicted distribution over labels,

$$q_\theta(k\mid x)=\text{model's probability that the label is }k,$$

for each class $k$. The target distribution is the actual label distribution $p(k\mid x)$. For a single training example, the cross-entropy loss is

$$\ell(\theta;x,y)=H\bigl(p(\cdot\mid x),q_\theta(\cdot\mid x)\bigr)=-\sum_{k=1}^K p(k\mid x)\log q_\theta(k\mid x).$$

In ordinary classification, the observed label is a **one-hot distribution**: $p(k\mid x)=1$ for the true class and $0$ for all others. That collapses the sum to one term:

$$\ell(\theta;x,y)=-\log q_\theta(y\mid x).$$

This is the negative log-probability the model assigned to the correct answer. If the model gave the correct class probability $0.9$, the loss is $-\ln 0.9\approx 0.105$ nats, a mild surprise. If it gave the correct class only $0.1$, the loss is $-\ln 0.1\approx 2.303$ nats, over three bits of surprise. In ML we use the natural log, so these values are in nats; the unit choice does not affect what is minimized.

### The training objective

For a dataset $\{(x_i,y_i)\}_{i=1}^N$, the cross-entropy loss is the average over examples:

$$\mathcal{L}(\theta)=\frac{1}{N}\sum_{i=1}^N -\ln q_\theta(y_i\mid x_i).$$

Some papers or implementations sum rather than average over examples; that changes the numerical scale and learning-rate behavior, not the minimizer. If labels are **soft** rather than one-hot—for example, distributions from human annotators, a teacher model, or label smoothing—the full sum is kept:

$$\ell(\theta;x,p)=-\sum_{k=1}^K p(k\mid x)\ln q_\theta(k\mid x).$$

### What the model actually outputs: softmax

A classifier usually computes raw real-valued scores called **logits** $z_{\theta,1}(x),\dots,z_{\theta,K}(x)$ and converts them into probabilities with the softmax function:

$$q_\theta(k\mid x)=\frac{e^{z_{\theta,k}(x)}}{\sum_{j=1}^K e^{z_{\theta,j}(x)}}.$$

The exponentials make every probability positive and the normalization makes them sum to one. Substituting this into the one-hot loss gives

$$\ell(\theta;x,y)=-z_{\theta,y}(x)+\ln\sum_{j=1}^K e^{z_{\theta,j}(x)}.$$

This is why many libraries accept raw logits and fuse the softmax with the cross-entropy computation: it is equivalent to the formula above and can be arranged numerically to avoid overflow.

For binary classification there are two classes. Let $q_\theta=P(Y=1\mid x)$ and let $y\in\{0,1\}$. Then

$$\ell(\theta;x,y)=-\bigl[y\ln q_\theta+(1-y)\ln(1-q_\theta)\bigr].$$

This is **binary cross-entropy**, also called logistic loss. If $q_\theta=\sigma(z)=1/(1+e^{-z})$, it simplifies to $\ln(1+e^z)-yz$. Multi-label classification applies a binary cross-entropy loss independently for each label.

### The best possible loss and its floor

Suppose $(X,Y)$ is really drawn from some data distribution $p_{\mathrm{data}}(x,y)$. The expected cross-entropy of a model $q_\theta(y\mid x)$ is

$$\mathbb{E}_{(X,Y)\sim p_{\mathrm{data}}}[-\ln q_\theta(Y\mid X)]
=\mathbb{E}_{X}\!\left[H\bigl(p_{\mathrm{data}}(Y\mid X)\bigr)+D_{\mathrm{KL}}\bigl(p_{\mathrm{data}}(Y\mid X)\Vert q_\theta(Y\mid X)\bigr)\right],$$

where these entropies and divergences use natural logs and are measured in nats. The first term inside the expectation is the conditional entropy of the labels given the inputs. It does not depend on $\theta$. The second term is the average mismatch between the true conditional label distribution and the model's prediction. Therefore:

- The best possible conditional model is $q_\theta(y\mid x)=p_{\mathrm{data}}(y\mid x)$; it makes the KL term zero.
- Its expected loss is the expected conditional entropy $\mathbb{E}_X[H(p_{\mathrm{data}}(Y\mid X))]$. For deterministic labels given $x$, this floor is zero. If the same input genuinely occurs with different labels—class ambiguity or label noise—the best possible loss is positive and equals the uncertainty that remains even with full knowledge of $x$.
- A model and training procedure can only reduce the KL part. If the model family is too simple, or the data is finite, the achieved loss can remain above this ideal.

## 5. Why use cross-entropy as the loss?

There are four closely related reasons: statistical, decision-theoretic, computational, and informational.

### 1. It is maximum likelihood in disguise

Assume training examples are drawn independently from the model's distribution. The likelihood of the observed labels is

$$L(\theta)=\prod_{i=1}^N q_\theta(y_i\mid x_i).$$

Since the logarithm is increasing, maximizing the likelihood is the same as maximizing the log-likelihood, which is the same as minimizing its negative:

$$\hat\theta=\arg\max_\theta\prod_{i=1}^N q_\theta(y_i\mid x_i)
=\arg\min_\theta-\sum_{i=1}^N\ln q_\theta(y_i\mid x_i).$$

Dividing by $N$ gives exactly the cross-entropy loss $\mathcal{L}(\theta)$. Thus "cross-entropy loss" and "negative log-likelihood" are two names for the same training objective in discrete classification. It is not an arbitrary penalty invented for neural networks; it is the standard maximum-likelihood estimator written as a loss. Maximizing likelihood means making the observed data as probable as possible under the model, which in turn pushes $q_\theta(y\mid x)$ toward the true conditional distribution $p(y\mid x)$.

For soft targets, the analogous likelihood is $\prod_i\prod_k q_\theta(k\mid x_i)^{p_i(k)}$, whose negative log is the full soft cross-entropy above. The same interpretation applies.

### 2. It is a proper scoring rule: honest probabilities are optimal

Cross-entropy does not only ask "did the model pick the right class?" It asks "did the model's stated confidence match how often it is right?" That is the idea of a **proper scoring rule**: a score for probabilistic forecasts whose expected value is minimized when you report your true beliefs.

For a binary event that truly happens with probability $p$, suppose you announce probability $q$. Your expected log loss (in bits) under the truth is

$$f(q)=-p\log_2 q-(1-p)\log_2(1-q).$$

Differentiate:

$$f'(q)=-\frac{p}{q}+\frac{1-p}{1-q}=0
\quad\Longrightarrow\quad p(1-q)=q(1-p)
\quad\Longrightarrow\quad q=p.$$

Since $f''(q)=p/q^2+(1-p)/(1-q)^2>0$, this is the unique minimum. Reporting anything other than the true probability costs you in expectation, and overconfidence costs disproportionately because $-\log q$ blows up as $q\to 0$.

For a concrete case, let the true probability be $p=0.8$. The best forecast, $q=0.8$, has expected loss $H(0.8,0.2)\approx 0.722$ bits. Announcing an honest 50/50 costs $1$ bit. Announcing $q=0.99$ costs about $1.34$ bits on average: although it is gloriously unsurprised on the 80% of occasions when the event happens, the 20% of failures are catastrophic enough to make it worse than the timid forecast. Even $q=0.9$ costs about $0.786$ bits, slightly more than the well-calibrated $0.8$.

This is also how cross-entropy handles labels that are genuinely noisy or ambiguous. Suppose for some input, 80% of the time the label is "cat" and 20% of the time it is "dog." The lowest achievable expected cross-entropy is the entropy of that distribution, about $0.722$ bits. A model that outputs $0.8/0.2$ attains it. A model that insists on certainties $1/0$ and $0/1$ is infinitely surprised whenever the other label occurs, so its expected loss is infinite; in a finite noisy dataset it is heavily penalized. Cross-entropy therefore pushes a model toward calibrated probabilities, not just toward confident classifications.

Cross-entropy is not the only proper scoring rule; squared error on probabilities, known as the Brier score, is another. But the logarithmic score is the one tied directly to likelihood and coding, and it penalizes confident wrong predictions especially strongly.

### 3. It gives clean gradients and a well-behaved optimization problem

The logistic and softmax parameterizations are differentiable. With softmax outputs and a one-hot target $y$, the gradient of the loss for one example with respect to the logits is remarkably simple:

$$\frac{\partial \ell}{\partial z_j}=q_j-\mathbf{1}[j=y],$$

where $q_j$ is the model's predicted probability for class $j$. For a soft target $p_j$ it is $q_j-p_j$. In words: the gradient is **predicted probability minus target probability**. If the model assigns too little probability to the correct class, the gradient pushes that class's logit up and the others down; the amount of push is proportional to how wrong the predicted probabilities are. For binary sigmoid output, the derivative with respect to the logit is simply $q_\theta-y$.

Several practical consequences follow:

- The loss is smooth and differentiable, unlike 0/1 classification accuracy, which is a step function that provides no gradient and no information about *how* wrong a prediction is.
- For a softmax output layer, negative log-likelihood is convex in the logits $z$ (a linear term plus the convex log-sum-exp), and for logistic regression it is convex in the weights. A deep network as a whole is generally nonconvex, but the final probabilistic layer is well behaved.
- With sigmoid outputs, squared error's gradient contains the factor $\sigma'(z)=q(1-q)$, which nearly vanishes when the model is confidently wrong. Cross-entropy's sigmoid gradient $q-y$ does not have that extra vanishing factor, so it keeps pushing hard when a confident prediction is wrong. Mean squared error can be used with probabilities and is a proper scoring rule, but cross-entropy is the natural likelihood loss for classification and is usually better behaved during training.

### 4. It has an information-theoretic and compression interpretation

From the coding picture, the average cross-entropy is the expected number of bits (or nats) needed to describe the observed labels using the model's predicted distribution as a codebook. The lower the cross-entropy, the more probability mass the model puts on what actually happened, and the shorter the description of the data becomes. Finding structure in data is exactly finding patterns that allow better compression; maximizing likelihood and minimizing description length are deeply linked.

This is especially transparent in language modeling. At each position, let $x$ be the preceding text and $y$ the actual next token. A language model outputs a probability distribution $q_\theta(\cdot\mid x)$ over the entire vocabulary. Training minimizes

$$-\frac{1}{T}\sum_{t=1}^T \ln q_\theta(y_t\mid x_t),$$

the average negative log-probability of the actual next tokens, in nats per token. A model that predicts common and contextually likely continuations well assigns higher probability to the real text and achieves lower cross-entropy. The exponential of this average loss is **perplexity**, $\exp(\mathcal{L})$; a loss of $\ln 2\approx 0.693$ nats per token corresponds to perplexity $2$, the uncertainty of a fair coin, while perplexity $10$ roughly corresponds to choosing uniformly among ten equally likely options at each step. Lower perplexity means better compression and better next-token prediction.

## 6. What cross-entropy does and does not mean

A few distinctions prevent a lot of confusion.

- **Entropy is not the model's uncertainty; cross-entropy is not the model's entropy either.** $H(q_\theta(\cdot\mid x))$ is how uncertain the model says it is. $H(p,q_\theta)$ is how surprised that model is by reality. A very confident model has low predictive entropy even when it is wrong, and then its cross-entropy against $p$ can be huge. Minimizing $H(q_\theta)$ alone would encourage dogmatic predictions; cross-entropy anchors the probabilities to data.
- **Cross-entropy is not accuracy, and it is not a percentage.** It is an average negative log-probability, measured in bits or nats, and can exceed 1 bit or 1 nat per example. A model that guesses uniformly among $K$ classes has loss $\ln K$ nats, and a confident wrong prediction can cost far more than one bit. Two models with the same top-1 accuracy can have different cross-entropy if they assign different probabilities to the correct and incorrect classes. Lower average cross-entropy generally signals better probabilistic predictions, but it should not be confused with accuracy.
- **Zero training loss does not mean "perfect model."** With one-hot labels, a sufficiently flexible network can drive $q_\theta(y_i\mid x_i)$ toward $1$ for every training example and make the empirical cross-entropy approach zero simply by memorizing the training set. On unseen data, such a model can be overconfident and badly miscalibrated. Expected cross-entropy on new data from the true distribution has the irreducible floor $\mathbb{E}_X[H(p_{\text{data}}(Y\mid X))]$, which is positive whenever labels are noisy or ambiguous given the inputs. Comparing a raw loss value to zero is usually not meaningful; compare it to a baseline and to the entropy floor.
- **Cross-entropy is asymmetric and is not a distance in the usual sense.** $H(p,q)\neq H(q,p)$ in general, and $D_{\mathrm{KL}}(p\Vert q)\neq D_{\mathrm{KL}}(q\Vert p)$; neither obeys the triangle inequality. The asymmetry is a feature: $p$ is the fixed reality generating the data, and $q$ is the prediction being judged.
- **Cross-entropy and KL differ by a constant, but the constant matters for interpretation.** For fixed $p$, minimizing $H(p,q)$ and minimizing $D_{\mathrm{KL}}(p\Vert q)$ are equivalent because $H(p,q)=H(p)+D_{\mathrm{KL}}(p\Vert q)$. The KL term is the part the model can reduce; the $H(p)$ term is the intrinsic difficulty of the truth. This is why a table of losses across datasets with very different entropy or different numbers of classes cannot be compared naively.
- **Discrete labels versus continuous variables.** The formulas above are for discrete outcomes. For continuous random variables, sums are replaced by integrals over probability densities. Differential entropy $h(p)=-\int p(x)\ln p(x)\,dx$ can be negative and depends on units, so it cannot be read literally as an average number of bits without discretizing. The identity $h(p,q)=h(p)+D_{\mathrm{KL}}(p\Vert q)$ still holds in matching units. Classification cross-entropy remains a discrete sum over classes and is nonnegative; density-model losses can be negative, but lower is still better.

## 7. How to read it in ML papers

- **Synonyms.** "Cross-entropy loss," "log loss," and "negative log-likelihood (NLL)" are often used interchangeably for discrete classification. "Binary cross-entropy" or "logistic loss" normally refers to the two-class version.
- **Logits are usually implicit.** A paper may say the model outputs probabilities $q_\theta$, while the implementation feeds logits $z$ to a fused softmax cross-entropy. The formula $-z_y+\ln\sum_j e^{z_j}$ is the same objective. If an implementation applies softmax separately, its cross-entropy input must be normalized probabilities; double-applying softmax would be a bug, not a different loss.
- **Mean, sum, and tokens.** Reported losses are usually means over examples or over tokens. A summed loss has the same minimizer but a different scale and gradient magnitude. In language models, be aware of whether padding tokens are masked out and whether the reported number is per token or per sequence. When comparing numbers, make sure the base and averaging convention agree.
- **Soft labels are still cross-entropy.** Label smoothing replaces the one-hot target with something like $(1-\varepsilon)\,\text{one-hot}+\varepsilon/K$, and knowledge distillation uses a teacher's full distribution. The loss is then the weighted sum $-\sum_k p(k\mid x)\ln q_\theta(k\mid x)$, not simply $-\ln q_\theta(y\mid x)$.
- **Perplexity.** In language modeling papers, perplexity is just $\exp(\text{average cross-entropy in nats})$; lower is better. It is a monotone re-expression of the loss, not a separate objective.

## The bottom line

**Entropy** is a property of the true distribution: the average surprise, or uncertainty, that it contains. **Cross-entropy** is a grade for a model in the presence of that truth: the average surprise the model experiences when outcomes are generated by $p$ but scored using $q$. It equals the truth's own entropy plus a KL-divergence penalty for mismatch, so it can never beat $H(p)$ on average, and it reaches that floor exactly when the model's probabilities equal the true ones.

Machine learning minimizes cross-entropy because, for the actual labels, it is simply the negative log-likelihood of the data under the model. That makes it a maximum-likelihood estimator, a proper scoring rule that rewards honest calibrated confidence, a smooth objective with simple and informative gradients, and an information-theoretic measure of how concisely the model can describe what actually happens. When a paper reports that cross-entropy loss went down, it is saying that the model assigned more probability to the labels or tokens that actually occurred—that it became a better probabilistic predictor of reality.

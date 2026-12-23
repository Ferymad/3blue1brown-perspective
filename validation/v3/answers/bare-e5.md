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

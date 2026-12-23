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

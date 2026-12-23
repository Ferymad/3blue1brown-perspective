# Eigenvectors: the directions a matrix can't twist

The one-sentence version: **an eigenvector is a direction that a linear transformation only stretches or shrinks, never knocks off its line; the eigenvalue is the stretch factor.** But there is a correction to make first, because it is a big part of why people make a fuss.

## First, a correction: they are not guaranteed

It is not true that every real 2×2 matrix has two real eigenvectors.

- **A 90° rotation**, $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, sends $(x,y)$ to $(-y,x)$. It turns every nonzero vector a quarter turn, so no vector stays on its original line. Its characteristic polynomial is $\lambda^2+1$, whose roots are $\pm i$: no real eigenvalues, and therefore **no real eigenvectors**.
- **A shear**, $S=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, sends $(x,y)$ to $(x+y,y)$. Its only eigenvalue is $1$, and its only eigenvectors are nonzero multiples of $(1,0)$: **one eigendirection, not two**. It is not diagonalizable, even over $\mathbb{C}$.
- **A scalar matrix** like $2I$ has eigenvalue $2$ with *every* nonzero vector as an eigenvector; there is no privileged pair of directions.

What is true is this:

- Over $\mathbb{C}$, every 2×2 matrix has two eigenvalues counted with multiplicity.
- A real matrix has a real eigenvector exactly when it has a real eigenvalue.
- Every **symmetric** 2×2 matrix has two real, orthogonal eigendirections (the spectral theorem), which is why symmetric matrices are so well behaved.
- "Two eigenvectors" always means two *independent directions*: any nonzero multiple of an eigenvector is another eigenvector.

For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, the characteristic polynomial is $\lambda^2-(a+d)\lambda+(ad-bc)$ and its discriminant is $\Delta=(a+d)^2-4(ad-bc)$:

| $\Delta$ | Eigenvalues | Real eigendirections | What $A$ does |
|---|---|---|---|
| $>0$ | two distinct real | two independent | stretches/flips along two lines; diagonalizable |
| $=0$ | one repeated real | one, or all if $A$ is scalar | shear-like; not diagonalizable unless scalar |
| $<0$ | complex conjugate pair | none | rotation-scaling in disguise |

So real eigenvectors are a *special* feature, not a universal one. (Complex eigenvalues are not a defect: if $\lambda=a+bi$, then $|\lambda|$ is a stretch factor and $\arg\lambda$ is a rotation angle.)

## The intuition: the map's own axes

A matrix is best thought of as a verb: it moves every vector in the plane. A generic vector gets knocked off its line. For example, with $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, the standard basis vectors go to $A(1,0)=(2,1)$ and $A(0,1)=(1,2)$; neither stays on its original axis. The $x$- and $y$-axes are not special to this transformation.

But some directions *are* special. An eigenvector $\mathbf{v}$ satisfies

$$A\mathbf{v}=\lambda\mathbf{v}.$$

In words: $A$ sends $\mathbf{v}$ to a scalar multiple of itself. It may stretch it, shrink it, leave it alone, or flip it to the opposite side, but it never rotates it off its line through the origin. The scalar $\lambda$ is the eigenvalue:

- $\lambda>1$: stretched by that factor;
- $0<\lambda<1$: shrunk toward the origin;
- $\lambda=1$: fixed;
- $\lambda<0$: flipped across the origin and scaled by $|\lambda|$;
- $\lambda=0$: collapsed to zero (the eigenvector lies in the kernel).

"Eigen" is German for "own": these are the transformation's own directions, its natural axes, its grain. An eigenvector is a direction, not a particular arrow: if $\mathbf{v}$ works, so do $2\mathbf{v}$, $-\mathbf{v}$, and $7.3\mathbf{v}$.

Here is a geometric picture. Apply $A$ to every vector on the unit circle; the circle becomes an ellipse. For a symmetric matrix, the axes of that ellipse point exactly along the eigenvectors, and the semi-axis lengths are $|\lambda_1|$ and $|\lambda_2|$; the sign of an eigenvalue tells you whether that axis gets flipped. The matrix is just "stretch by $\lambda_1$ along one perpendicular direction, by $\lambda_2$ along the other."

**Why this is the key to everything: diagonalization.** In the standard basis, the coordinates of $A\mathbf{x}$ are mixed together. In the eigenbasis, they are not. If $\mathbf{v}_1,\mathbf{v}_2$ are eigenvectors with eigenvalues $\lambda_1,\lambda_2$, then

$$A(c_1\mathbf{v}_1+c_2\mathbf{v}_2)=c_1\lambda_1\mathbf{v}_1+c_2\lambda_2\mathbf{v}_2.$$

The two coordinates evolve independently: the 2D problem becomes two 1D multiplications. Writing $A=PDP^{-1}$, where the columns of $P$ are the eigenvectors and $D=\operatorname{diag}(\lambda_1,\lambda_2)$, is exactly "translate into the map's own language, do something trivial, translate back."

**The iteration picture.** Feed a vector through $A$ over and over. An eigenvector marches along its line, scaling by $\lambda$ each step: $A^n\mathbf{v}=\lambda^n\mathbf{v}$. A general vector is a mixture of eigen-directions, and each ingredient scales at its own rate. The ingredient with the largest $|\lambda|$ eventually dominates. That single observation explains most of the applications below.

## A concrete example

Take

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$

**Eigenvalues.** $\det(A-\lambda I)=(2-\lambda)^2-1=\lambda^2-4\lambda+3=(\lambda-3)(\lambda-1)$, so $\lambda_1=3$ and $\lambda_2=1$. (Check: trace $=4=3+1$, determinant $=3=3\cdot1$.)

**Eigenvectors.**

- For $\lambda=3$: $A-3I=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$, so $-x+y=0$, i.e. $y=x$. Take $\mathbf{v}_1=(1,1)$. Check: $A(1,1)=(3,3)=3(1,1)$.
- For $\lambda=1$: $A-I=\begin{pmatrix}1&1\\1&1\end{pmatrix}$, so $x+y=0$, i.e. $y=-x$. Take $\mathbf{v}_2=(1,-1)$. Check: $A(1,-1)=(1,-1)=1\cdot(1,-1)$.

Geometrically, $A$ stretches the diagonal $y=x$ by a factor of $3$ and leaves the anti-diagonal $y=-x$ fixed. That is the whole transformation, described in one sentence; the standard $x,y$ axes were a distraction.

Because $\mathbf{v}_1,\mathbf{v}_2$ are independent, $A=PDP^{-1}$ with

$$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad D=\begin{pmatrix}3&0\\0&1\end{pmatrix},$$

and therefore

$$A^n=PD^nP^{-1}=\frac12\begin{pmatrix}3^n+1 & 3^n-1\\ 3^n-1 & 3^n+1\end{pmatrix}.$$

For $n=1$ this gives back $A$. This is the practical payoff: the 100th power is written down instantly, with no matrix multiplication.

Now attach a story to it. Suppose two quantities evolve together by $\mathbf{x}_{n+1}=A\mathbf{x}_n$, starting from $\mathbf{x}_0=(1,0)$. Decompose the initial state into eigen-directions:

$$(1,0)=\tfrac12(1,1)+\tfrac12(1,-1).$$

Then

$$\mathbf{x}_n=A^n\mathbf{x}_0=\tfrac12\,3^n(1,1)+\tfrac12\,1^n(1,-1)=\begin{pmatrix}(3^n+1)/2\\ (3^n-1)/2\end{pmatrix}.$$

The sequence is

$$(1,0)\to(2,1)\to(5,4)\to(14,13)\to(41,40)\to\cdots$$

The state roughly triples each step, and its direction becomes almost exactly $(1,1)$: the $(1,-1)$ component never grows, so the dominant eigenvector captures the long-run behavior. Without eigenvalues, you would be computing vectors and guessing the pattern; with them, you know immediately that the growth factor is $3$ and the limiting direction is $(1,1)$. If instead you start exactly along $(1,-1)$, you stay there forever: that is an invariant mode.

## Why the fuss is warranted

Eigenvectors are how you find the natural coordinates of a linear process. A few places where that idea is the whole game:

- **Powers and recurrences.** Fibonacci numbers come from $M=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, whose eigenvalues are $\varphi=(1+\sqrt5)/2$ and $\psi=(1-\sqrt5)/2$; diagonalizing $M$ gives Binet's formula. The golden ratio is an eigenvalue.
- **Differential equations.** For $d\mathbf{x}/dt=A\mathbf{x}$, each eigenvector gives a solution $e^{\lambda t}\mathbf{v}$. The eigenvalues tell you which modes grow, decay, or oscillate, so they decide stability.
- **Data and PCA.** The eigenvectors of a covariance matrix point along the directions of greatest variance, and the eigenvalues say how much variance each direction carries.
- **Markov chains and PageRank.** Long-run distributions are eigenvectors with eigenvalue $1$; the dominant eigenvector of a link matrix is the PageRank vector.
- **Physics.** Normal modes of vibrating systems, and energy eigenstates in quantum mechanics. In infinite dimensions, eigenvectors become eigenfunctions (sine waves, Fourier modes).

The "not always" part matters too. A rotation has no real eigenvectors; it cannot be diagonalized over $\mathbb{R}$, though over $\mathbb{C}$ its eigenvalues $e^{\pm i\theta}$ encode the rotation. A shear cannot be diagonalized at all; its "missing" eigendirection is genuine mixing, handled by Jordan form. Symmetric matrices never suffer this, which is why the spectral theorem is such a cornerstone.

**Bottom line:** an eigenvector is a direction a transformation only scales; the eigenvalue is the scale. Finding them means finding the axes along which a complicated motion is secretly simple. For symmetric matrices they always exist and are perpendicular. For a general 2×2 matrix they may fail to exist (rotation) or be too few (shear), and those failures are informative rather than exceptions to a rule.

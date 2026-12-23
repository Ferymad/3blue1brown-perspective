# What an eigenvector actually is

Hold on, that premise isn't quite right. Not every real $2\times2$ matrix has two real eigenvectors.

Take

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

It sends $(1,0)$ to $(0,1)$ and $(0,1)$ to $(-1,0)$, a $90^\circ$ rotation. Every nonzero vector gets turned off its line, so $R$ has no real eigenvectors at all. Its characteristic polynomial is $\lambda^2+1$, whose roots are $\pm i$.

There is a second way the claim can fail. The shear

$$S=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

has the real eigenvalue $1$ twice, but $(S-I)v=0$ forces $v_y=0$, so the $x$-axis is its only eigendirection. One independent eigenvector, not two.

One counting point before the corrected statement: if $v$ is an eigenvector, so is $cv$ for every nonzero $c$. Eigenvectors come in whole lines through the origin, so what matters is the number of independent lines.

What is true is a three-case story. A real $2\times2$ matrix with $\operatorname{tr}(A)^2-4\det(A)>0$ has two distinct real eigenvalues and exactly two real eigendirections. If the discriminant is zero, the matrix is either a scalar multiple of the identity (every direction is an eigenvector) or has only one eigendirection, like the shear. If it is negative, there are none. Over $\mathbb C$, every $2\times2$ matrix has two eigenvalues counted with multiplicity, but they need not be real, and a repeated real eigenvalue still need not give two independent eigenvectors. Symmetric matrices, which show up a lot in first courses, always do have two real perpendicular eigendirections; that is the happy special case, not the general rule.

## The picture I'd like you to carry

A $2\times2$ matrix is a linear transformation of the plane. It moves every vector. Pick a vector, draw its line through the origin, and watch where it goes. Most vectors get knocked off that line. An eigenvector is one whose line survives: the output is still on the same line through the origin. It may be stretched, squashed, or reversed, but it is not tilted. The eigenvalue is the factor: $Av=\lambda v$. If $\lambda=3$, that direction is stretched by $3$. If $\lambda=\frac12$, it is squashed by half. If $\lambda=-1$, it is flipped. If $\lambda=1$, it does not move at all.

"Eigen" is German for "own": an eigenvector is a direction the transformation keeps as its own. The whole picture lives on one question: which lines through the origin are mapped to themselves?

The simplest case is a diagonal matrix, say $\begin{pmatrix}2&0\\0&3\end{pmatrix}$. It doubles the $x$-coordinate and triples the $y$-coordinate, so the coordinate axes are the eigenvectors. In those coordinates the matrix does nothing except scale each coordinate independently. A general matrix like $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ couples the coordinates: changing $x$ also changes $y$, and most arrows get tilted. But it still has two hidden axes. Along $(1,1)$ it stretches by $3$; along $(1,-1)$ it does nothing. Those are its eigenvectors.

If you find two independent eigenvectors, use them as your new coordinate axes. In that basis the matrix becomes diagonal: the transformation is just a stretch along each new axis. This is the beginning of the answer to "why the fuss." A diagonal matrix is the simplest thing a linear transformation can be, and eigenvectors are how you discover that a general matrix was diagonal in disguise. Once you are in the eigenbasis, applying the matrix over and over is trivial: each ingredient is multiplied by its own eigenvalue, $\lambda_1^n$ and $\lambda_2^n$, and the directions never mix again. The eigenvalues tell you the long-run fate of the process: growth, decay, oscillation, or steady state. For $2\times2$ the computation is a quadratic; the concept is what scales.

## Where the quadratic comes from

The definition is $Av=\lambda v$ for some nonzero $v$. Rewrite it as

$$(A-\lambda I)v=0.$$

For a nonzero solution to exist, $A-\lambda I$ must be singular, so

$$\det(A-\lambda I)=0.$$

For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, this is

$$\lambda^2-(a+d)\lambda+(ad-bc)=\lambda^2-\operatorname{tr}(A)\lambda+\det(A)=0.$$

That is the characteristic equation. Its discriminant is $\operatorname{tr}(A)^2-4\det(A)$, the quantity that decides whether the roots are real and distinct. The quadratic is not a magic recipe; it is the condition that $A-\lambda I$ collapses some direction to zero. The direction it collapses is the eigenvector.

## A concrete example: applying $A$ ten times

Take

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$

Its trace is $4$ and its determinant is $3$, so the characteristic equation is $\lambda^2-4\lambda+3=(\lambda-3)(\lambda-1)=0$. The eigenvalues are $3$ and $1$.

For $\lambda=3$, $A-3I=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$, so $-x+y=0$ and the eigendirection is $(1,1)$. Check: $A(1,1)=(3,3)=3(1,1)$.

For $\lambda=1$, $A-I=\begin{pmatrix}1&1\\1&1\end{pmatrix}$, so $x+y=0$ and the eigendirection is $(1,-1)$. Check: $A(1,-1)=(1,-1)=1(1,-1)$.

So $A$ stretches the line $y=x$ by a factor of $3$ and fixes the line $y=-x$. (They are perpendicular because $A$ is symmetric; that is a bonus, not a requirement.) Most vectors are not eigenvectors: $A(1,2)=(4,5)$, which is not a multiple of $(1,2)$.

Now start from the ordinary vector $(1,0)$. It is a mixture of the two eigendirections:

$$(1,0)=\tfrac12(1,1)+\tfrac12(1,-1).$$

Before reading on, guess: after applying $A$ ten times, will the result point closer to the stretched line $y=x$ or the fixed line $y=-x$?

The fixed line is tempting, since it is the direction that never changes. But the stretched component is the one that grows:

$$A^{10}(1,0)=\tfrac12\cdot 3^{10}(1,1)+\tfrac12\cdot 1^{10}(1,-1)=\tfrac12(59049+1,\,59049-1)=(29525,29524).$$

That is almost exactly parallel to $(1,1)$; its two coordinates differ by $1$. The component along the fixed line stayed at $\frac12$, while the component along the stretched line grew to $\frac{59049}{2}$. Growth beats fixedness.

More generally, with $P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ and $D=\operatorname{diag}(3,1)$, we have $A=PDP^{-1}$, so

$$A^n=PD^nP^{-1}=\tfrac12\begin{pmatrix}3^n+1&3^n-1\\3^n-1&3^n+1\end{pmatrix}.$$

At $n=1$ this gives $\begin{pmatrix}2&1\\1&2\end{pmatrix}$, as it should. Ten matrix multiplications by hand would be tedious; the eigenbasis does it with two scalar powers and gives a formula for every $n$ at once. This is the pattern people make a fuss about. The same idea works in any dimension: in the eigenbasis, powers and exponentials of a matrix are computed one coordinate at a time. It is how you solve linear recurrences (Fibonacci is the classic case), how you find the long-run behavior of a Markov chain (an eigenvalue of $1$ gives a steady state), how you solve systems of linear differential equations, and how you find the principal axes of a covariance matrix. The eigenvalues are the rates; the eigenvectors are the modes.

## The fine print

The rotation and the shear are the two ways the "always two real eigenvectors" story fails: complex eigenvalues, or a repeated eigenvalue with only a one-dimensional eigenspace. A scalar matrix like $2I$ is a third kind of edge case: every direction is an eigenvector, so "two" was never the right count without "independent."

The picture of surviving lines is motivation, not proof. The determinant condition is what settles existence and counts the cases: $\Delta>0$ gives exactly two eigendirections, $\Delta=0$ gives either every direction or one, and $\Delta<0$ gives none. Over $\mathbb C$, the rotation does have eigenvectors, with eigenvalues $\pm i$; that is one reason complex numbers are natural here. I have stayed with real $2\times2$ matrices. The $n\times n$ story has more cases (repeated eigenvalues, Jordan blocks, numerical sensitivity), which is where the subject goes next.

## A problem to try

The Fibonacci matrix is

$$F=\begin{pmatrix}1&1\\1&0\end{pmatrix}.$$

(a) Find its eigenvalues and eigenvectors. (b) Use them to find a closed form for $F^n(1,0)$, and check that the first entry is the $(n+1)$st Fibonacci number (with $F_1=F_2=1$). (c) Which eigenvalue controls the growth as $n$ gets large?

Try it before reading on.

The characteristic equation is $\lambda^2-\lambda-1=0$, with roots $\varphi=\frac{1+\sqrt5}{2}$ and $\psi=\frac{1-\sqrt5}{2}$. Since $\varphi^2=\varphi+1$, we have $F(\varphi,1)=(\varphi+1,\varphi)=\varphi(\varphi,1)$, so $(\varphi,1)$ is an eigenvector for $\varphi$. Likewise $(\psi,1)$ is an eigenvector for $\psi$. Writing

$$(1,0)=\frac{1}{\sqrt5}(\varphi,1)-\frac{1}{\sqrt5}(\psi,1)$$

gives

$$F^n(1,0)=\frac{1}{\sqrt5}\left(\varphi^n(\varphi,1)-\psi^n(\psi,1)\right),$$

whose first coordinate is

$$\frac{\varphi^{n+1}-\psi^{n+1}}{\sqrt5},$$

Binet's formula for the $(n+1)$st Fibonacci number. Since $|\psi|\approx 0.618<1$, the $\psi$ term dies out and the growth is governed by the dominant eigenvalue $\varphi\approx 1.618$. It is the same dominant-eigenvalue story as before, now with a decaying piece.

The sentence I would keep: an eigenvector is a direction a transformation keeps as its own line, and its eigenvalue is the factor by which that line is stretched, so in the eigenbasis a complicated transformation is just independent scalings. The click is not the same as being able to do it. You build the feel by working the calculations, so try the Fibonacci matrix with a pencil before trusting the answer above.

A next question worth asking: what does a $3\times3$ rotation do, and why must it have at least one real eigendirection?

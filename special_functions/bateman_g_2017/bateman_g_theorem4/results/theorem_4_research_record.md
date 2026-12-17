# 2017 Bateman G-function paper — Theorem 4 research record

## Source statement

Mahmoud, Talat and Moustafa (2017), Theorem 4, equation (21), states that for every \(x>0\),

\[
\ln\!\left(1+\frac{1}{x+\frac{4}{e^2-4}}\right)
+\frac{2}{x(x+1)}
<G(x)<
\ln\!\left(1+\frac{1}{x+1}\right)
+\frac{2}{x(x+1)},
\]

and that the constants \(1\) and \(4/(e^2-4)\) are best possible.

We retain the paper's normalization \(G(x)=\psi((x+1)/2)-\psi(x/2)\). In the user's beta normalization, \(G=2\beta\), so divide the displayed inequality by two.

## Exact reduction

Define

\[
f(x)=e^{G(x+2)}-1,\qquad
h(x)=\frac1{f(x)},\qquad q(x)=h(x)-x.
\]

Then, exactly,

\[
q(x)+x=\frac1{e^{G(x+2)}-1},
\quad e^{G(x+2)}=1+\frac1{x+q(x)},
\]

and the recurrence \(G(x)=G(x+2)+2/[x(x+1)]\) yields

\[
G(x)=M(q(x),x),\qquad
M(\mu,x)=\ln\!\left(1+\frac1{x+\mu}\right)+\frac2{x(x+1)}.
\]

Also, \(\partial M/\partial\mu=-1/[(x+\mu)(x+\mu+1)]<0\).

## Analytical convexity justification

For \(y>0\), use the Laplace representation

\[
G(y)=\int_0^\infty e^{-yt}w(t)\,dt,
\qquad w(t)=\frac{2}{1+e^{-t}}.
\]

Define the probability density

\[
p_y(t)=\frac{e^{-yt}w(t)}{G(y)},\qquad t>0.
\]

It is log-concave because

\[
(\log p_y)''(t)=(\log w)''(t)
=-\frac{e^t}{(1+e^t)^2}<0.
\]


The result follows from Theorem 3 of Bagnoli and Bergstrom (2005, Section 3.2), which states that if a continuously differentiable probability density is log-concave on an interval, then its reliability (survival) function is also log-concave. Since \(p_y\) is continuously differentiable and strictly log-concave on \((0,\infty)\), its survival function \(S_y\) is log-concave there. By continuity, the resulting inequality also extends to \(t=0\) or \(s=0\).
 Since \(S_y(0)=1\), log-concavity implies

\[
S_y(t+s)\le S_y(t)S_y(s),\qquad s,t\ge0.
\]

Using the tail-integral formulas for moments and Tonelli's theorem,

\[
\frac{\mathbb E_y[T^2]}2
=\int_0^\infty\!\int_0^\infty S_y(t+s)\,dt\,ds
\le \left(\int_0^\infty S_y(t)\,dt\right)^2
=\mathbb E_y[T]^2.
\]

The moment identities are

\[
\mathbb E_y[T]=-\frac{G'(y)}{G(y)},\qquad
\mathbb E_y[T^2]=\frac{G''(y)}{G(y)}.
\]

Therefore

\[
G(y)G''(y)\le2G'(y)^2.
\]

Since \(G(y)>0\) and \(\coth u>1/u\) for \(u>0\),

\[
G'(y)^2\coth\!\left(\frac{G(y)}2\right)
>\frac{2G'(y)^2}{G(y)}
\ge G''(y).
\]

Direct differentiation gives

\[
h''(x)=\frac{e^{G(y)}}{(e^{G(y)}-1)^2}
\left[G'(y)^2\coth\!\left(\frac{G(y)}2\right)-G''(y)\right]>0,
\qquad y=x+2.
\]

Thus \(h'\) is strictly increasing. Lemma 3.1, equation (20), of the 2017 paper gives

\[
\lim_{x\to\infty}h'(x)=1.
\]

It follows that \(h'(x)<1\) for every finite \(x>0\), so

\[
q'(x)=h'(x)-1<0.
\]

## Sharp endpoint limits and conclusion

By Lemma 3.1, equation (19),

\[
\lim_{x\to\infty}q(x)=1.
\]

At the other endpoint, using \(G(2)=2-\ln4\),

\[
\lim_{x\to0^+}q(x)
=\frac1{e^{G(2)}-1}
=\frac4{e^2-4}.
\]

Strict decrease gives

\[
1<q(x)<\frac4{e^2-4},\qquad x>0.
\]

Since \(M\) is strictly decreasing in its first argument and \(G(x)=M(q(x),x)\),

\[
M\!\left(\frac4{e^2-4},x\right)<G(x)<M(1,x),
\]

which is exactly Theorem 4. The constants are best possible because they are the endpoint limits of \(q\).

## Proof-status note

The argument above supplies a rigorous replacement for the paper's convexity justification. In the paper, the approximate values of \(h'(0)\) and \(h'(1)\) are followed by a convexity assertion; those two numerical values alone do not establish convexity. Our proof instead uses log-concavity of \(p_y\) and its survival function.

The log-concavity/survival-function result is supported by Theorem 3 of Bagnoli and Bergstrom (2005, Section 3.2), as specified in the additional reference below. The finite-grid Python computation is a diagnostic only; it is not used as proof of the inequality for all \(y>2\).

## Computational verification

- Script: `verification/verify_theorem_4_convexity.py`
- Plot script: `verification/plot_theorem_4_q.py`
- Plot: `plots/theorem_4_q_bounds.png`
- Precision: 60 decimal digits in the delivered verification script.
- Grid: 2,000 logarithmically spaced points on \([2,8002]\).

The computation checks positivity of the convexity expressions and samples \(q\). It is supplementary to, not a substitute for, the analytical proof.

## Source

M. Mahmoud, A. Talat and H. Moustafa, “Some Approximations of the Bateman’s G-function,” *Journal of Computational Analysis and Applications*, 23(6) (2017), 1165–1178, Theorem 4, equations (19)–(22), pp. 1171–1173.


## Additional reference for the convexity proof

Bagnoli, M. and Bergstrom, T. (2005).
"Log-concave probability and its applications."
Economic Theory, 26(2), 445–469.
https://doi.org/10.1007/s00199-004-0514-4.

Relevant result: Theorem 3, Section 3.2,
on the inheritance of log-concavity by reliability functions.

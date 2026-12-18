# Nielsen beta function and Bateman G-function — Theorem 1 remainder verification (2017 paper)

## Scope and source

This folder records a separate investigation of Theorem 1 in Mansour Mahmoud and Hanan Almuashi, “On some inequalities of the Bateman’s G-function,” *Journal of Computational Analysis and Applications* 22(4) (2017), 672–683. The theorem is stated using the Bateman G-function, normalized here as twice the Nielsen beta function:

\[
\boxed{G(x)=2\beta(x)},\qquad
\beta(x)=\sum_{n=0}^{\infty}\frac{(-1)^n}{x+n}
=\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt,
\quad x>0.
\]

Equivalently, by the digamma identity,

\[
G(x)=\psi\!\left(\frac{x+1}{2}\right)-\psi\!\left(\frac{x}{2}\right).
\]

The paper's equation (10) writes the next-term remainder using a parameter \(\theta_1\in(0,1)\) and states that it is independent of \(x\). The investigation below proves the remainder bound with an \(x\)-dependent parameter. The claimed independence is incompatible with the numerical values recorded in `numerical_verification.csv`.

## Integral representation

Starting from the Nielsen beta integral and the normalization \(G(x)=2\beta(x)\),

\[
G(x)=2\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

Since \(\frac{2}{1+e^{-t}}=1+\tanh(t/2)\), this becomes

\[
G(x)-\frac1x=\int_0^\infty \tanh\left(\frac t2\right)e^{-xt}\,dt.
\]

This is the integral representation used in the 2017 paper.

It also uses

\[
\tanh\left(\frac t2\right)=\sum_{k=1}^\infty
\frac{4t}{t^2+\pi^2(2k-1)^2}.
\]

Set \(a_k=\pi(2k-1)\). For every integer \(m\geq1\), the exact algebraic identity

\[
\frac1{a^2+t^2}=\sum_{j=0}^{m-1}\frac{(-1)^jt^{2j}}{a^{2j+2}}
+\frac{(-1)^mt^{2m}}{a^{2m}(a^2+t^2)}
\]

holds. Multiplication by \(4t\) and summation over \(k\) gives

\[
\tanh\left(\frac t2\right)=
\sum_{n=1}^m4(-1)^{n-1}t^{2n-1}
\sum_{k=1}^\infty a_k^{-2n}+(-1)^mR_m(t),
\]

where

\[
R_m(t)=\sum_{k=1}^\infty
\frac{4t^{2m+1}}{a_k^{2m}(a_k^2+t^2)}>0.
\]

The coefficient identity

\[
4\sum_{k=1}^\infty a_k^{-2n}
=\frac{2(2^{2n}-1)|B_{2n}|}{(2n)!}
\]

follows from the odd-integer zeta sum and Euler's formula for \(\zeta(2n)\). Since \(B_{2n}=(-1)^{n-1}|B_{2n}|\),

\[
\tanh\left(\frac t2\right)=
\sum_{n=1}^m\frac{2(2^{2n}-1)B_{2n}}{(2n)!}t^{2n-1}
+(-1)^mR_m(t).
\]

## Kernel bound

Since \(a_k^2+t^2>a_k^2\),

\[
0<R_m(t)<4t^{2m+1}\sum_{k=1}^\infty a_k^{-2m-2}
=\frac{2(2^{2m+2}-1)|B_{2m+2}|}{(2m+2)!}t^{2m+1}.
\]

## Integrated remainder theorem

Integrating against \(e^{-xt}\) and using

\[
\int_0^\infty t^{2n-1}e^{-xt}\,dt=\frac{(2n-1)!}{x^{2n}},
\]

we obtain

\[
G(x)=\frac1x+\sum_{n=1}^m\frac{(2^{2n}-1)B_{2n}}{nx^{2n}}
+(-1)^m\int_0^\infty R_m(t)e^{-xt}\,dt.
\]

The kernel bound implies

\[
0<\int_0^\infty R_m(t)e^{-xt}\,dt
<\frac{(2^{2m+2}-1)|B_{2m+2}|}{(m+1)x^{2m+2}}.
\]

Define

\[
\theta_m(x)=\frac{(-1)^m(m+1)x^{2m+2}}
{(2^{2m+2}-1)|B_{2m+2}|}
\int_0^\infty R_m(t)e^{-xt}\,dt.
\]

Then, for every \(x>0\) and integer \(m\geq1\),

\[
\boxed{0<\theta_m(x)<1}
\]

and

\[
\boxed{
G(x)=\frac1x+\sum_{n=1}^m\frac{(2^{2n}-1)B_{2n}}{nx^{2n}}
+\frac{(2^{2m+2}-1)B_{2m+2}}
{(m+1)x^{2m+2}}\theta_m(x).
}
\]

Thus the remainder inequality is valid with an \(x\)-dependent parameter. This argument does **not** establish that \(\theta_m\) is independent of \(x\).

## Special case m=1

For \(m=1\),

\[
R_1(t)=\sum_{k=1}^\infty\frac{4t^3}{a_k^2(a_k^2+t^2)},
\qquad 0<R_1(t)<\frac{t^3}{24}.
\]

Therefore

\[
-\frac1{4x^4}<G(x)-\frac1x-\frac1{2x^2}<0,
\]

and

\[
\theta_1(x)=-4x^4\left(G(x)-\frac1x-\frac1{2x^2}\right)\in(0,1).
\]

The computed values \(\theta_1(0.1)\approx0.0164952457\) and \(\theta_1(20)\approx0.9950521822\) demonstrate numerically that this parameter is not constant in \(x\).

## Numerical verification record

`verify_theorem1_remainder.py` uses 70-digit `mpmath` arithmetic. It compares the normalized remainder obtained directly from the digamma formula with an independent integral of the exact positive kernel \(R_m\), for \(m=1,2,3,4\) and \(x\in\{0.1,0.5,1,2,5,10,20\}\). Results are saved in `numerical_verification.csv` and summarized in `verification_summary.txt`. The graph is `theta_remainder_plot.png`.

These computations are corroborative checks only. The universal bound \(0<\theta_m(x)<1\) is established by the analytical argument above, not by finite sampling.

## Open questions

1. Prove or disprove \(\theta_m'(x)>0\) for all \(x>0\).
2. Prove or disprove \(\theta_{m+1}(x)<\theta_m(x)\) for all \(x>0\).
3. Complete a source-faithful comparison with the exact wording and derivation in equations (10)–(14) of the 2017 paper.


## Notation and normalization note

Throughout this project, \(\beta\) denotes the Nielsen beta function and \(G=2\beta\). The digamma-difference formula is an equivalent representation, not a different normalization. All coefficients and remainder parameters above refer to this convention.

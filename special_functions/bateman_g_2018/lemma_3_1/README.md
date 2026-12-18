# Lemma 3.1 — Asymptotic Expansion of the Generalized Bateman G-Function

## Reference

Mahmoud and Almuashi (2018), *Generalized Bateman's G-function and its bounds*, Journal of Computational Analysis and Applications, Vol. 24, No. 1.

## Definition

For \(0<h<2\) and \(x>0\),

\[
G_h(x)=\psi\left(\frac{x+h}{2}\right)-\psi\left(\frac{x}{2}\right).
\]

Its integral representation is

\[
G_h(x)=2\int_0^\infty\frac{1-e^{-ht}}{1-e^{-2t}}e^{-xt}\,dt.
\]

## Lemma 3.1

\[
G_h(x)\sim\sum_{n=1}^{\infty}
\frac{(-1)^{n+1}2^n}{n}
\left[B_n\left(\frac h2\right)-B_n(0)\right]\frac1{x^n}.
\tag{22}
\]

Equivalently,

\[
G_h(x)\sim\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}n
\left[\sum_{r=0}^{n-1}\binom nr2^rB_rh^{n-r}\right]\frac1{x^n}.
\tag{23}
\]

Here \(B_n(a)\) denotes the Bernoulli polynomial, \(B_r=B_r(0)\), and \(B_1=-1/2\).

## Analytical proof

Set

\[
K_h(t)=2\frac{1-e^{-ht}}{1-e^{-2t}}.
\]

The Bernoulli polynomial generating function is

\[
\frac{ze^{az}}{e^z-1}
=\sum_{n=0}^{\infty}B_n(a)\frac{z^n}{n!}.
\]

Subtracting the generating functions at \(a=h/2\) and \(a=0\), and setting \(z=-2t\), gives

\[
-tK_h(t)=
\sum_{n=1}^{\infty}
\left[B_n\left(\frac h2\right)-B_n(0)\right]
\frac{(-2t)^n}{n!}.
\]

Therefore,

\[
K_h(t)=
\sum_{n=1}^{\infty}
\frac{(-1)^{n+1}2^n}{n!}
\left[B_n\left(\frac h2\right)-B_n(0)\right]t^{n-1}.
\]

Applying Watson's lemma to the Laplace integral and using

\[
\int_0^\infty t^{n-1}e^{-xt}\,dt
=\frac{(n-1)!}{x^n}
\]

gives expansion (22). Expanding the Bernoulli polynomial in powers of \(h/2\) gives (23).

The symbol \(\sim\) denotes an asymptotic expansion, not a claim of convergence of the infinite series.

## Verification results

1. Generating-function identity verified symbolically through order 8: PASS.
2. Equivalence of coefficients in (22) and (23), for \(n=1,\ldots,10\): PASS.
3. Numerical tests performed at 80 decimal digits for \(h=0.3,0.8,1.2,1.8\) and \(x=10,20,50,100\).
4. All 16 numerical tests passed. The six-term approximation had smaller error than the four-term approximation in every test.

Numerical checks support the asymptotic expansion but are distinct from its analytical proof.

## Plot

`plots/lemma_3_1_asymptotic_errors.png`

The plot compares the numerical errors of the four-term and six-term asymptotic approximations.

## Reproducibility

Run these commands from the repository root:

```bash
python special_functions/bateman_g_2018/lemma_3_1/verification/verify_coefficients.py
python special_functions/bateman_g_2018/lemma_3_1/verification/verify_lemma_3_1.py

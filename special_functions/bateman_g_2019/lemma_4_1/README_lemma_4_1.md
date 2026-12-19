# Hegazy et al. (2019), Lemma 4.1 — Verification

## Source and statement

Source: Ahmed Hegazy et al., *Some best approximation formulas and
inequalities for the Bateman's G-function*, Journal of Computational
Analysis and Applications, Vol. 27, No. 1 (2019), pp. 118–135.
Lemma 4.1 appears on printed pages 127–128.

The approximation family in Equation (21) is

\[
A_{\alpha,\beta,\rho,\sigma}(n)
=\frac12\ln\left(1+
\frac{\alpha n+\beta}{n^2+\rho n+\sigma}\right)
+\frac{2}{n(n+1)},\qquad n\in\mathbb N.
\]

The paper selects

\[
\alpha=2,\quad \beta=3,\quad \rho=2,\quad \sigma=\frac43.
\]

Define

\[
G(x)=\psi\left(\frac{x+1}{2}\right)-\psi\left(\frac{x}{2}\right),
\qquad
\chi_n=G(n)-A_{2,3,2,4/3}(n).
\]

The lemma states that \(\chi_n\to0\) with speed estimated by \(n^{-5}\).

## Asymptotic verification

The expansions are

\[
G(n)=\frac1n+\frac1{2n^2}-\frac1{4n^4}
+\frac1{2n^6}-\frac{17}{8n^8}+O(n^{-10}),
\]

and

\[
A_{2,3,2,4/3}(n)
=\frac1n+\frac1{2n^2}-\frac1{4n^4}
-\frac{16}{45n^5}+\frac{19}{6n^6}
-\frac{2080}{189n^7}+\frac{2119}{72n^8}
+O(n^{-9}).
\]

Consequently,

\[
\chi_n=\frac{16}{45n^5}-\frac{8}{3n^6}
+\frac{2080}{189n^7}-\frac{284}{9n^8}+O(n^{-9}),
\]

so

\[
\boxed{\lim_{n\to\infty}n^5\chi_n=\frac{16}{45}.}
\]

Using the shift expansion gives

\[
\boxed{\chi_n-\chi_{n+2}
=\frac{32}{9n^6}+O(n^{-7}).}
\]

## Coefficient check from the paper

The verification script transcribes the coefficients \(C_2,\ldots,C_6\)
from the expansion of \(\chi_n-\chi_{n+2}\) printed on page 128 and
substitutes the proposed parameters. The expected values are

\[
C_2=C_3=C_4=C_5=0,\qquad C_6=\frac{32}{9}.
\]

Run:

```bash
python verify_lemma_4_1.py
```

The script prints the exact symbolic coefficient checks and high-precision
numerical checks of the two leading asymptotic constants.

## Scope and caveat

The coefficient substitution and numerical limits corroborate the
asymptotic rate stated in Lemma 4.1. They do not establish a pointwise
inequality for every positive integer \(n\), nor do they independently
prove a global optimality statement beyond the cancellation calculation
in the paper.

## Figure

`lemma_4_1_asymptotic.png` plots the leading terms
\(16/(45n^5)\) and \(32/(9n^6)\) on logarithmic axes. It is an asymptotic
illustration, not a plot of the exact error sequence.

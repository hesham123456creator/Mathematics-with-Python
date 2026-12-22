# Nantomah (2019) — Theorem 2.2

## Overview

This folder contains our study of Theorem 2.2 from Nantomah (2019), *New Inequalities for Nielsen’s Beta Function*.

Our objective is to establish the theorem through independent analytical arguments, followed by high-precision numerical verification and graphical illustrations.

## Theorem 2.2 — Main Inequality

For \(s\geq 1\) and \(0<x<1\),

\[
\boxed{
\frac{s(1-\ln 2)^s}{1-s\beta(s)}
\leq
\frac{\beta(x+1)^s}{\beta(sx+1)}
\leq
(\ln 2)^{s-1}.
}
\]

Equality holds throughout when \(s=1\).

For \(s>1\), both inequalities are strict for \(0<x<1\).

## Analytical Approach

Define

\[
q(t)=\frac{\beta'(t)}{\beta(t)},
\qquad t>0.
\]

Using the integral representation

\[
\beta(t)=
\int_0^\infty
\frac{e^{-tu}}{1+e^{-u}}\,du,
\]

we obtain

\[
q'(t)=
\frac{\beta(t)\beta''(t)-\beta'(t)^2}
{\beta(t)^2}.
\]

The strict Cauchy–Schwarz inequality establishes

\[
\boxed{q'(t)>0,\qquad t>0.}
\]

Thus, \(q\) is strictly increasing.

Next, define

\[
\alpha(x)=
\frac{\beta(x+1)^s}{\beta(sx+1)}.
\]

Logarithmic differentiation gives

\[
\frac{\alpha'(x)}{\alpha(x)}
=
s\left[q(x+1)-q(sx+1)\right].
\]

For \(s>1\) and \(0<x<1\), the strict monotonicity of \(q\) implies

\[
\alpha'(x)<0.
\]

Therefore, \(\alpha\) is strictly decreasing.

## Endpoint Limits

At the left endpoint,

\[
\lim_{x\to0^+}\alpha(x)
=(\ln 2)^{s-1}.
\]

At the right endpoint, using the recurrence relation

\[
\beta(t+1)=\frac1t-\beta(t),
\]

we obtain

\[
\lim_{x\to1^-}\alpha(x)
=
\frac{s(1-\ln 2)^s}{1-s\beta(s)}.
\]

These endpoint limits establish the two bounds in Theorem 2.2.

## Current Mathematical Status

- Strict log-convexity of \(\beta(t)\): analytically established.
- Strict monotonicity of \(q(t)=\beta'(t)/\beta(t)\): analytically established.
- Strict decreasing behaviour of \(\alpha(x)\) for \(s>1\): analytically established.
- Endpoint limits: established.
- Main inequality: analytically established.
- Equality case \(s=1\): verified.




## Reference

Nantomah, K. (2019). New Inequalities for Nielsen’s Beta Function. *Communications in Mathematics and Applications*, **10**(4), 773–781.

- DOI: https://doi.org/10.26713/cma.v10i4.1233
- Publisher: RGN Publications.
- Original article: https://www.journals.rgnpublications.com/index.php/cma/article/view/1233
- PDF: https://www.rgnpublications.com/journals/index.php/cma/article/download/1233/992/4762

**Source attribution:** The main inequality is taken from Theorem 2.2 of the original article, page 775. The analytical derivation documented here is our independent proof.

## Numerical Verification

The analytical proof was supplemented by high-precision numerical
verification using `mpmath`.

### Verification settings

- Working precision: 60 decimal digits.
- Number of test points: 1000.
- Test interval: [0.001, 0.999].
- Tested parameter values:
  s = 1, 1.25, 1.5, 2, 3, 5, 10.

### Results

- Basic beta-function checks: PASS.
- Equality case s = 1: PASS.
- Both strict inequalities for all tested s > 1: PASS.
- Overall numerical verification: PASS.

The smallest observed lower-bound margin was approximately
7.55547e-7, occurring for s = 10.

The smallest observed upper-bound margin was approximately
1.69893e-7, occurring for s = 1.25.

These numerical tests are supplementary and do not replace
the analytical proof.

### Graphical Illustration

The file `theorem_2_2_auxiliary_function.png` displays the
auxiliary function

\[
\alpha(x)=\frac{\beta(x+1)^s}{\beta(sx+1)}
\]

for s = 1.5, 2, and 3, together with the corresponding
endpoint bounds.

The graph illustrates the strict decrease of the auxiliary
function and its position between the two endpoint limits.

## Files

- `README.md`: Project overview and theorem summary.
- `proof_theorem_2_2.md`: Complete analytical proof.
- `verify_theorem_2_2.py`: High-precision numerical verification.
- `theorem_2_2_auxiliary_function.png`: Graphical illustration.

## Mathematical Status

**Theorem 2.2 is analytically proved.**

The numerical verification and graphical illustration
are also completed successfully.

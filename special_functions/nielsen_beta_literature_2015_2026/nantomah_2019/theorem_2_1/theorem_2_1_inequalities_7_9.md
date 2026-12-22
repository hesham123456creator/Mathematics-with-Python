# Nantomah (2019) — Theorem 2.1: inequalities (7)–(9)

**Reference:** K. Nantomah, “New Inequalities for Nielsen’s Beta Function,”
*Communications in Mathematics and Applications* **10**(4) (2019), 773–781.

This folder records the investigation of inequalities (7), (8), and (9).
Inequality (6) is intentionally excluded from this result file because its
printed statement was found to fail a direct test (for example, at x = 1/2).
It should be documented separately as a possible typographical error, pending
comparison with the original typeset source and proof.

## Definition and integral representation

For x > 0, Nielsen’s beta function is

\[
\beta(x)=\frac12\left[
\psi\left(\frac{x+1}{2}\right)-\psi\left(\frac{x}{2}\right)
\right]
=\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

Differentiation under the integral sign gives

\[
\beta'(x)=-\int_0^\infty\frac{t e^{-xt}}{1+e^{-t}}\,dt,
\qquad
\beta''(x)=\int_0^\infty\frac{t^2 e^{-xt}}{1+e^{-t}}\,dt.
\]

## Inequality (7)

For t > 0, 1/2 < 1/(1+e^{-t}) < 1. Multiplying by e^{-xt} and
integrating yields

\[
\boxed{\frac{1}{2x}<\beta(x)<\frac{1}{x}},\qquad x>0.
\]

## Inequality (8)

Using the same kernel bounds, now multiplied by t e^{-xt}, gives

\[
\frac{1}{2x^2}<-\beta'(x)<\frac{1}{x^2},
\]

or equivalently

\[
\boxed{-\frac{1}{x^2}<\beta'(x)<-\frac{1}{2x^2}},\qquad x>0.
\]

## Inequality (9)

Define

\[
F(x)=\beta'(x+1)e^{\beta(x+1)}.
\]

Then

\[
F'(x)=e^{\beta(x+1)}
\left(\beta''(x+1)+(\beta'(x+1))^2\right)>0,
\]

because the integral representation gives beta''(y) > 0 for y > 0.
Thus F is strictly increasing.

The standard values

\[
\beta(1)=\ln 2,\qquad \beta'(1)=-\frac{\pi^2}{12}
\]

give

\[
\lim_{x\to0^+}F(x)=-\frac{\pi^2}{6}.
\]

Also, the integral representation (or the bounds above) implies
beta(y) -> 0 and beta'(y) -> 0 as y -> infinity, so
lim_{x->infinity} F(x)=0. Strict monotonicity therefore yields

\[
\boxed{-\frac{\pi^2}{6}
<\beta'(x+1)e^{\beta(x+1)}<0},\qquad x>0.
\]

## Verification record

The companion Python script uses mpmath at 60 decimal digits and checks
the six positive margins corresponding to (7)–(9) at 2,000 logarithmically
spaced points in [10^-8, 10^8]. It also generates a plot for inequality (9).

**Important:** finite-grid numerical checks are diagnostic evidence, not
rigorous interval-arithmetic certificates. The proofs above are analytical.

## Status

- (7): analytically proved.
- (8): analytically proved.
- (9): analytically proved.
- (6): excluded from this file; printed statement needs source-level review.

# Theorem 2.14 — Nantomah (2019)

## Overview

This project presents the analytical proof, numerical verification,
and graphical illustration of Theorem 2.14 from K. Nantomah (2019),
"New Inequalities for Nielsen's Beta Function."

## Theorem statement

For every \(x>0\),

\[
\exp(\beta(x+1))
\leq
\frac{\Gamma(x/2)\Gamma(x/2+1)}
{\Gamma^2(x/2+1/2)}
\leq
\exp(\beta(x)).
\]

We establish the stronger strict inequalities

\[
\boxed{
\exp(\beta(x+1))
<
\frac{\Gamma(x/2)\Gamma(x/2+1)}
{\Gamma^2(x/2+1/2)}
<
\exp(\beta(x)),\qquad x>0.
}
\]

## Analytical proof

The proof uses the integral representation

\[
\beta(x)=\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt,
\]

which implies

\[
\beta'(x)=-
\int_0^\infty
\frac{te^{-xt}}{1+e^{-t}}\,dt<0.
\]

Thus, the Nielsen beta function is strictly decreasing.

Applying the mean value theorem to

\[
f(x)=\ln\Gamma(x/2+1/2)-\ln\Gamma(x/2)
\]

gives an intermediate point \(c\in(x,x+1)\) such that

\[
\ln\left(
\frac{\Gamma(x/2)\Gamma(x/2+1)}
{\Gamma^2(x/2+1/2)}
\right)=\beta(c).
\]

Strict monotonicity yields

\[
\beta(x+1)<\beta(c)<\beta(x).
\]

Exponentiation completes the proof.

See [`proof_theorem_2_14.md`](proof_theorem_2_14.md)
for the complete derivation.

## Numerical verification

The script `verify_theorem_2_14.py` uses mpmath with 80 decimal
digits of precision.

| Parameter | Result |
|---|---:|
| Precision | 80 decimal digits |
| Test points | 1000 |
| Interval | [1e-8, 1e8] |
| Lower inequality | PASS |
| Upper inequality | PASS |
| Minimum lower margin | 2.49999999166667e-17 |
| Minimum upper margin | 2.50000000833333e-17 |

**Numerical result: PASS.**

The numerical verification supports the analytical proof and does
not replace it.

## Graphical illustrations

### Gamma ratio and bounds

![Theorem 2.14 bounds](theorem_2_14_bounds.png)

### Strict inequality margins

![Theorem 2.14 margins](theorem_2_14_margins.png)

The figures illustrate the ordering of the three functions and
the positivity of both strict inequality margins.

## Files

- `proof_theorem_2_14.md` — complete analytical proof.
- `verify_theorem_2_14.py` — high-precision numerical verification.
- `plot_theorem_2_14.py` — graph generation script.
- `theorem_2_14_bounds.png` — Gamma ratio and bounds.
- `theorem_2_14_margins.png` — strict inequality margins.
- `README.md` — project overview and results.

## Reference

K. Nantomah (2019), "New Inequalities for Nielsen's Beta Function,"
*Communications in Mathematics and Applications*, 10(4), 773–781.

DOI: https://doi.org/10.26713/cma.v10i4.1233

# Theorem 2.18 — Nantomah (2019)

## 1. Original inequality

For every \(x>0\), Nantomah [2019, Theorem 2.18, inequality (23)] states

\[
\frac{e^{x\beta(x+1)}}{\sqrt{\pi}}
\leq
\frac{\Gamma(x/2+1)}{\Gamma(x/2+1/2)}
\leq
\frac{2^x}{\sqrt{\pi}}.
\]

Here \(\beta\) denotes Nielsen's beta function.

## 2. Analytical result

We establish the stronger strict inequalities

\[
\boxed{
\frac{e^{x\beta(x+1)}}{\sqrt{\pi}}
<
\frac{\Gamma(x/2+1)}{\Gamma(x/2+1/2)}
<
\frac{2^x}{\sqrt{\pi}},
\qquad x>0.
}
\]

The proof uses the integral representation of Nielsen's beta function to
establish its strict decrease and the identity

\[
F'(x)=\beta(x+1),
\]

where

\[
F(x)=\ln\Gamma(x/2+1)-\ln\Gamma(x/2+1/2).
\]

The mean value theorem, together with \(\beta(1)=\ln 2\), gives both
strict inequalities.

See [proof_theorem_2_18.md](proof_theorem_2_18.md) for the complete proof.

## 3. Numerical verification

The verification script uses mpmath with 80 decimal digits of precision.

- Test interval: \([10^{-8},10^8]\).
- Number of logarithmically spaced test points: 1000.
- Both inequalities are checked through their logarithmic margins.

### Results

| Quantity | Minimum value | Location |
|---|---:|---:|
| Lower logarithmic margin | \(4.1123351070\times10^{-17}\) | \(10^{-8}\) |
| Upper logarithmic margin | \(4.1123351371\times10^{-17}\) | \(10^{-8}\) |

**Numerical result: PASS.**

Both strict inequalities hold at all tested points.

The numerical verification supports the analytical proof but does not
replace it.

## 4. Graphical illustrations

### Bounds comparison

![Theorem 2.18 bounds comparison](theorem_2_18_bounds.png)

### Strict logarithmic margins

![Theorem 2.18 strict margins](theorem_2_18_margins.png)

## 5. Files

- `proof_theorem_2_18.md` — complete analytical proof.
- `verify_theorem_2_18.py` — high-precision numerical verification.
- `plot_theorem_2_18.py` — generation of the two figures.
- `theorem_2_18_bounds.png` — comparison of the three bounds.
- `theorem_2_18_margins.png` — positive logarithmic margins.

## 6. Reference

K. Nantomah, "New Inequalities for Nielsen's Beta Function,"
*Communications in Mathematics and Applications*, 10(4) (2019),
773–781, Theorem 2.18, inequality (23), p. 779.

DOI: https://doi.org/10.26713/cma.v10i4.1233

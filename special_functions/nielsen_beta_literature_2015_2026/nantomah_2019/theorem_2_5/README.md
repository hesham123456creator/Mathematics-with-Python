# Nantomah (2019) — Theorem 2.5

## Reference

K. Nantomah (2019), "New Inequalities for Nielsen's Beta Function",
*Communications in Mathematics and Applications*, 10(4), 773–781.

DOI: https://doi.org/10.26713/cma.v10i4.1233

## Theorem 2.5

For \(x>0\),

\[
\boxed{
1+\frac1x-e^{1/(x+1)}
<
\beta(x)
<
e-\ln2+\frac1x-e^{1/(x+1)}.
}
\tag{13}
\]

Here \(\beta\) denotes Nielsen's beta function.

## Analytical proof

Define

\[
F(x)=e^{1/(x+1)}-\beta(x+1).
\]

Using the integral representation

\[
\beta(x)=\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt,
\]

we obtain

\[
F'(x)=-
\int_0^\infty
\left(
e^{1/(x+1)}-\frac1{1+e^{-t}}
\right)t e^{-(x+1)t}\,dt<0.
\]

Thus \(F\) is strictly decreasing.

Its endpoint limits are

\[
\lim_{x\to0^+}F(x)=e-\ln2,
\qquad
\lim_{x\to\infty}F(x)=1.
\]

Consequently,

\[
1<F(x)<e-\ln2.
\]

The recurrence relation

\[
\beta(x+1)=\frac1x-\beta(x)
\]

gives

\[
\beta(x)=F(x)+\frac1x-e^{1/(x+1)}.
\]

Substitution yields the two strict inequalities of Theorem 2.5.

The complete derivation is provided in `proof_theorem_2_5.md`.

## Numerical verification

The verification script uses mpmath with 80 decimal digits of precision
and 1,000 logarithmically spaced points on \([10^{-8},10^8]\).

**Result: PASS**

- Minimum lower margin:
  \(4.999999975\times10^{-9}\).
- Minimum upper margin:
  \(1.89581476327613\times10^{-8}\).

The numerical verification supports the theorem but does not replace
the analytical proof.

## Graph

The following graph compares Nielsen's beta function with the two
bounds on \([10^{-2},10^2]\), using logarithmic axes.

![Theorem 2.5 bounds](theorem_2_5_bounds.png)

## Files

- `README.md` — project overview and results.
- `proof_theorem_2_5.md` — analytical proof.
- `verify_theorem_2_5.py` — high-precision numerical verification.
- `plot_theorem_2_5.py` — graph-generation script.
- `theorem_2_5_bounds.png` — generated graph.

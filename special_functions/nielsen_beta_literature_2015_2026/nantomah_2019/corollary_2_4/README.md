# Nantomah (2019) — Corollary 2.4

## Reference

K. Nantomah (2019), "New Inequalities for Nielsen's Beta Function",
*Communications in Mathematics and Applications*, 10(4), 773–781.

DOI: https://doi.org/10.26713/cma.v10i4.1233

## Corollary 2.4

For every \(x>0\),

\[
\boxed{
\frac{1}{4(x+1)^2}+\frac{1}{2x}
<
\beta(x)
<
\frac{1}{2x}+\frac{1}{2x^2}.
}
\]

Here \(\beta\) denotes Nielsen's beta function.

## Mathematical status and derivation

This corollary is a direct consequence of Theorem 2.3, not an
independent result.

Theorem 2.3 with \(r=0\) and \(s=1\) gives

\[
\frac{1}{2(x+1)^2}
<
\beta(x)-\beta(x+1)
<
\frac{1}{x^2}.
\]

Using the recurrence relation

\[
\beta(x+1)=\frac{1}{x}-\beta(x),
\]

we obtain

\[
\beta(x)-\beta(x+1)=2\beta(x)-\frac{1}{x}.
\]

Substitution and rearrangement yield

\[
\frac{1}{4(x+1)^2}+\frac{1}{2x}
<
\beta(x)
<
\frac{1}{2x}+\frac{1}{2x^2}.
\]

Both inequalities are strict because the inequalities in Theorem 2.3
are strict.

## Numerical verification

The independent verification script uses mpmath with 80 decimal digits
of precision and 1,000 logarithmically spaced test points on
\([10^{-8},10^8]\).

Result: **PASS**

- Minimum lower margin:
  \(4.9999999125\times10^{-25}\).
- Minimum upper margin:
  \(2.5\times10^{-17}\).

These numerical tests support the result but do not replace the
analytical proof.

## Graph

The graph compares Nielsen's beta function with the two bounds on
\([10^{-2},10^2]\), using logarithmic axes.

![Corollary 2.4 bounds](corollary_2_4_bounds.png)

## Files

- `proof_corollary_2_4.md` — analytical derivation.
- `verify_corollary_2_4.py` — high-precision numerical verification.
- `plot_corollary_2_4.py` — graph-generation script.
- `corollary_2_4_bounds.png` — generated graph.
- `README.md` — project overview and results.

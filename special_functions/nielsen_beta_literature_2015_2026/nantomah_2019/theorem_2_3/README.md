# Nantomah (2019) — Theorem 2.3

## Source

K. Nantomah, "New Inequalities for Nielsen's Beta Function,"
Communications in Mathematics and Applications, 10(4) (2019), 773–781.

- DOI: https://doi.org/10.26713/cma.v10i4.1233
- Original result: Theorem 2.3, inequality (11), page 775.

## Theorem statement

For \(x>0\) and \(0\le r<s\),
\[
\boxed{
\frac{s-r}{2(x+s)^2}
<
\beta(x+r)-\beta(x+s)
<
\frac{s-r}{(x+r)^2}.
}
\]

## Mathematical proof

The independent analytical proof is provided in
`proof_theorem_2_3.md`.

It uses:

1. The derivative bounds in Theorem 2.1, inequality (8).
2. The integral representation of Nielsen's beta function.
3. Strict positivity of \(\beta''(t)\), which establishes that
   \(\beta'(t)\) is strictly increasing.
4. The mean value theorem.

The result is proved for the complete domain \(x>0\), \(0\le r<s\).

## Numerical verification

Script: `verify_theorem_2_3.py`

- Precision: 80 decimal digits.
- Number of logarithmically spaced x-values: 300.
- Number of parameter pairs: 13.
- Total test cases: 3,900.
- Tested x-range: \([10^{-8},10^8]\).

Result: **PASS**

Minimum lower margin:
\[
5.4999999915\times10^{-26}.
\]

Minimum upper margin:
\[
4.999999955\times10^{-18}.
\]

These numerical tests support the analytical result but do not replace
the proof.

## Graphical illustration

`theorem_2_3_bounds.png` plots the two bounds and the actual difference
for \(r=0\), \(s=1\), over \(10^{-2}\le x\le10^2\).

The graph uses logarithmic scales on both axes.

The plotting script is `plot_theorem_2_3.py`.

## Files

- `README.md`
- `proof_theorem_2_3.md`
- `verify_theorem_2_3.py`
- `plot_theorem_2_3.py`
- `theorem_2_3_bounds.png`

## Status

- [x] Original theorem statement checked against the paper.
- [x] Independent analytical proof completed.
- [x] High-precision numerical verification passed.
- [x] Graph generated and inspected.

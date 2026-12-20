# Lemma 2.1 — Bernoulli-number identities

**Source:** M. Mahmoud, A. Talat, H. Moustafa, and R. P. Agarwal, “Completely monotonic functions involving Bateman’s G-function,” *Journal of Computational Analysis and Applications*, 29(5) (2021), 970–986, Lemma 2.1, equations (12)–(18).

## Statement

For every positive integer \(s\geq 1\),

\[
B_{2s}=\frac{1}{2(2^{2s}-1)}\left[1-\frac{1}{2s+1}
\sum_{k=1}^{s-1}2(2^{2k}-1)\binom{2s+1}{2k}B_{2k}\right].
\tag{12}
\]

and

\[
B_{2s}=\frac{1}{2(2^{2s}-1)}\left[s-
\sum_{k=1}^{s-1}(2^{2k}-1)\binom{2s}{2k}B_{2k}\right].
\tag{13}
\]

Here \(B_n\) denotes the Bernoulli numbers with the convention \(B_1=-1/2\).

## Proof (following the paper)

The paper starts from

\[
B_m=\frac{1}{2(1-2^m)}\sum_{j=0}^{m-1}2^j\binom mj B_j,
\qquad m\in\mathbb N.
\tag{14}
\]

Using \(B_0=1\), \(B_1=-1/2\), and \(B_{2r+1}=0\) for \(r\geq1\), the paper obtains

\[
\sum_{k=1}^{s}2^{2k}\binom{2s+1}{2k}B_{2k}=2s,
\qquad s\geq1,
\tag{15}
\]

and

\[
\sum_{k=1}^{s-1}2^{2k}\binom{2s}{2k}B_{2k}
=(2s-1)+2(1-2^{2s})B_{2s},
\qquad s\geq2.
\tag{16}
\]

The classical Bernoulli identities used in the paper are

\[
\sum_{k=1}^{s}\binom{2s+1}{2k}B_{2k}=s-\frac12,
\qquad s\geq1,
\tag{17}
\]

and

\[
\sum_{k=1}^{s-1}\binom{2s}{2k}B_{2k}=s-1,
\qquad s\geq2.
\tag{18}
\]

Subtracting twice (17) from (15) gives

\[
\sum_{k=1}^{s}2(2^{2k}-1)\binom{2s+1}{2k}B_{2k}=1.
\]

Separating the \(k=s\) term and solving for \(B_{2s}\) yields (12).

Similarly, subtracting (18) from (16) gives

\[
\sum_{k=1}^{s-1}(2^{2k}-1)\binom{2s}{2k}B_{2k}
=s-2(2^{2s}-1)B_{2s},
\]

which, after rearrangement, yields (13). The displayed algebra establishes the identities for the stated integer ranges; in particular (13) is also valid at \(s=1\), where its sum is empty and both sides equal \(B_2=1/6\).

## Exact Python verification

The companion script `verify_lemma_2_1.py` uses SymPy exact rational arithmetic. It evaluates both right-hand sides and compares them with `sympy.bernoulli(2*s)` for every integer \(s=1,\ldots,20\).

Recorded result:

- Identity (12): PASS for \(s=1,\ldots,20\).
- Identity (13): PASS for \(s=1,\ldots,20\).
- Maximum exact residual for each identity: \(0\).

This finite computational check corroborates the algebra; it is not a substitute for the proof, which covers the full stated range.

## Figures

- `bernoulli_growth.png`: logarithmic growth of the magnitudes of the even Bernoulli numbers, with positive and negative terms distinguished.
- `lemma_2_1_exact_residuals.png`: exact residuals for both identities; all plotted residuals are zero.

## Reproduction

```bash
python verify_lemma_2_1.py
```

Dependencies: `sympy`, `numpy`, and `matplotlib`.

# Nantomah (2019) — Theorem 2.1

## Overview

This folder contains our study and verification of inequalities (7)–(9) stated in Theorem 2.1 of Nantomah (2019), *New Inequalities for Nielsen’s Beta Function*.

The objective is to provide independent analytical proofs, numerical verification, and graphical illustrations of the inequalities.

## Results

### Inequality (7)

For \(x>0\),

\[
\frac{1}{2x}<\beta(x)<\frac{1}{x}.
\]

**Status:** Analytically proved.

### Inequality (8)

For \(x>0\),

\[
-\frac{1}{x^2}<\beta'(x)<-\frac{1}{2x^2}.
\]

**Status:** Analytically proved.

### Inequality (9)

For \(x>0\),

\[
-\frac{\pi^2}{6}
<
\beta'(x+1)e^{\beta(x+1)}.
\]

Our analysis also establishes the additional upper bound

\[
\beta'(x+1)e^{\beta(x+1)}<0.
\]

**Status:** Analytically proved, including the additional upper bound.

### Inequality (6): Excluded pending source review

The printed inequality (6) is

\[
\frac{1}{x}-1<\beta(x+1)<\frac{1}{x}-\ln 2,
\qquad 0<x<1.
\]

A counterexample at \(x=\frac12\) shows that the printed lower bound is not valid:

\[
\beta\left(\frac32\right)
\approx 0.4292036732
<1.
\]

Therefore, inequality (6) is excluded from the verified results pending further examination of the original source.

## Analytical Methods

The proofs of inequalities (7) and (8) use the integral representation

\[
\beta(x)=
\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt,
\qquad x>0.
\]

The proof of inequality (9) uses differentiation, positivity of the second derivative, and the limiting values of the function

\[
F(x)=\beta'(x+1)e^{\beta(x+1)}.
\]

## Numerical Verification

The Python verification uses `mpmath` with 60 decimal digits of precision and 2000 logarithmically distributed test points over

\[
[10^{-8},10^8].
\]

The numerical tests support the analytical results. They are supplementary checks and are not substitutes for the proofs.

## Files

- `theorem_2_1_inequalities_7_9.md` — analytical proofs and mathematical discussion.
- `verify_theorem_2_1_inequalities_7_9.py` — numerical verification script.
- `theorem_2_1_inequality_9.png` — graphical illustration of inequality (9).

## Reference

Nantomah, K. (2019). New Inequalities for Nielsen’s Beta Function. *Communications in Mathematics and Applications*, **10**(4), 773–781.

- DOI: https://doi.org/10.26713/cma.v10i4.1233
- Publisher: RGN Publications.
- Original article: https://www.journals.rgnpublications.com/index.php/cma/article/view/1233
- PDF: https://www.rgnpublications.com/journals/index.php/cma/article/download/1233/992/4762

**Source attribution:** Inequalities (6)–(9) are stated in Theorem 2.1, pp. 774–775. The analytical proofs and numerical verification documented in this repository are our independent work.

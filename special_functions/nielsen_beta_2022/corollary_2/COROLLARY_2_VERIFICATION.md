# Corollary 2 — Mathematical and Numerical Verification

## 1. Source

Mahmoud, M. and Almuashi, H. (2022).

"An Approximation Formula for Nielsen's Beta Function Involving the Trigamma Function."

*Mathematics*, 10, 4729.

https://doi.org/10.3390/math10244729

Corollary 2, equation (15).

## 2. Statement of Corollary 2

For every \(s>0\),

\[
\boxed{
\beta(s)<
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s).
}
\]

Here, \(\beta(s)\) denotes Nielsen's beta function and
\(\psi'(s)\) denotes the trigamma function.

## 3. Analytical Proof

Define

\[
F(s)=
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s).
\]

By Theorem 2 of Mahmoud and Almuashi (2022), \(F\) is strictly
completely monotonic on \((0,\infty)\).

In particular, taking \(n=0\) in the definition of strict
complete monotonicity gives

\[
F(s)>0,\qquad s>0.
\]

Therefore,

\[
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s)>0.
\]

Dividing by \(2\) and rearranging, we obtain

\[
\boxed{
\beta(s)<
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s),\qquad s>0.
}
\]

This proves Corollary 2.

## 4. Approximation Gap

Define the difference between the upper bound and
Nielsen's beta function by

\[
D(s)=
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s)-\beta(s).
\]

From the definitions of \(F(s)\) and \(D(s)\), we obtain
the exact identity

\[
\boxed{F(s)=2D(s).}
\]

Consequently,

\[
D(s)>0,\qquad s>0.
\]

Thus, the approximation gap is strictly positive throughout
the positive real axis.

## 5. Numerical Evaluation

Nielsen's beta function was evaluated using its integral
representation

\[
\beta(s)=
\int_0^\infty
\frac{e^{-st}}{1+e^{-t}}\,dt,
\qquad s>0.
\]

An independent evaluation was performed using

\[
\beta(s)=
\frac12\left[
\psi\left(\frac{s+1}{2}\right)
-\psi\left(\frac{s}{2}\right)
\right].
\]

The numerical calculations used mpmath with 80 decimal
digits of working precision.

### Numerical positivity checks

| \(s\) | Computed \(D(s)\) | Status |
|---:|---:|:---:|
| 0.05 | 21.393362762038889 | PASS |
| 0.1 | 5.11074088760810566 | PASS |
| 0.25 | 0.695348235291562385 | PASS |
| 0.5 | 0.128469239599430393 | PASS |
| 1 | 0.0177191193492748057 | PASS |
| 2 | 0.00163252808821304356 | PASS |
| 5 | 0.000037495417650874056 | PASS |
| 10 | 0.00000155585229774346448 | PASS |
| 20 | 0.0000000558393964264267019 | PASS |
| 50 | 0.000000000619869496599915543 | PASS |
| 100 | 0.0000000000198895602122376246 | PASS |

All eleven tested points satisfy \(D(s)>0\).

### Independent representation check

The integral and digamma representations of Nielsen's beta
function were compared at each test point.

All comparisons satisfied the numerical tolerance

\[
|\beta_{\mathrm{integral}}(s)
-\beta_{\mathrm{digamma}}(s)|<10^{-70}.
\]

## 6. Verification of the Identity \(F(s)=2D(s)\)

The two expressions were independently evaluated at

\[
s=0.5,\quad 1,\quad 2,\quad 5,\quad 10.
\]

The computed residuals were:

| \(s\) | \(|F(s)-2D(s)|\) |
|---:|---:|
| 0.5 | 0 |
| 1 | 0 |
| 2 | 0 |
| 5 | 0 |
| 10 | 0 |

The numerical identity check passed at all five points.

## 7. Graphical Verification

The accompanying Python program generates

`corollary_2_gap_positive.png`.

The graph illustrates the positivity of \(D(s)\) over the
selected plotting interval.

The graph is a numerical illustration and does not establish
positivity for all \(s>0\). The analytical proof in Section 3
establishes the result on the entire positive real axis.

## 8. Reproducibility

The numerical verification program is

`verify_corollary_2.py`.

Run it from the repository root:

```bash
python special_functions/nielsen_beta_2022/corollary_2/verify_corollary_2.py

```

## 9. Final Verification Status

**Analytical proof:** PASS.

**Numerical positivity checks:** PASS (11 test points).

**Independent beta-function representation checks:** PASS.

**Identity \(F(s)=2D(s)\):** PASS (5 test points).

**Graph generation:** PASS.

**Overall conclusion:**

Corollary 2 follows analytically from Theorem 2. The
high-precision numerical calculations provide independent
consistency checks of the inequality and its approximation
gap.

The numerical tests support the analytical result but are
not a substitute for its proof.

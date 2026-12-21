# Nielsen Beta Function — Corollary 2 (2022)

## Objective

Document and verify Corollary 2 of Mahmoud and Almuashi (2022).

## Corollary 2

For every \(s>0\),

\[
\boxed{
\beta(s)<
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s).
}
\]

Here, \(\beta(s)\) denotes Nielsen's beta function and
\(\psi'(s)\) is the trigamma function.

## Analytical Proof

Define

\[
F(s)=
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s).
\]

Theorem 2 establishes that \(F\) is strictly completely
monotonic on \((0,\infty)\). In particular,

\[
F(s)>0,\qquad s>0.
\]

Dividing this inequality by \(2\) and rearranging gives

\[
\beta(s)<
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s).
\]

This proves Corollary 2.

## Verification

The accompanying verification program will independently
evaluate the difference between the right-hand side and
\(\beta(s)\) at selected positive values of \(s\), using
high-precision arithmetic.

Numerical verification supports the inequality but does
not replace the analytical proof above.

## Related Work

Theorem 2 and its complete verification are documented in:

`../theorem_2/THEOREM_2_VERIFICATION.md`

The original paper is stored in:

`../theorem_2/references/Mahmoud_Almuashi_2022.pdf`

## Reference

Mahmoud, M. and Almuashi, H. (2022).

An Approximation Formula for Nielsen's Beta Function
Involving the Trigamma Function.

*Mathematics*, 10, 4729.

https://doi.org/10.3390/math10244729

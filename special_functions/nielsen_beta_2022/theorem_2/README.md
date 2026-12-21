# Nielsen Beta Function — Theorem 2 (2022)

## Objective

Verify Theorem 2 of Mahmoud and Almuashi (2022), establishing strict complete monotonicity of

\[
F(s)=
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s),\qquad s>0.
\]

## Main Result

The paper provides the Laplace representation

\[
F(s)=\int_0^\infty e^{-st}K_2(t)\,dt,
\]

where the kernel is strictly positive for every \(t>0\).

The positivity is established analytically by proving that all Taylor coefficients of the auxiliary function \(f(t)\) are strictly positive.

Consequently,

\[
(-1)^nF^{(n)}(s)>0
\]

for every integer \(n\geq0\) and every \(s>0\).

## Files

- `verify_theorem_2_kernel.py` — symbolic and numerical verification.
- `THEOREM_2_VERIFICATION.md` — detailed mathematical proof.
- `theorem_2_f_positive.png` — auxiliary function positivity plot.
- `theorem_2_kernel_positive.png` — Laplace kernel positivity plot.
- `references/` — original research paper.

## Run Verification

From the repository root:

```bash
python special_functions/nielsen_beta_2022/theorem_2/verify_theorem_2_kernel.py

```

## Reference

Mahmoud, M. and Almuashi, H. (2022).

An Approximation Formula for Nielsen's Beta Function Involving the Trigamma Function.

*Mathematics*, 10, 4729.

https://doi.org/10.3390/math10244729

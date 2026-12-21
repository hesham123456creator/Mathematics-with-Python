# Theorem 1 — Complete Monotonicity of an Auxiliary Function

## Overview

This directory contains our independent mathematical and computational
verification of Theorem 1 from the 2022 paper concerning Nielsen's
beta function.

The theorem establishes the complete monotonicity of

\[
H(s)=2\beta(s)
-\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
+\frac{49}{120s^5}+\psi'(s),
\qquad s>0.
\]

Our objective is to establish the stronger property

\[
(-1)^n H^{(n)}(s)>0,
\qquad s>0,\quad n=0,1,2,\ldots
\]

## Mathematical approach

The proof uses the Laplace integral representation

\[
H(s)=\int_0^\infty e^{-st}K(t)\,dt,
\]

where

\[
K(t)=
\frac{h(t)e^{-3t/2}}{8640(e^{2t}-1)}.
\]

The auxiliary function \(h(t)\) is

\[
\begin{aligned}
h(t)={}&-147e^{3t/2}t^4+147e^{7t/2}t^4\\
&+9600e^{3t/2}t+8640e^{5t/2}t\\
&-960e^{7t/2}t+16640e^{3t/2}\\
&-17280e^{5t/2}+640e^{7t/2}\\
&-640e^{2t}+640.
\end{aligned}
\]

The mathematical verification has the following main parts:

1. Exact Taylor expansion of \(h(t)\) near the origin.
2. Positivity of the coefficients in its infinite series.
3. Exact verification of the coefficient lower bound and induction inequality.
4. Endpoint analysis of the Laplace kernel.
5. Convergence of the Laplace integral.
6. Justification of differentiation under the integral sign.
7. Deduction of strict complete monotonicity.

The detailed derivations and verification results are documented in
`THEOREM_1_VERIFICATION.md`. In particular, that document contains the
exact induction argument, the coefficient comparison for every integer
degree in the infinite tail, and the exceptional check at degree 11.
The comparison for degrees at least 12 is established using exact
polynomial expansions and a strictly increasing ratio.


## Endpoint behavior

Near the origin,

\[
h(t)=153t^6+O(t^7),
\]

and

\[
K(t)=\frac{17}{1920}t^5+O(t^6).
\]

At infinity,

\[
h(t)\sim147e^{7t/2}t^4,
\]

and

\[
K(t)\sim\frac{49}{2880}t^4.
\]

These estimates establish the integrability required for the Laplace
representation and differentiation under the integral sign.

## Python verification

The main verification script is

`verify_theorem_1_kernel.py`

It uses:

- SymPy for exact symbolic expansions and limits.
- mpmath for high-precision numerical evaluation.
- NumPy for numerical plotting data.
- Matplotlib for generating the figures.

Run the script from the repository root:

```bash
python3 special_functions/nielsen_beta_2022/theorem_1/verify_theorem_1_kernel.py
```

The script checks:

- The exact Taylor coefficient of \(t^6\) in \(h(t)\).
- The exact Taylor coefficient of \(t^5\) in \(K(t)\).
- The asymptotic limit of \(h(t)/(e^{7t/2}t^4)\).
- The asymptotic limit of \(K(t)/t^4\).
- Positivity at eight high-precision test points.
- Generation of both positivity graphs.

## Generated figures

### 1. Positivity of the auxiliary function

`theorem_1_h_positive.png`

### 2. Positivity of the Laplace kernel

`theorem_1_kernel_positive.png`

Both figures use logarithmic vertical scales to display the large
variation in magnitude.

The figures illustrate the numerical behavior on the plotted interval.
They do not replace the analytical proof of positivity for all \(t>0\).

## Directory structure

```text
theorem_1/
│
├── README.md
├── THEOREM_1_VERIFICATION.md
├── verify_theorem_1_kernel.py
├── theorem_1_h_positive.png
├── theorem_1_kernel_positive.png
└── references/
    └── Mahmoud_Almuashi_2022.pdf
```

## Conclusion

The analytical argument establishes positivity of the Laplace kernel
and justifies differentiation of its Laplace transform at every order.

Consequently,

\[
\boxed{
(-1)^nH^{(n)}(s)>0
\quad\text{for all }s>0,\ n\geq0.
}
\]

Thus, \(H\) is strictly completely monotonic on \((0,\infty)\).

The source transcription and all algebraic identities should be
cross-checked against the original paper before the verification is
considered publication-ready.


## Reference

Mahmoud, M.; Almuashi, H. (2022). An Approximation Formula for Nielsen’s Beta Function Involving the Trigamma Function. *Mathematics*, 10, 4729. https://doi.org/10.3390/math10244729.

Theorem 1 is stated in equation (12) on page 3; its proof continues on page 4 of the original article. The source PDF is included in `references/`.


## Corollary 1 — Direct consequence of Theorem 1

The original paper states Corollary 1 immediately after Theorem 1
(page 4, equation (13)). It is a direct consequence and requires
no independent proof.

Since Theorem 1 establishes that \(H\) is completely monotonic,
we have \(H(s)\geq 0\) for \(s>0\). Moreover, our positivity proof
establishes \(K(t)>0\) for every \(t>0\). Consequently, its Laplace
representation gives \(H(s)>0\) for every \(s>0\).

Substituting the definition of \(H(s)\) and rearranging yields
the stronger strict inequality

\[
\boxed{
\beta(s)>
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac{49}{240s^5}
-\frac12\psi'(s),\qquad s>0.
}
\]

Thus, Corollary 1 follows directly from Theorem 1, with strict
inequality supplied by the positivity of the Laplace kernel.

# Nielsen Beta Function — Theorem 3 (2022)

## Objective

Independently verify Theorem 3 of Mahmoud and Almuashi (2022),
which establishes strict monotonicity and sharp bounds for
a scaled approximation remainder involving Nielsen's beta
function and the trigamma function.

## 1. Definition

Define

\[
F(s)=
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s).
\]

The function considered in Theorem 3 is

\[
\boxed{\sigma(s)=s^5F(s),\qquad s>0.}
\]

Here, \(\beta(s)\) is Nielsen's beta function and
\(\psi'(s)\) is the trigamma function.

## 2. Theorem 3 — Main Result

Theorem 3 states that \(\sigma(s)\) is strictly increasing
on \((0,\infty)\), with the sharp bounds

\[
\boxed{
0<\sigma(s)<\frac{49}{120},
\qquad s>0.
}
\]

The endpoint limits are

\[
\lim_{s\to0^+}\sigma(s)=0,
\qquad
\lim_{s\to\infty}\sigma(s)=\frac{49}{120}.
\]

## 3. Analytical Proof Strategy

The paper derives the Laplace integral representation

\[
\boxed{
\sigma'(s)=
s^4\int_0^\infty
\frac{e^{-st}m(t)}{27(e^{2t}-1)^2}
e^{-3t/2}\,dt.
}
\]

The auxiliary function is

\[
\begin{aligned}
m(t)={}&-27e^{5t/2}t^2
-54e^{7t/2}t^2
-27e^{9t/2}t^2\\
&+90e^{3t/2}t
+135e^{5t/2}t
-207e^{7t/2}t
-27e^{9t/2}t\\
&+9e^{11t/2}t
-6e^{2t}t
+3e^{4t}t+3t\\
&+208e^{3t/2}
-216e^{5t/2}
-200e^{7t/2}
+216e^{9t/2}\\
&-8e^{11t/2}
-16e^{2t}+8e^{4t}+8.
\end{aligned}
\]

The positivity argument uses:

1. Twenty strictly positive initial Taylor coefficients,
   corresponding to powers \(t^7,\ldots,t^{26}\).
2. A general coefficient formula \(V(r)\) for \(r\geq27\).
3. An algebraic lower bound for \(V(r)\).
4. An induction argument proving \(V(r)>0\) for all
   integers \(r\geq27\).

Thus all Taylor coefficients of \(m(t)\) are positive,
which establishes

\[
m(t)>0,\qquad t>0.
\]

Consequently,

\[
\sigma'(s)>0,\qquad s>0.
\]

## 4. Endpoint Analysis

The proof also uses the asymptotic expansions of the
trigamma function and Nielsen's beta function.

At the origin,

\[
\psi'(s)=
\frac{\pi^2}{6}+\frac{1}{s^2}
-2\zeta(3)s+\frac{\pi^4}{30}s^2+O(s^3),
\]

\[
\beta(s)=
-\ln 2+\frac1s+\frac{\pi^2}{12}s
-\frac34\zeta(3)s^2+O(s^3).
\]

At infinity,

\[
\psi'(s)=
\frac1s+\frac1{2s^2}+\frac1{6s^3}
-\frac1{30s^5}+O(s^{-7}),
\]

\[
\beta(s)=
\frac1{2s}+\frac1{4s^2}
-\frac1{8s^4}+O(s^{-6}).
\]

These expansions yield

\[
\lim_{s\to0^+}\sigma(s)=0,
\qquad
\lim_{s\to\infty}\sigma(s)=\frac{49}{120}.
\]

Together with strict monotonicity, they prove the sharp bounds.

## 5. Consequence — Improved Double Inequality

Theorem 3 yields

\[
\boxed{
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s)-\frac{49}{240s^5}
<
\beta(s)
<
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s),
\quad s>0.
}
\]

The upper bound is the result established in Corollary 2.
The lower bound is consistent with Corollary 1 of the paper.

## 6. Verification Plan

The independent verification will include:

- Exact symbolic derivation of \(m(t)\).
- Exact Taylor expansion through degree 26.
- Verification of all twenty positive initial coefficients.
- Exact verification of the general coefficient \(V(r)\).
- Verification of the algebraic inequalities used to prove
  \(V(r)>0\) for \(r\geq27\).
- Independent checks of the induction argument.
- High-precision numerical evaluation of \(m(t)\).
- Verification of the Laplace representation for \(\sigma'(s)\).
- High-precision checks of strict monotonicity.
- Verification of both endpoint limits.
- Generation of clear positivity and monotonicity graphs.

Numerical calculations and graphs will support, but not
replace, the analytical proof.

## 7. Planned Files

- `README.md` — project overview and theorem statement.
- `THEOREM_3_VERIFICATION.md` — complete mathematical proof
  and verification record.
- `verify_theorem_3.py` — symbolic and numerical verification.
- `theorem_3_m_positive.png` — positivity graph of \(m(t)\).
- `theorem_3_sigma_increasing.png` — graph of \(\sigma(s)\).
- `references/` — original research paper.

## 8. Reference

Mahmoud, M. and Almuashi, H. (2022).

An Approximation Formula for Nielsen's Beta Function
Involving the Trigamma Function.

*Mathematics*, 10, 4729.

https://doi.org/10.3390/math10244729

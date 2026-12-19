# Lemma 4.5 — Hegazy et al. (2019)

## 1. Overview

This folder contains the mathematical documentation and numerical verification of Lemma 4.5 from Hegazy et al. (2019), concerning lower and upper bounds for Bateman's \(G\)-function.

The function is defined by

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right),\qquad x>0,
\]

where \(\psi\) denotes the digamma function.

The lemma establishes a lower bound valid for every \(x>0\), and an upper bound valid for \(x>x_\delta\).

## 2. Statement of the inequalities

For every \(x>0\),

\[
\boxed{
\frac12\ln\left(
1+\frac{2x+3}{x^2+2x+\frac43}
\right)
+\frac{2}{x(x+1)}
<G(x).
}
\]

Furthermore, for \(x>x_\delta\),

\[
\boxed{
G(x)<
\frac12\ln\left(
1+\frac{2x+3}{x^2+2x+\frac{48}{e^4-16}}
\right)
+\frac{2}{x(x+1)}.
}
\]

The threshold is approximately

\[
\boxed{
x_\delta=
0.5758329297636185144892851220\ldots
}
\]

## 3. Auxiliary functions

Introduce the constants

\[
A=\frac43,\qquad
B=\frac{48}{e^4-16}.
\]

Define

\[
F(x)=G(x+2)-
\frac12\ln\left(
1+\frac{2x+3}{x^2+2x+A}
\right),
\]

and

\[
S(x)=G(x+2)-
\frac12\ln\left(
1+\frac{2x+3}{x^2+2x+B}
\right).
\]

The functional equation used in the proof is

\[
\boxed{
G(x)=G(x+2)+\frac{2}{x(x+1)}.
}
\]

Consequently, proving \(F(x)>0\) establishes the lower bound, while proving \(S(x)<0\) establishes the upper bound.

## 4. Lower-bound argument

The source gives the following derivative-shift identity:

\[
\begin{aligned}
F'(x+2)-F'(x)
={}&
\frac{32(5+2x)
(1057+1680x+1011x^2+270x^3+27x^4)}
{(x+2)^2(x+3)^2}\\
&\times
\frac{1}{
(4+6x+3x^2)
(13+12x+3x^2)
(28+18x+3x^2)
(49+24x+3x^2)
}.
\end{aligned}
\]

Every factor in the denominator and numerator is positive for \(x>0\). Hence,

\[
F'(x+2)-F'(x)>0.
\]

Using the limiting relation

\[
\lim_{x\to\infty}F'(x)=0,
\]

the shift inequality implies \(F'(x)<0\). Together with

\[
\lim_{x\to\infty}F(x)=0,
\]

this yields

\[
F(x)>0,\qquad x>0.
\]

The functional equation then gives the required strict lower bound.

## 5. Upper-bound argument

For the upper bound, the source provides a derivative-shift identity of the form

\[
S'(x+2)-S'(x)
=
\frac{-8(5+2x)W(x)}
{(e^4-16)^4(x+2)^2(x+3)^2
(x^2+2x+B)
\left(x^2+4x+\frac{3e^4}{e^4-16}\right)
D(x)},
\]

where

\[
D(x)=
\left((x+2)^2+2(x+2)+B\right)
\left((x+2)^2+4(x+2)+\frac{3e^4}{e^4-16}\right).
\]

The denominator is positive for \(x>0\). The sign is therefore determined by the polynomial \(W(x)\).

The polynomial \(W\) has degree six. The analysis of its derivatives and signs establishes a unique positive zero \(x_\delta\), numerically determined as

\[
x_\delta\approx0.5758329297636185144892851220.
\]

For \(x>x_\delta\), one has \(W(x)>0\), and therefore

\[
S'(x+2)-S'(x)<0.
\]

Using

\[
\lim_{x\to\infty}S'(x)=0,
\]

we obtain \(S'(x)>0\) on the stated domain. Since

\[
\lim_{x\to\infty}S(x)=0,
\]

it follows that

\[
S(x)<0,\qquad x>x_\delta.
\]

This establishes the upper bound.

## 6. Numerical verification

The verification script uses mpmath with 80 decimal digits of working precision.

### 6.1 Functional equation

The maximum numerical error in the functional equation was

\[
2.698802673\times10^{-79}.
\]

### 6.2 Derivative-shift identities

The maximum discrepancies between the numerical derivatives and the corresponding shift expressions were:

| Identity | Maximum error |
|---|---:|
| Lower shift identity | \(1.317774743\times10^{-82}\) |
| Upper shift identity | \(5.551126104\times10^{-81}\) |

### 6.3 Threshold

The computed threshold was

\[
x_\delta=
0.57583292976361851448928512203508149943188302668679.
\]

The polynomial residual at the computed root was

\[
W(x_\delta)\approx-8.152543116\times10^{-75}.
\]

The polynomial checks also confirmed:

- \(W(0)<0\).
- \(W(0.1)<0\).
- \(W'(0.1)>0\).
- All coefficients of \(W''\) are positive.

These checks support the monotonicity and uniqueness argument for the positive root.

### 6.4 Inequality checks

The lower inequality passed at all selected positive test points, from \(10^{-6}\) through \(10^3\).

The upper inequality passed at all selected test points greater than \(x_\delta\), including points up to \(10^3\).

The numerical margins were strictly positive in both tests.

The full numerical output is available in:

`lemma_4_5_verification_results.txt`

## 7. Graphical illustrations

Two high-resolution plots were generated.

### Bounds for Bateman's G-function

![Lemma 4.5 bounds](lemma_4_5_bounds.png)

### Lower and upper inequality margins

![Lemma 4.5 margins](lemma_4_5_margins.png)

These plots illustrate the bounds and their numerical margins. They complement, but do not replace, the analytical proof.

## 8. Files in this folder

| File | Description |
|---|---|
| `README.md` | Mathematical documentation |
| `verify_lemma_4_5.py` | Numerical verification script |
| `lemma_4_5_verification_results.txt` | Numerical verification report |
| `lemma_4_5_bounds.png` | Plot of the bounds |
| `lemma_4_5_margins.png` | Plot of the inequality margins |

## 9. Verification status and limitations

**Numerical verification: PASS.**

The functional equation, derivative-shift identities, threshold calculations, and selected inequality evaluations were checked using high-precision arithmetic.

The numerical test grid is not, by itself, an interval-arithmetic proof over the full continuous domains. The analytical conclusions rely on the derivative-shift identities and the associated monotonicity and limiting arguments.

The source-derived analytical argument and the numerical verification should therefore be understood as complementary parts of this investigation.

---

**Project:** Bateman's G-function — Hegazy et al. (2019)

**Result:** Lemma 4.5 — Lower and upper bounds

**Working precision:** 80 decimal digits

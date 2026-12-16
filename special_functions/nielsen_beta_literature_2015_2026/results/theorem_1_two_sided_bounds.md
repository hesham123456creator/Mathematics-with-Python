# Theorem 1 (2016): Two-Sided Bounds for Nielsen's Beta Function

## 1. Source and normalization

Source: Mahmoud and Agarwal (2016), *Bounds for Bateman's G-function and its applications*, Theorem 1.

The Bateman G-function and the classical Nielsen beta function are related by

\[
G(x)=2\beta(x),
\]

where

\[
\beta(x)=\frac12\left[
\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right)
\right],\qquad x>0.
\]

## 2. Theorem 1: Original statement

For every \(x>0\),

\[
\frac{1}{2x^2+\frac32}
<
G(x)-\frac1x
<
\frac{1}{2x^2}.
\]

Equivalently, in terms of Nielsen's beta function,

\[
\boxed{
\frac{1}{4x^2+3}
<
\beta(x)-\frac1{2x}
<
\frac{1}{4x^2}.
}
\]

## 3. Analytical proof: main idea

The integral representation is

\[
G(x)-\frac1x
=
\int_0^\infty e^{-xt}
\tanh\left(\frac t2\right)\,dt.
\]

For the upper bound, the inequality

\[
\tanh\left(\frac t2\right)<\frac t2,
\qquad t>0,
\]

gives

\[
G(x)-\frac1x
<
\int_0^\infty e^{-xt}\frac t2\,dt
=\frac1{2x^2}.
\]

For the lower bound, the source establishes positivity of

\[
g(t)=
\tanh\left(\frac t2\right)
-\frac1{\sqrt3}
\sin\left(\frac{\sqrt3\,t}{2}\right),
\qquad t>0.
\]

Taking Laplace transforms yields

\[
G(x)-\frac1x
>
\frac1{\sqrt3}
\int_0^\infty e^{-xt}
\sin\left(\frac{\sqrt3\,t}{2}\right)\,dt
=
\frac1{2x^2+\frac32}.
\]

This proves both strict inequalities.

## 4. Graphical illustrations

Two figures were generated using 60-decimal-digit mpmath evaluations of the digamma representation.

### Figure 1: The function and its two bounds

File: `plots/theorem_1_beta_bounds.png`

The graph displays

\[
R_\beta(x)=\beta(x)-\frac1{2x},
\]

together with

\[
L(x)=\frac1{4x^2+3},
\qquad
U(x)=\frac1{4x^2}.
\]

The plotted domain is

\[
10^{-2}\le x\le10^2,
\]

with 400 logarithmically spaced points.

### Figure 2: Positive gaps

File: `plots/theorem_1_beta_bound_gaps.png`

The plotted quantities are

\[
\Delta_L(x)=R_\beta(x)-L(x),
\]

and

\[
\Delta_U(x)=U(x)-R_\beta(x).
\]

Both gaps are positive, illustrating the strictness of the two inequalities.

## 5. Numerical checks

The plotting script evaluates both gaps at 400 logarithmically spaced points.

The observed minimum sampled gaps were:

| Quantity | Minimum sampled value |
|---|---:|
| \(\Delta_L(x)\) | \(6.251092793726077\times10^{-10}\) |
| \(\Delta_U(x)\) | \(1.2497501061742376\times10^{-9}\) |

The separate verification script `verification/verify_main_inequality.py` tests 1,000 logarithmically spaced points on \([10^{-4},10^4]\), at 60 decimal digits of precision.

These computations are numerical checks, not substitutes for the analytical proof.

## 6. Asymptotic comparison of the gaps

The asymptotic expansion is

\[
\beta(x)-\frac1{2x}
=
\frac1{4x^2}
-\frac1{8x^4}
+\frac1{4x^6}
+O(x^{-8}).
\]

Also,

\[
\frac1{4x^2+3}
=
\frac1{4x^2}
-\frac3{16x^4}
+\frac9{64x^6}
+O(x^{-8}).
\]

Therefore,

\[
\Delta_L(x)
=
\frac1{16x^4}
+\frac7{64x^6}
+O(x^{-8}),
\]

whereas

\[
\Delta_U(x)
=
\frac1{8x^4}
-\frac1{4x^6}
+O(x^{-8}).
\]

In particular,

\[
\boxed{
\lim_{x\to\infty}
\frac{\Delta_L(x)}{\Delta_U(x)}
=\frac12.
}
\]

Both bounds have the same leading term as the remainder, and both gaps are of order \(x^{-4}\).

## 7. Reproducibility

Plotting script:

`verification/plot_theorem_1.py`

Generated figures:

- `plots/theorem_1_beta_bounds.png`
- `plots/theorem_1_beta_bound_gaps.png`

Numerical verification script:

`verification/verify_main_inequality.py`

The graphs illustrate the theorem on a finite sampled interval. The analytical proof establishes the result for every \(x>0\).

## 8. Research status

- [x] Original theorem transcribed.
- [x] Equivalent Nielsen beta inequality recorded.
- [x] Analytical proof summarized.
- [x] Function-and-bounds graph generated and inspected.
- [x] Positive-gap graph generated and inspected.
- [x] Numerical gap checks recorded.
- [x] Asymptotic comparison of the two gaps derived.

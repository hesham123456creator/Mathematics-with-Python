# Corollary 3.3 — A Lower Bound for the Generalized Bateman G-Function

## 1. Source

Mansour Mahmoud et al., *Generalized Bateman's G-function and its bounds*,
Journal of Computational Analysis and Applications, Vol. 24, No. 1 (2018),
pp. 23–40. Corollary 3.3, equation (28).

## 2. Statement

Let
\[
G_h(x)=\psi\left(\frac{x+h}{2}\right)-\psi\left(\frac{x}{2}\right).
\]

Then
\[
\boxed{G_h(x)>\frac{h}{x},\qquad x>0,\quad 0<h<2.}
\]

## 3. Analytical proof

The paper defines
\[
\chi_{s,1}(x,h)=G_h(x)-\frac{s}{x},\qquad s\leq h.
\]

By Lemma 3.2, this function is strictly completely monotonic.
In particular,
\[
\frac{\partial}{\partial x}\chi_{s,1}(x,h)<0.
\]

The asymptotic expansion (23) gives
\[
G_h(x)=\frac{h}{x}+O(x^{-2}),\qquad x\to\infty.
\]

Therefore,
\[
\lim_{x\to\infty}\chi_{s,1}(x,h)=0.
\]

Since the function is strictly decreasing and tends to zero at infinity,
\[
\chi_{s,1}(x,h)>0.
\]

Taking \(s=h\), we obtain
\[
\boxed{G_h(x)>\frac{h}{x}.}
\]

This follows the proof structure in the original paper.

## 4. First two asymptotic terms

Expansion (23) gives
\[
\boxed{
G_h(x)=\frac{h}{x}
+\frac{h(2-h)}{2x^2}+O(x^{-3}).
}
\]

Consequently,
\[
\lim_{x\to\infty}x^2
\left(G_h(x)-\frac{h}{x}\right)
=\frac{h(2-h)}{2}.
\]

For \(0<h<2\), this coefficient is positive.

## 5. Numerical verification

Script: `verification/verify_corollary_3_3.py`

- Precision: 80 decimal digits.
- Five parameter values: 0.25, 0.5, 1.0, 1.5, 1.75.
- Nine positive x-values for each parameter.
- Total inequality tests: 45.
- All 45 computed differences were strictly positive.
- Smallest computed difference:
  \(2.1873906202160059371\times10^{-9}\).

The scaled asymptotic differences were also checked for
\(h=0.5,1.0,1.5\), at \(x=10^3,10^4,10^5\).

**Numerical verification: PASS.**

Numerical tests support the result but do not replace the analytical proof.

## 6. Graphical illustration

Plotting script: `plots/plot_corollary_3_3.py`

![Corollary 3.3 graphical illustration](plots/corollary_3_3_lower_bound.png)

The left panel compares \(G_h(x)\) with \(h/x\).
The right panel shows the positive difference \(G_h(x)-h/x\)
for \(h=0.5,1.0,1.5\).

The figure is illustrative, not a proof.

## 7. Project structure

```text
corollary_3_3/
├── README.md
├── verification/
│   └── verify_corollary_3_3.py
└── plots/
    ├── plot_corollary_3_3.py
    └── corollary_3_3_lower_bound.png

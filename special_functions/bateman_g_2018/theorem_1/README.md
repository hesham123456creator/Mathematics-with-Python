# Theorem 1 — Generalized Bateman's G-Function

## 1. Reference

Mahmoud et al., *Generalized Bateman's G-function and its bounds*,
Journal of Computational Analysis and Applications, Vol. 24, No. 1 (2018),
pp. 23–40, Section 4, Theorem 1, equation (30).

## 2. Theorem Statement

For \(x>0\) and \(1\leq h<2\),

\[
\boxed{
G_h(x)<\frac{h}{x}+\frac{h(2-h)}{2x^2}.
}
\]

The generalized Bateman function has the integral representation

\[
G_h(x)=2\int_0^\infty
\frac{1-e^{-ht}}{1-e^{-2t}}e^{-xt}\,dt.
\]

## 3. Proof

Define

\[
\rho_h(t)=
2(e^{2t}-e^{(2-h)t})
-h(e^{2t}-1)
-\frac{h(2-h)}{2}(e^{2t}-1)t.
\]

Using the Laplace integral representations of \(x^{-1}\) and
\(x^{-2}\), we obtain

\[
G_h(x)-\frac{h}{x}-\frac{h(2-h)}{2x^2}
=
\int_0^\infty
\rho_h(t)\frac{e^{-xt}}{e^{2t}-1}\,dt.
\]

Introduce

\[
Q_h(t)=2-h+e^{ht}(h-2+ht).
\]

Direct differentiation gives

\[
\rho_h''(t)
=
2(h-2)e^{(2-h)t}Q_h(t).
\]

Furthermore,

\[
Q_h'(t)=he^{ht}(h-1+ht).
\]

For \(1\leq h<2\) and \(t>0\),

\[
Q_h'(t)>0.
\]

Since \(Q_h(0)=0\), it follows that

\[
Q_h(t)>0,\qquad t>0.
\]

Consequently,

\[
\rho_h''(t)<0,\qquad t>0,
\]

because \(h-2<0\).

The endpoint conditions are

\[
\rho_h(0)=0,\qquad \rho_h'(0)=0.
\]

Thus \(\rho_h'\) is strictly decreasing from zero, giving

\[
\rho_h'(t)<0,\qquad t>0.
\]

It follows that

\[
\boxed{\rho_h(t)<0,\qquad t>0.}
\]

Since \(e^{-xt}/(e^{2t}-1)>0\) for \(x,t>0\), the integral
representation yields

\[
G_h(x)-\frac{h}{x}-\frac{h(2-h)}{2x^2}<0.
\]

Therefore,

\[
\boxed{
G_h(x)<\frac{h}{x}+\frac{h(2-h)}{2x^2}.
}
\]

This completes the proof.

## 4. Symbolic Verification

Script:

`verification/verify_symbolic_theorem_1.py`

Verified identities:

- \(\rho_h(0)=0\).
- \(\rho_h'(0)=0\).
- The formula for \(\rho_h''(t)\).
- The formula for \(Q_h'(t)\).

Result:

**ALL SYMBOLIC CHECKS: PASS**

## 5. Numerical Verification

Script:

`verification/verify_theorem_1.py`

Working precision: 80 decimal digits.

Test parameters:

\[
h\in\{1,1.1,1.25,1.5,1.75,1.9,1.99\}.
\]

The verification covered:

- 56 kernel sign tests.
- 63 inequality tests.

Maximum sampled kernel value:

\[
-8.3416713908339733912460958460671986\times10^{-14}.
\]

Maximum sampled inequality gap:

\[
-2.4995002123451724775293850042742597\times10^{-9}.
\]

**NUMERICAL VERIFICATION: PASS**

These finite numerical tests support the analytical proof; they do not replace it.

## 6. Graphical Verification

Plotting script:

`plots/plot_theorem_1.py`

Generated figure:

`plots/theorem_1_verification.png`

The figure displays:

1. The generalized Bateman function and its upper bound for
   representative values of \(h\).
2. The negativity of the kernel \(\rho_h(t)\) over the plotted interval.

The graph provides a visual illustration of the theorem and its
kernel-based proof.

## 7. Conclusion

Theorem 1 has been established analytically and checked independently
using symbolic and high-precision numerical computations.

The proof applies throughout the full parameter range

\[
x>0,\qquad 1\leq h<2.
\]

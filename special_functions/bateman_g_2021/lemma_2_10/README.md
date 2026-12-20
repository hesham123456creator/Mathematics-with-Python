# Lemma 2.10 — Sharp Bounds for Bateman's G-Function

## 1. Source

Mahmoud, M., Talat, A., Moustafa, H., and Agarwal, R. P. (2021),
"Completely monotonic functions involving Bateman's G-function",
*Journal of Computational Analysis and Applications*, 29(5), 970–986,
Lemma 2.10, p. 980.

## 2. Statement

Let
\[
G(x)=\psi\left(\frac{x+1}{2}\right)-\psi\left(\frac{x}{2}\right),
\qquad x>0.
\]

Then
\[
\boxed{
\frac{1}{2x^2+1}
<
G(x)-\frac{1}{x}
<
\frac{1}{2x^2},
\qquad x>0.
}
\]

The constants \(\alpha=1\) and \(\beta=0\) are best possible.

## 3. Proof using Lemma 2.9

Define
\[
q(x)=\frac{1}{G(x)-1/x}-2x^2.
\]

By Lemma 2.9, \(q\) is strictly increasing on \((0,\infty)\).

The asymptotic expansion of the Bateman G-function gives
\[
G(x)-\frac1x
=
\frac{1}{2x^2}-\frac{1}{4x^4}+O(x^{-6}),
\qquad x\to\infty.
\]
Consequently,
\[
\lim_{x\to\infty}q(x)=1.
\]

At the origin, the digamma expansion gives
\[
G(x)-\frac1x
=
\frac1x-2\ln 2+O(x),
\qquad x\to0^+,
\]
and hence
\[
\lim_{x\to0^+}q(x)=0.
\]

Since \(q\) is strictly increasing,
\[
0<q(x)<1,\qquad x>0.
\]

By the definition of \(q\),
\[
\frac{1}{G(x)-1/x}=2x^2+q(x).
\]
Therefore,
\[
2x^2<
\frac{1}{G(x)-1/x}
<
2x^2+1.
\]

Taking reciprocals yields
\[
\boxed{
\frac{1}{2x^2+1}
<
G(x)-\frac1x
<
\frac{1}{2x^2}.
}
\]

This proves the double inequality.

## 4. Best possible constants

The lower bound is sharp because
\[
\lim_{x\to\infty}q(x)=1.
\]
Thus no \(\alpha<1\) can replace \(\alpha=1\) in the denominator \(2x^2+\alpha\) for all \(x>0\).

The upper bound is sharp because
\[
\lim_{x\to0^+}q(x)=0.
\]
Thus no \(\beta>0\) can replace \(\beta=0\) in the denominator \(2x^2+\beta\) for all \(x>0\).

Hence both constants are best possible.

## 5. Verification status

The proof depends on the strict monotonicity established in Lemma 2.9 and the two endpoint limits derived above.

The exact symbolic and numerical verification of Lemma 2.9 is documented separately in:
`../lemma_2_9/`

This folder contains the mathematical proof of Lemma 2.10. Independent numerical verification and graphical illustrations will be added separately.

## 6. High-precision numerical verification

The independent Python script `verify_lemma_2_10.py` was run using
80 decimal digits of working precision.

The inequality and the auxiliary bounds \(0<q(x)<1\) passed at all
11 test points:
\[
0.001,\ 0.01,\ 0.1,\ 0.5,\ 1,\ 2,\ 5,\ 10,\ 20,\ 100,\ 1000.
\]

The endpoint computations were consistent with
\[
q(x)\to0\quad(x\to0^+),\qquad
q(x)\to1\quad(x\to\infty).
\]

For example,
\[
q(10^{-8})\approx 9.99999993862944\times10^{-9},
\]
and
\[
q(10^4)\approx 0.999999985000001.
\]

**Numerical result: PASS.**

These computations are numerical evidence at selected points, not a
rigorous interval-arithmetic proof over the entire positive real axis.

## 7. Graphical illustration

The file `plot_verification.py` generates
`q_function_verification.png`, plotting \(q(x)\) over
\(10^{-4}\le x\le10^4\) on a logarithmic horizontal scale.

The graph illustrates the approach to the sharp endpoint limits
0 and 1. The strict inequalities and monotonicity are established
analytically in the proof, not inferred from the graph.

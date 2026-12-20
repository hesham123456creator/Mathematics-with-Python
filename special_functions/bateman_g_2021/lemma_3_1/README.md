# Lemma 3.1 — An Upper Bound for the Gamma Ratio

## 1. Source

Mahmoud, M., Talat, A., Moustafa, H., and Agarwal, R. P. (2021),
"Completely monotonic functions involving Bateman's G-function",
*Journal of Computational Analysis and Applications*, 29(5), 970–986,
Lemma 3.1, p. 983.

## 2. Statement

For x > 0,

\[
\boxed{
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
<
\frac{1}{\sqrt{x}}
\exp\left\{
\frac{1}{2\sqrt2}
\left[
\tan^{-1}(2\sqrt2\,x)-\frac{\pi}{2}
\right]\right\}.
}
\tag{46}
\]

## 3. Auxiliary function

Define

\[
M_L(x)=
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
\sqrt{x}
\exp\left\{
-\frac{1}{2\sqrt2}
\left[
\tan^{-1}(2\sqrt2\,x)-\frac{\pi}{2}
\right]\right\}.
\]

The required inequality is equivalent to M_L(x) < 1.

## 4. Logarithmic derivative

Using the digamma function and its recurrence relation,

\[
\psi(x+1)=\psi(x)+\frac1x,
\]

we obtain

\[
\frac{M_L'(x)}{M_L(x)}
=
\psi(x+\tfrac12)-\psi(x+1)
+\frac1{2x}-\frac1{1+8x^2}.
\]

With

\[
G(2x)=\psi(x+\tfrac12)-\psi(x),
\]

this becomes

\[
\boxed{
\frac{M_L'(x)}{M_L(x)}
=
G(2x)-\frac1{2x}-\frac1{8x^2+1}.
}
\]

## 5. Strict monotonicity

Lemma 2.10 establishes

\[
\frac1{2t^2+1}<G(t)-\frac1t,
\qquad t>0.
\]

Taking t = 2x gives

\[
G(2x)-\frac1{2x}>\frac1{8x^2+1}.
\]

Consequently,

\[
\frac{M_L'(x)}{M_L(x)}>0.
\]

Since M_L(x) is positive,

\[
\boxed{M_L'(x)>0,\qquad x>0.}
\]

Thus M_L is strictly increasing.

## 6. Limit at infinity

The gamma-ratio asymptotic expansion is

\[
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
=
x^{-1/2}
\left(1-\frac1{8x}+O(x^{-2})\right).
\]

Also,

\[
-\frac1{2\sqrt2}
\left[\tan^{-1}(2\sqrt2 x)-\frac{\pi}{2}\right]
=
\frac1{8x}+O(x^{-3}).
\]

Therefore,

\[
M_L(x)
=
\left(1-\frac1{8x}+O(x^{-2})\right)
\left(1+\frac1{8x}+O(x^{-2})\right),
\]

and hence

\[
\boxed{\lim_{x\to\infty}M_L(x)=1.}
\]

Because M_L is strictly increasing and converges to 1,

\[
M_L(x)<1,\qquad x>0.
\]

Rearranging this inequality proves equation (46).

## 7. Conclusion

Lemma 3.1 is proved, using Lemma 2.10.

The proof establishes strict monotonicity of the auxiliary function and its limiting value at infinity. The strict inequality follows for every finite x > 0.

## 8. High-precision numerical verification

The script `verify_lemma_3_1.py` uses mpmath with 80 decimal digits of working precision.

Test points:

\[
0.001,\ 0.01,\ 0.1,\ 0.5,\ 1,\ 2,\ 5,\ 10,\ 20,\ 100,\ 1000.
\]

At all 11 points, the following conditions passed:

- M_L(x) < 1.
- M_L'(x)/M_L(x) > 0.

The limiting behaviour was also examined numerically. In particular,

\[
1-M_L(10000)
\approx 1.17187498849\times10^{-23}.
\]

**Numerical result: PASS.**

These are high-precision pointwise numerical checks, not interval-arithmetic certification over the entire positive real axis.

## 9. Asymptotic gap

A more detailed asymptotic expansion gives

\[
\log\frac1{M_L(x)}
=
\frac{3}{2560x^5}
-\frac{33}{28672x^7}
+O(x^{-9}).
\]

Consequently,

\[
\boxed{
1-M_L(x)\sim\frac{3}{2560x^5}.
}
\]

This explains the rapid convergence observed in the numerical calculations.

## 10. Graphical illustrations

Two figures are provided:

- `M_L_function.png`: auxiliary function M_L(x) and its limiting value 1.
- `M_L_asymptotic_gap.png`: the gap 1 - M_L(x), compared with its leading asymptotic term 3/(2560x^5).

The figures illustrate the analytical results; they do not replace the proof.

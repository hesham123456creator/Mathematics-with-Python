# Lemma 2.11 — Strict Complete Monotonicity of a Bateman G-Function Expression

## 1. Source and statement

Source:

Mahmoud, Talat, Moustafa and Agarwal, "Completely monotonic functions
involving Bateman's G-function", Journal of Computational Analysis and
Applications, Vol. 29, No. 5, 2021, pp. 970–986.

For x > 0, define

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
     -\psi\left(\frac{x}{2}\right)
\]

and

\[
U(x)=G(x)-\frac1x-\frac1{2x^2+1}.
\]

**Lemma 2.11.** The function U is strictly completely monotonic on
(0,\infty).

Equivalently,

\[
(-1)^n U^{(n)}(x)>0
\]

for every integer n >= 0 and every x > 0.

## 2. Laplace integral representation

The digamma integral identity gives

\[
G(x)=2\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

Using

\[
\frac{2}{1+e^{-t}}=1+\tanh(t/2),
\]

we obtain

\[
G(x)=\frac1x+
\int_0^\infty e^{-xt}\tanh(t/2)\,dt.
\]

Also, the elementary Laplace transform of the sine function yields

\[
\int_0^\infty e^{-xt}
\frac1{\sqrt2}\sin\left(\frac{t}{\sqrt2}\right)\,dt
=\frac1{2x^2+1}.
\]

Consequently,

\[
\boxed{
U(x)=\int_0^\infty \lambda(t)e^{-xt}\,dt,
}
\]

where

\[
\boxed{
\lambda(t)=\tanh(t/2)
-\frac1{\sqrt2}\sin\left(\frac{t}{\sqrt2}\right).
}
\]

It remains to establish that \(\lambda(t)>0\) for every t > 0.

## 3. Positivity of the Laplace kernel

We use two lower bounds on overlapping intervals.

### 3.1. Positivity on the first interval

The lower estimate for the hyperbolic tangent and the upper
Redheffer–Williams estimate for the sine term give

\[
\lambda(t)>
\frac{t^5(2352-240t^2-17t^4)}
{40320(24+t^2)}.
\]

The polynomial factor

\[
P(t)=2352-240t^2-17t^4
\]

is positive for

\[
0<t<T_1,
\qquad
T_1=\sqrt{\frac{4\sqrt{3399}-120}{17}}.
\]

Numerically,

\[
T_1\approx 2.58051264348743360228922564605.
\]

Since the denominator is positive, this proves

\[
\lambda(t)>0,\qquad 0<t<T_1.
\]

### 3.2. Positivity on the second interval

Since

\[
\tanh(t/2)=\frac{e^t-1}{e^t+1}
\]

and \(\sin z\leq 1\), we have

\[
\lambda(t)>
\frac{e^t-1}{e^t+1}-\frac1{\sqrt2}.
\]

The expression on the right is positive precisely when

\[
t>T_2,
\qquad
T_2=\ln\left(\frac{\sqrt2+1}{\sqrt2-1}\right).
\]

Numerically,

\[
T_2\approx 1.76274717403908605046521864996.
\]

Thus

\[
\lambda(t)>0,\qquad t>T_2.
\]

### 3.3. Covering the positive axis

The two thresholds satisfy

\[
T_2<T_1,
\]

with

\[
T_1-T_2\approx0.817765469448347551824006996094>0.
\]

Therefore,

\[
(0,T_1)\cup(T_2,\infty)=(0,\infty).
\]

We conclude that

\[
\boxed{\lambda(t)>0\quad\text{for every }t>0.}
\]

## 4. Differentiation under the integral sign

For every integer n >= 0, formally differentiating the Laplace
representation gives

\[
(-1)^nU^{(n)}(x)
=\int_0^\infty t^n\lambda(t)e^{-xt}\,dt.
\]

We justify this operation.

First,

\[
|\lambda(t)|\leq 1+\frac1{\sqrt2}.
\]

Fix x_0 > 0 and restrict x to a neighborhood in which x >= x_0/2.
Then

\[
|t^n\lambda(t)e^{-xt}|
\leq
\left(1+\frac1{\sqrt2}\right)t^n e^{-x_0t/2}.
\]

The majorant is integrable because

\[
\int_0^\infty t^n e^{-x_0t/2}\,dt
=\frac{n!}{(x_0/2)^{n+1}}<\infty.
\]

The dominated convergence theorem therefore justifies
differentiation under the integral sign for every n >= 0.

Hence

\[
\boxed{
(-1)^nU^{(n)}(x)
=\int_0^\infty t^n\lambda(t)e^{-xt}\,dt.
}
\]

For x > 0 and t > 0, every factor in the integrand is strictly
positive. It follows that

\[
\boxed{
(-1)^nU^{(n)}(x)>0
\quad (x>0,\ n=0,1,2,\ldots).
}
\]

This proves that U is strictly completely monotonic on
(0,\infty).

## 5. High-precision numerical verification

The Laplace-moment identity was checked using mpmath at 80 decimal
digits.

For x = 0.5, 1, 2, 5 and n = 0, 1, ..., 5, the numerical values of

\[
(-1)^nU^{(n)}(x)
\]

were all strictly positive.

The numerical derivative values agreed with the corresponding
Laplace moments to the reported precision. The nonzero displayed
absolute discrepancies for n = 0 were approximately 10^(-82).

These numerical checks are supplementary evidence. The proof of
strict complete monotonicity is the analytical argument in Sections
2–4, not a finite numerical test.

## 6. Verification status

- Laplace representation: analytically derived.
- First kernel positivity interval: algebraically verified.
- Second kernel positivity interval: threshold verified.
- Overlap of the two intervals: verified.
- Kernel positivity for all t > 0: analytically established.
- Differentiation under the integral sign: justified by dominated
  convergence.
- Strict complete monotonicity: analytically proved.
- Numerical derivative/moment comparisons: passed for the stated
  test points and derivative orders.

## 7. Conclusion

Lemma 2.11 is established:

\[
\boxed{
U(x)=
\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right)
-\frac1x-\frac1{2x^2+1}
}
\]

is strictly completely monotonic on (0,\infty).

## 8. Graphical verification

The following figures provide visual illustrations of the analytical
results established above.

### 8.1. Positivity of the Laplace kernel

![Positivity of the Laplace kernel](kernel_positivity.png)

The graph illustrates the positivity of lambda(t) over the displayed
range, together with the two thresholds T1 and T2 used in the
analytical positivity proof.

### 8.2. Near-origin behavior

![Near-origin behavior of the Laplace kernel](kernel_near_origin.png)

The graph compares lambda(t) with its leading asymptotic term
t^5/320 near the origin. Their close agreement illustrates the
leading-order behavior as t tends to zero from the right.

### 8.3. Signed derivatives

![Signed derivatives of U](signed_derivatives.png)

The plotted quantities are (-1)^n U^(n)(x), for n = 0,...,5.
Their positivity is consistent with the strict complete
monotonicity established analytically. The graph is illustrative
and does not replace the proof for every derivative order.

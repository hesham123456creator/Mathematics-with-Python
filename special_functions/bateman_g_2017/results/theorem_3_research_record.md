# Theorem 3 — Error Bound and Asymptotic Behavior

**Source:** Mahmoud, Talat and Moustafa (2017), *Some Approximations of the Bateman's G-function*.

## 1. Normalization and notation

Throughout this project,

\[
G(x)=2\beta(x)
=\psi\left(\frac{x+1}{2}\right)-\psi\left(\frac{x}{2}\right),
\qquad x>0.
\]

The approximation considered in the paper is

\[
M(\mu,x)=
\ln\left(1+\frac{1}{x+\mu}\right)
+\frac{2}{x(x+1)},
\qquad 1\leq\mu\leq2.
\]

Define the error by

\[
e_\mu(x)=G(x)-M(\mu,x).
\]

## 2. Published Theorem 3

For every fixed \(\mu\in[1,2]\), the error approaches zero as
\(x\to\infty\), and

\[
G(x)=M(\mu,x)+
O\left(
\ln\left(1+\frac{1}{(x+1)(x+3)}\right)
\right).
\]

More precisely, the paper establishes

\[
0\leq |e_\mu(x)|
\leq
\ln\left(1+\frac{1}{(x+1)(x+3)}\right).
\]

## 3. Proof of the explicit error bound

The endpoint inequalities from Lemma 2.1 are

\[
M(2,x)<G(x)<M(1,x).
\]

Furthermore,

\[
\frac{\partial M}{\partial\mu}
=-\frac{1}{(x+\mu)(x+\mu+1)}<0.
\]

Thus, for every \(\mu\in[1,2]\),

\[
M(2,x)\leq M(\mu,x)\leq M(1,x).
\]

Both \(G(x)\) and \(M(\mu,x)\) belong to the interval
\([M(2,x),M(1,x)]\). Consequently,

\[
|G(x)-M(\mu,x)|
\leq M(1,x)-M(2,x).
\]

Now

\[
\begin{aligned}
M(1,x)-M(2,x)
&=\ln\left(1+\frac1{x+1}\right)
 -\ln\left(1+\frac1{x+2}\right)\\
&=\ln\left(\frac{(x+2)^2}{(x+1)(x+3)}\right)\\
&=\ln\left(1+\frac1{(x+1)(x+3)}\right).
\end{aligned}
\]

Therefore,

\[
\boxed{
|e_\mu(x)|
\leq
\ln\left(1+\frac1{(x+1)(x+3)}\right).
}
\]

Since \(\ln(1+u)<u\) for \(u>0\), we also obtain

\[
|e_\mu(x)|
<
\frac1{(x+1)(x+3)}
<
\frac1{x^2}.
\]

In particular,

\[
\boxed{e_\mu(x)=O(x^{-2})}
\]

uniformly for \(\mu\in[1,2]\).

The right-hand side of the explicit bound is decreasing in \(x\).
Hence, for every \(\epsilon>0\) and every \(x>\epsilon\),

\[
|e_\mu(x)|
\leq
\ln\left(1+\frac1{(\epsilon+1)(\epsilon+3)}\right),
\]

uniformly in \(\mu\in[1,2]\). This gives the intended uniform tail
bound in Corollary 2.3.

## 4. Sharper asymptotic result

We now derive a refinement of the published error estimate.

The digamma asymptotic expansion gives

\[
G(x)=
\frac1x+\frac1{2x^2}
-\frac1{4x^4}+O(x^{-6}).
\]

For fixed \(\mu\), expansion of the logarithm gives

\[
\ln\left(1+\frac1{x+\mu}\right)
=
\frac1x-\frac{\mu+1/2}{x^2}
+\frac{\mu^2+\mu+1/3}{x^3}
+O(x^{-4}).
\]

Also,

\[
\frac2{x(x+1)}
=\frac2{x^2}-\frac2{x^3}+O(x^{-4}).
\]

It follows that

\[
M(\mu,x)
=
\frac1x+\frac{3/2-\mu}{x^2}
+\frac{\mu^2+\mu-5/3}{x^3}
+O(x^{-4}).
\]

Subtracting,

\[
e_\mu(x)
=
\frac{\mu-1}{x^2}
+
\frac{5/3-\mu-\mu^2}{x^3}
+O(x^{-4}).
\]

In particular,

\[
x^2e_\mu(x)\longrightarrow\mu-1.
\]

For \(1<\mu\leq2\), the leading coefficient is positive, so
the absolute value has the same limiting coefficient. For \(\mu=1\),
the limit is zero. Therefore,

\[
\boxed{
\lim_{x\to\infty}
x^2|G(x)-M(\mu,x)|=\mu-1,
\qquad 1\leq\mu\leq2.
}
\]

This is a sharper asymptotic conclusion than the original
\(O(x^{-2})\) estimate.

Moreover, the expansion is uniform in \(\mu\in[1,2]\), because
the parameter ranges over a compact interval and the logarithmic
expansion has a uniform remainder there for sufficiently large \(x\).

The published upper bound satisfies

\[
x^2\ln\left(1+\frac1{(x+1)(x+3)}\right)
\longrightarrow1.
\]

Thus the published bound is asymptotically sharp at \(\mu=2\),
where the limiting scaled absolute error is also \(1\).

## 5. Numerical verification

The script `verification/verify_theorem_3.py` evaluates the
inequality using 80 decimal digits of mpmath precision.

Test parameters:

\[
\mu\in\{1,1.25,1.5,1.75,2\},
\]

and

\[
x\in\{0.01,0.1,0.5,1,2,5,10,20,100,1000,10000\}.
\]

Results:

- Number of tests: 55.
- All tested error bounds satisfied.
- Maximum error-to-bound ratio:
  \(0.999966668333966\).
- Minimum sampled \(x^2|e_\mu(x)|\):
  approximately \(2.59214733126984\times10^{-6}\).
- Maximum sampled \(x^2|e_\mu(x)|\):
  approximately \(0.999566806626478\).

**Numerical verification status: PASS.**

These finite-point high-precision computations support the
analytical results; they are not a substitute for the general proof.

## 6. Figures

The following figures accompany the result:

1. `plots/theorem_3_absolute_error.png` — absolute errors and the
   published upper bound.
2. `plots/theorem_3_scaled_error.png` — scaled absolute errors
   \(x^2|e_\mu(x)|\).

The first figure illustrates the error inequality. The second
illustrates convergence toward the asymptotic values \(\mu-1\).

## 7. Conclusion

Theorem 3's published error estimate has been analytically
reconstructed and numerically checked at 55 parameter pairs.

The analysis also gives the simpler uniform estimate
\(|e_\mu(x)|<x^{-2}\) and the sharper asymptotic limit

\[
\lim_{x\to\infty}x^2|e_\mu(x)|=\mu-1.
\]

The original published theorem and the additional asymptotic
refinement are distinguished above.

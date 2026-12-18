# Theorem 2 — Analytical Proof and Research Record

**Source:** Mansour Mahmoud and Hanan Almuashi, *On some inequalities of the Bateman’s G-function*, Journal of Computational Analysis and Applications, Vol. 22, No. 4 (2017), pp. 672–683.

## 1. Statement of Theorem 2

For \(x>0\) and \(m=1,2,3,\ldots\),

\[
\sum_{n=1}^{2m}
\frac{(2^{2n}-1)B_{2n}}{n x^{2n}}
<
G(x)-\frac1x
<
\sum_{n=1}^{2m-1}
\frac{(2^{2n}-1)B_{2n}}{n x^{2n}},
\]

where \(B_{2n}\) are the Bernoulli numbers and

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right).
\]

The integral representation is

\[
G(x)-\frac1x
=
\int_0^\infty e^{-xt}\tanh(t/2)\,dt.
\]

## 2. Partial-fraction expansion

We use the classical expansion

\[
\tanh(t/2)=
\sum_{k=1}^{\infty}
\frac{4t}{t^2+\pi^2(2k-1)^2}.
\]

Put \(a_k=\pi(2k-1)\). For every positive integer \(r\),

\[
\frac{1}{t^2+a_k^2}
=
\sum_{j=0}^{r-1}
\frac{(-1)^j t^{2j}}{a_k^{2j+2}}
+
\frac{(-1)^r t^{2r}}
{a_k^{2r}(t^2+a_k^2)}.
\]

Consequently,

\[
\tanh(t/2)=
\sum_{n=1}^{r}
\frac{2(2^{2n}-1)B_{2n}}{(2n)!}
t^{2n-1}
+(-1)^r R_r(t),
\]

where

\[
R_r(t)=
\sum_{k=1}^{\infty}
\frac{4t^{2r+1}}
{a_k^{2r}(t^2+a_k^2)}>0
\qquad(t>0).
\]

## 3. Positive integral remainder

Integrating against \(e^{-xt}\), and using

\[
\int_0^\infty e^{-xt}t^{2n-1}\,dt
=\frac{(2n-1)!}{x^{2n}},
\]

gives

\[
G(x)-\frac1x
=
\sum_{n=1}^{r}
\frac{(2^{2n}-1)B_{2n}}{n x^{2n}}
+(-1)^r\mathcal R_r(x),
\]

where

\[
\mathcal R_r(x)=
\int_0^\infty e^{-xt}R_r(t)\,dt>0.
\]

Thus, for even \(r=2m\), the remainder is positive, giving the strict lower bound. For odd \(r=2m-1\), it is negative, giving the strict upper bound.

This proves Theorem 2.

## 4. Strict monotonicity of the signed remainder

Define

\[
E_r(x)=G(x)-\frac1x-
\sum_{n=1}^{r}
\frac{(2^{2n}-1)B_{2n}}{n x^{2n}},
\qquad
S_r(x)=(-1)^r E_r(x).
\]

The integral representation gives

\[
S_r(x)=\int_0^\infty e^{-xt}R_r(t)\,dt>0.
\]

Differentiation under the integral sign yields

\[
S_r'(x)=
-\int_0^\infty t e^{-xt}R_r(t)\,dt<0.
\]

Therefore, for every positive integer \(r\),

\[
\boxed{S_r(x)>0,\qquad S_r'(x)<0
\quad(x>0).}
\]

In particular, every signed remainder is strictly decreasing.

## 5. Higher-order asymptotic expansion

For fixed \(r\), expansion near \(t=0\), followed by Laplace integration, gives

\[
S_r(x)=
\frac{L_r}{x^{2r+2}}
-\frac{M_r}{x^{2r+4}}
+\frac{N_r}{x^{2r+6}}
+O(x^{-2r-8}),
\qquad x\to\infty,
\]

where

\[
L_r=
\frac{(2^{2r+2}-1)|B_{2r+2}|}{r+1},
\]

\[
M_r=
\frac{(2^{2r+4}-1)|B_{2r+4}|}{r+2},
\]

and

\[
N_r=
\frac{(2^{2r+6}-1)|B_{2r+6}|}{r+3}.
\]

For the first three values:

| \(r\) | \(L_r\) | \(M_r\) | \(N_r\) |
|---:|---:|---:|---:|
| 1 | \(1/4\) | \(1/2\) | \(17/8\) |
| 2 | \(1/2\) | \(17/8\) | \(31/2\) |
| 3 | \(17/8\) | \(31/2\) | \(691/4\) |

In particular,

\[
\lim_{x\to\infty}x^{2r+2}S_r(x)=L_r.
\]

The successive scaled limits also satisfy

\[
\lim_{x\to\infty}
x^2\left(L_r-x^{2r+2}S_r(x)\right)=M_r,
\]

and

\[
\lim_{x\to\infty}
x^2\left[
M_r-x^2\left(L_r-x^{2r+2}S_r(x)\right)
\right]=N_r.
\]

These limits identify the successive asymptotic coefficients.

## 6. Numerical verification record

Using `mpmath` at 60 decimal digits, the signed remainders were evaluated for \(r=1,\ldots,6\) at several positive values of \(x\).

At \(x=2\), the computed values of \(S_r(2)\) were:

| \(r\) | \(S_r(2)\) |
|---:|---:|
| 1 | 0.011294361119890618834 |
| 2 | 0.004330638880109381166 |
| 3 | 0.003481861119890618834 |
| 4 | 0.004818920130109381166 |
| 5 | 0.010317798619890618834 |
| 6 | 0.031857494348859381166 |

All are positive, consistent with the analytical sign result.

Numerical derivative checks at \(x=2\), for \(r=1,2,3\), were negative:

| \(r\) | Numerical derivative \(S_r'(2)\) |
|---:|---:|
| 1 | -0.01993406684822643647 |
| 2 | -0.01131593315177356353 |
| 3 | -0.01212156684822643647 |

The scaled remainder computations also showed convergence toward \(L_r\), and the next scaled quantities converged toward \(M_r\) and \(N_r\).

**Scope of verification:** These numerical checks support the analytical results; they do not replace the proof.

## 7. Research note on sharpness

The asymptotic limits establish the uniqueness of the displayed coefficients in the corresponding inverse-power asymptotic expansion. Any stronger claim about optimality among a broader class of possible inequalities should specify that comparison class explicitly.

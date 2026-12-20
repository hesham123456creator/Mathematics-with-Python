# Lemma 2.3 — Strict Complete Monotonicity of a Bateman G-Function Remainder

## 1. Reference

Mahmoud, M., Talat, A., Moustafa, H., and Agarwal, R. P. (2021).

“Completely Monotonic Functions Involving the Bateman's G-Function.”

*Journal of Computational Analysis and Applications*, 29(5), 970–986.

**Source:** Lemma 2.3, equations (24)–(27), pages 974–976.

## 2. Theorem

For a positive integer \(m\), define

\[
F_m(x)=G(x)-\frac1x-
\sum_{k=1}^{2m}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}},
\qquad x>0,
\]

where \(B_{2k}\) are the Bernoulli numbers and

\[
G(x)=2\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

**Lemma 2.3:** The function \(F_m\) is strictly completely monotonic:

\[
\boxed{(-1)^r F_m^{(r)}(x)>0}
\]

for every \(x>0\) and every integer \(r\geq0\).

## 3. Integral representation

Using

\[
\frac1{x^j}=
\frac1{(j-1)!}\int_0^\infty
t^{j-1}e^{-xt}\,dt,
\]

the remainder can be expressed as

\[
F_m(x)=
\int_0^\infty
\frac{\varphi_m(t)e^{-xt}}{1+e^t}\,dt,
\]

where

\[
\boxed{
\varphi_m(t)=e^t-1
-(1+e^t)
\sum_{k=1}^{2m}
\frac{2(2^{2k}-1)B_{2k}}{(2k)!}
t^{2k-1}.
}
\tag{26}
\]

The key analytical task is to establish

\[
\varphi_m(t)>0,\qquad t>0.
\]

## 4. Analytical positivity proof

Expanding the exponential functions and collecting coefficients, the paper uses the Bernoulli identities (12), (13), and

\[
(-1)^{r+1}B_{2r}>0,\qquad r\geq1,
\]

to obtain

\[
\begin{aligned}
\varphi_m(t)
={}&
\sum_{s=0}^{\infty}\sum_{k=1}^{m}
(1-Q_{s,k,m})
\frac{2(2^{4k}-1)|B_{4k}|}
{(4k)!(s+4(m-k)+2)!}
t^{s+4m+1}\\
&+\sum_{s=0}^{\infty}
\frac{t^{s+4m+1}}{(s+4m+1)!},
\end{aligned}
\]

where

\[
Q_{s,k,m}=
\frac{(2^{4k-2}-1)(4k)(4k-1)|B_{4k-2}|}
{(2^{4k}-1)
(s+4(m-k)+3)(s+4(m-k)+4)|B_{4k}|}.
\]

### 4.1 The case \(k=1\)

Using

\[
B_2=\frac16,\qquad B_4=-\frac1{30},
\]

we obtain

\[
Q_{s,1,m}
=\frac{12}{(s+4m-1)(s+4m)}
\leq1.
\]

Equality occurs only when

\[
m=1,\qquad s=0.
\]

Thus the \(k=1\) coefficient factor is nonnegative, but it is not always strictly positive. This exceptional equality must be retained in the proof.

### 4.2 The case \(k\geq2\)

For \(s\geq0\) and \(m\geq k\geq1\),

\[
(s+4(m-k)+3)(s+4(m-k)+4)\geq12.
\]

Lemma 2.2 of the paper, with \(v=2k-1\), gives

\[
\frac{(2^{4k-2}-1)(4k)(4k-1)|B_{4k-2}|}
{(2^{4k}-1)|B_{4k}|}
<\pi^2+1.
\]

Consequently,

\[
0<Q_{s,k,m}
<\frac{\pi^2+1}{12}<1.
\]

Therefore every coefficient factor for \(k\geq2\) is strictly positive.

### 4.3 Strict positivity

All terms in the coefficient expansion are nonnegative, and the final series

\[
\sum_{s=0}^{\infty}
\frac{t^{s+4m+1}}{(s+4m+1)!}
\]

is strictly positive for every \(t>0\).

It follows that

\[
\boxed{\varphi_m(t)>0\quad(t>0).}
\]

This also covers the exceptional case \(m=1,s=0\), where one coefficient factor vanishes.

## 5. Strict complete monotonicity

Differentiating the Laplace integral gives

\[
(-1)^rF_m^{(r)}(x)
=
\int_0^\infty
\frac{t^r\varphi_m(t)e^{-xt}}{1+e^t}\,dt.
\]

For \(x>0\), \(t>0\), and \(r\geq0\), every factor in the integrand is nonnegative, and the kernel is strictly positive.

The integral is therefore strictly positive:

\[
\boxed{
(-1)^rF_m^{(r)}(x)>0,
\qquad x>0,\quad r=0,1,2,\ldots.
}
\]

This completes the analytical proof of Lemma 2.3.

## 6. Computational verification

All computations use the project's Python virtual environment.

### 6.1 Exact Taylor-coefficient cancellation

Script: `verify_kernel_coefficients.py`

SymPy exact rational arithmetic verifies that the coefficients of

\[
t^0,t^1,\ldots,t^{4m}
\]

vanish for \(m=1,\ldots,5\).

The first potentially nonzero coefficients are:

| \(m\) | Coefficient of \(t^{4m+1}\) |
|---:|---:|
| 1 | \(1/120\) |
| 2 | \(31/362880\) |
| 3 | \(5461/6227020800\) |
| 4 | \(3202291/355687428096000\) |
| 5 | \(4722116521/51090942171709440000\) |

Result: **PASS**.

### 6.2 Positive coefficient verification

Script: `verify_positive_coefficients.py`

Exact rational arithmetic tested 1,155 triples:

\[
1\leq m\leq10,\quad
1\leq k\leq m,\quad
0\leq s\leq20.
\]

The exceptional equality \(Q_{0,1,1}=1\) was identified and handled separately.

Results:

- \(k=1\): \(0<Q\leq1\), PASS.
- \(k\geq2\): rational upper bound, PASS.
- All coefficient factors \(1-Q\) are nonnegative, PASS.
- Exceptional equality cases: exactly one.

This is a finite-range computational check; the general conclusion follows from the analytical inequalities above.

### 6.3 Numerical kernel positivity

Script: `verify_kernel_positivity.py`

Working precision: 80 decimal digits.

Tested \(m=1,\ldots,5\), with 500 grid points for each value over

\[
0.05\leq t\leq8.
\]

All sampled kernel values were positive.

Graph:

`lemma_2_3_normalized_kernel.png`

Result: **PASS**.

This grid test supports, but does not replace, the analytical proof.

### 6.4 Integral representation verification

Script: `verify_integral_representation.py`

Compared the original remainder with its integral representation for

\[
m=1,2,3,\qquad
x\in\{0.5,1,2,5,10\}.
\]

Working precision: 80 decimal digits.

Number of tests: 15.

Maximum absolute difference:

\[
1.49892956014\times10^{-82}.
\]

Required tolerance:

\[
10^{-50}.
\]

Result: **PASS**.

### 6.5 Complete monotonicity verification

Script: `verify_complete_monotonicity.py`

Numerically evaluated

\[
(-1)^rF_m^{(r)}(x)
=
\int_0^\infty
\frac{t^r\varphi_m(t)e^{-xt}}{1+e^t}\,dt
\]

for

\[
m=1,2,3,\quad r=0,\ldots,8,
\]

and

\[
x\in\{0.5,1,2,5,10\}.
\]

Working precision: 80 decimal digits.

Total tests: 135.

Minimum computed positive value:

\[
2.27006510068056\times10^{-11}.
\]

Result: **PASS**.

These numerical tests provide supporting evidence for the theorem; they do not prove positivity for all real \(x>0\) and all derivative orders.

## 7. Files

- `verify_kernel_coefficients.py`
- `verify_positive_coefficients.py`
- `verify_kernel_positivity.py`
- `verify_integral_representation.py`
- `verify_complete_monotonicity.py`
- `lemma_2_3_normalized_kernel.png`
- `README.md`

## 8. Conclusion

Lemma 2.3 has been established analytically through the positive-kernel representation and the Bernoulli-number inequalities in the source paper.

The computational work independently checks the Taylor cancellations, the exceptional coefficient case, the integral identity, and the signs of a range of derivative integrals.

**Status: Analytical proof documented; numerical verification completed.**

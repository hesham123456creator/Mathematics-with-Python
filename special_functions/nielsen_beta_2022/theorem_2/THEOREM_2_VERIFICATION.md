# Theorem 2 — Complete Monotonicity of the Nielsen Beta Approximation Remainder

## 1. Reference and theorem statement

**Reference:** Mahmoud, M. and Almuashi, H. (2022),
"An Approximation Formula for Nielsen's Beta Function Involving the
Trigamma Function", *Mathematics*, 10, 4729.
https://doi.org/10.3390/math10244729

The function considered in Theorem 2 is

\[
F(s)=
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s),\qquad s>0,
\]

where \(\psi'\) denotes the trigamma function and \(\beta\) is
Nielsen's beta function.

The theorem asserts that \(F\) is completely monotonic on
\((0,\infty)\).

The paper gives the Laplace representation

\[
F(s)=\int_0^\infty e^{-st}K_2(t)\,dt,
\]

with

\[
K_2(t)=
\frac{f(t)e^{-3t/2}}{27(e^{2t}-1)},
\]

where

\[
\begin{aligned}
f(t)={}&-27e^{5t/2}(t-2)+2e^{2t}\\
&+e^{7t/2}(3t-2)
-2e^{3t/2}(15t+26)-2.
\end{aligned}
\]

Our objective is to establish positivity of this kernel and
thereby verify complete monotonicity.

## 2. Taylor expansion of f(t)

Expanding the exponential terms at the origin gives

\[
\begin{aligned}
f(t)={}&\frac{147}{160}t^5
+\frac{291}{160}t^6
+\frac{8469}{4480}t^7\\
&+\sum_{r=8}^{\infty}
\frac{2^{1-r}P(r)}{35r!}t^r,
\end{aligned}
\]

where

\[
\begin{aligned}
P(r)={}&-350r\,3^r-189r\,5^r+15r\,7^r\\
&-910\,3^r+35\,4^r
+189\,5^{r+1}-5\,7^{r+1}.
\end{aligned}
\]

The first three coefficients are strictly positive.

For \(r\geq8\), define

\[
A_r=910\,3^r-35\,4^r-189\,5^{r+1}+5\,7^{r+1},
\]

and

\[
B_r=-350\,3^r-189\,5^r+15\,7^r.
\]

Direct algebra gives

\[
P(r)=rB_r-A_r
\]

and

\[
3A_r-7B_r
=7\left(740\,3^r-15\,4^r-216\,5^r\right).
\]

## 3. Proof that P(r)>0 for every integer r>=8

First,

\[
\frac{B_r}{7^r}
=15-350\left(\frac37\right)^r
-189\left(\frac57\right)^r.
\]

The right-hand side is strictly increasing as r increases.
Moreover,

\[
B_8=10\,347\,540>0.
\]

Therefore,

\[
B_r>0,\qquad r\geq8.
\]

Next, the exact inequality

\[
740\left(\frac35\right)^8<216
\]

holds because

\[
216-740\left(\frac35\right)^8
=\frac{15\,903\,972}{78\,125}>0.
\]

For every integer r>=8,

\[
740\left(\frac35\right)^r
\leq740\left(\frac35\right)^8<216.
\]

It follows that

\[
740\,3^r-15\,4^r-216\,5^r<0.
\]

Consequently,

\[
3A_r-7B_r<0.
\]

Since \(B_r>0\),

\[
\frac{A_r}{B_r}<\frac73.
\]

As \(r\geq8\), we have \(r>7/3\), and hence

\[
rB_r-A_r>0.
\]

Thus

\[
\boxed{P(r)>0\quad\text{for every integer }r\geq8.}
\]

All coefficients in the Taylor expansion of \(f(t)\) are therefore
strictly positive.

The exponential series converges for every real t. Hence, for
every \(t>0\),

\[
\boxed{f(t)>0.}
\]

## 4. Positivity of the Laplace kernel

For \(t>0\),

\[
e^{-3t/2}>0,\qquad e^{2t}-1>0.
\]

Since \(f(t)>0\), we obtain

\[
\boxed{K_2(t)>0\qquad(t>0).}
\]

## 5. Endpoint behavior of the kernel

The exact expansion at the origin is

\[
K_2(t)=
\frac{49}{2880}t^4
-\frac{17}{1920}t^5
+\frac{551}{483840}t^6
+O(t^7).
\]

In particular,

\[
\boxed{K_2(t)\sim\frac{49}{2880}t^4
\quad(t\to0^+).}
\]

At infinity, exact symbolic limits give

\[
\lim_{t\to\infty}\frac{K_2(t)}t=\frac19
\]

and

\[
\lim_{t\to\infty}
\left(K_2(t)-\frac t9\right)=-\frac2{27}.
\]

Therefore,

\[
\boxed{
K_2(t)=\frac t9-\frac2{27}+o(1)
\quad(t\to\infty).
}
\]

These estimates show that the kernel behaves like \(O(t^4)\)
near zero and \(O(t)\) at infinity.

## 6. Complete monotonicity

For each fixed \(s>0\) and integer \(n\geq0\), the endpoint
estimates imply

\[
\int_0^\infty t^n e^{-st}K_2(t)\,dt<\infty.
\]

Differentiation under the integral is justified locally uniformly
for \(s>0\). Thus

\[
F^{(n)}(s)
=(-1)^n\int_0^\infty
t^n e^{-st}K_2(t)\,dt.
\]

Since the integrand is strictly positive for \(t>0\),

\[
\boxed{
(-1)^nF^{(n)}(s)>0,
\qquad n=0,1,2,\ldots,\quad s>0.
}
\]

This proves that \(F\) is strictly completely monotonic on
\((0,\infty)\), using the Laplace representation stated in the
paper.

## 7. Consequence: approximation inequality

Because \(F(s)>0\),

\[
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s)>0.
\]

Rearranging gives

\[
\boxed{
\beta(s)<
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s),
\qquad s>0.
}
\]

This is the corresponding strict upper bound for Nielsen's beta
function.

## 8. Symbolic and numerical verification

The accompanying Python program is

`verify_theorem_2_kernel.py`.

The script verifies:

- Taylor coefficients of \(f(t)\) through degree 10.
- The exact identities involving \(P(r)\), \(A_r\), and \(B_r\).
- The positivity certificates used for every integer \(r\geq8\).
- The kernel expansion at the origin.
- Both asymptotic limits at infinity.
- High-precision positivity evaluations.
- Numerical agreement between the original expression for \(F(s)\)
  and its Laplace integral.

### Numerical Laplace identity checks

Working precision: 80 decimal digits.

| s | Absolute difference |
|---:|---:|
| 0.5 | \(8.43\times10^{-81}\) |
| 1 | \(1.32\times10^{-81}\) |
| 2 | \(2.72\times10^{-82}\) |
| 5 | \(1.57\times10^{-82}\) |
| 10 | \(1.05\times10^{-84}\) |

These are numerical consistency checks, not a substitute for
the analytical proof of the Laplace representation.

## 9. Graphical verification

The script generates:

- `theorem_2_f_positive.png`
- `theorem_2_kernel_positive.png`

The graphs illustrate positivity over the plotted interval.
The analytical coefficient argument, rather than the plots,
establishes positivity for all \(t>0\).

## 10. Final verification status

**Analytical positivity proof:** PASS.

**Kernel endpoint analysis:** PASS.

**Strict complete-monotonicity deduction:** PASS, using the
paper's Laplace representation.

**Symbolic verification:** PASS.

**High-precision numerical checks:** PASS.

**Graph generation:** PASS.

Theorem 2 is mathematically verified with respect to the stated
Laplace representation.

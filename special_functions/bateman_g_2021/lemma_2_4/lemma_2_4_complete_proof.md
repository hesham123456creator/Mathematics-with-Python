# Lemma 2.4 — Complete Proof

## Source

Mahmoud, M., Talat, A., Moustafa, H., and Agarwal, R. P. (2021).
"Completely monotonic functions involving the Bateman's G-function."
Journal of Computational Analysis and Applications, 29(5), 970–986.

The proof follows Lemma 2.4, pages 976–978.

## 1. Statement

For a positive integer m, define

\[
M_m(x)=\frac1x-G(x)+
\sum_{k=1}^{2m-1}\frac{(2^{2k}-1)B_{2k}}{k x^{2k}},
\qquad x>0,
\]

where

\[
G(x)=2\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

We prove that

\[
(-1)^r M_m^{(r)}(x)>0
\]

for every integer r >= 0 and every x > 0.

## 2. Laplace integral representation

Using

\[
\frac1{x^q}=\frac1{(q-1)!}
\int_0^\infty t^{q-1}e^{-xt}\,dt,
\]

we obtain

\[
M_m(x)=\int_0^\infty
\frac{\mu_m(t)}{1+e^t}e^{-xt}\,dt,
\]

where

\[
\mu_m(t)=
(1+e^t)\sum_{k=1}^{2m-1}
\frac{2(2^{2k}-1)B_{2k}}{(2k)!}t^{2k-1}
-(e^t-1).
\]

It remains to prove that \(\mu_m(t)>0\) for t > 0.

## 3. Cancellation of the low-degree coefficients

Expanding the exponentials and collecting odd and even powers gives the paper's decomposition

\[
\begin{aligned}
\mu_m(t)
={}&\sum_{s=1}^{2m-1}
\frac{2A_s}{(2s)!}t^{2s-1}
+\sum_{s=1}^{2m-1}
\frac{C_s}{(2s+1)!}t^{2s}\\
&+\sum_{s=0}^\infty d_{m,s}t^{s+4m-1},
\end{aligned}
\]

where

\[
A_s=2(2^{2s}-1)B_{2s}-s+
\sum_{k=1}^{s-1}(2^{2k}-1)
\binom{2s}{2k}B_{2k},
\]

and

\[
C_s=-(2s+1)+
\sum_{k=1}^{s}2(2^{2k}-1)
\binom{2s+1}{2k}B_{2k}.
\]

The identities (20) and (19), respectively, in Lemma 2.1 of the source paper imply

\[
A_s=0,\qquad C_s=0.
\]

Therefore

\[
\mu_m(t)=\sum_{s=0}^\infty d_{m,s}t^{s+4m-1}.
\]

## 4. Exact tail coefficient decomposition

The coefficient is

\[
d_{m,s}=
\frac{s+4m-3}{2(s+4m-1)!}
+\sum_{k=2}^{2m-1}
\frac{2(2^{2k}-1)B_{2k}}
{(2k)!(s+4m-2k)!}.
\]

Separating the even and odd indices in this finite sum gives

\[
\begin{aligned}
d_{m,s}
={}&\frac{s+4m-3}{2(s+4m-1)!}\\
&+\sum_{j=1}^{m-1}
\left[
\frac{2(2^{4j}-1)B_{4j}}
{(4j)!(s+4(m-j))!}
+
\frac{2(2^{4j+2}-1)B_{4j+2}}
{(4j+2)!(s+4(m-j)-2)!}
\right].
\end{aligned}
\]

Since \(B_{4j}<0\) and \(B_{4j+2}>0\), define

\[
P_{j,m,s}=
\frac{2(2^{4j+2}-1)|B_{4j+2}|}
{(4j+2)!(s+4(m-j)-2)!}>0
\]

and

\[
Q_{j,m,s}=
\frac{(2^{4j}-1)(4j+1)(4j+2)|B_{4j}|}
{(2^{4j+2}-1)(s+4(m-j)-1)(s+4(m-j))|B_{4j+2}|}.
\]

Then

\[
d_{m,s}=
\frac{s+4m-3}{2(s+4m-1)!}
+\sum_{j=1}^{m-1}P_{j,m,s}(1-Q_{j,m,s}).
\]

This identity also covers m = 1, when the paired sum is empty.

## 5. Positivity of every Bernoulli pair

Lemma 2.2, inequality (21), of the source paper states, for integer v >= 2,

\[
\frac{|B_{2v}|}{|B_{2v+2}|}
<
\frac{(2^{2v+2}-1)(\pi^2+1)}
{(2^{2v}-1)(2v+1)(2v+2)}.
\]

Set v = 2j. It follows that

\[
\frac{(2^{4j}-1)(4j+1)(4j+2)|B_{4j}|}
{(2^{4j+2}-1)|B_{4j+2}|}
<\pi^2+1.
\]

For s >= 0 and m-j >= 1,

\[
(s+4(m-j)-1)(s+4(m-j))\geq 3\cdot4=12.
\]

Consequently,

\[
0<Q_{j,m,s}<\frac{\pi^2+1}{12}<1,
\]

where the final inequality follows from \(\pi^2<11\).

Thus every paired contribution is strictly positive:

\[
P_{j,m,s}(1-Q_{j,m,s})>0.
\]

The unpaired term is also strictly positive:

\[
\frac{s+4m-3}{2(s+4m-1)!}>0.
\]

Hence

\[
\boxed{d_{m,s}>0\quad(m\geq1,\ s\geq0).}
\]

For m = 1 this conclusion follows directly from the unpaired term.

Therefore

\[
\boxed{\mu_m(t)>0\quad(t>0).}
\]

## 6. Strict complete monotonicity

We have

\[
M_m(x)=\int_0^\infty
\frac{\mu_m(t)}{1+e^t}e^{-xt}\,dt.
\]

For fixed m, the defining expression for the kernel shows that

\[
\frac{\mu_m(t)}{1+e^t}=O(1+t^{4m-3})
\qquad(t\to\infty).
\]

For any compact interval \(x\in[a,b]\subset(0,\infty)\), the
integrand after \(r\) differentiations is dominated by an integrable
function of the form
\[
C(1+t^{r+4m-3})e^{-at},
\]
where \(C>0\). Indeed, \(\mu_m(t)/(1+e^t)\) is bounded near zero
and has at most polynomial growth of degree \(4m-3\) at infinity.
Hence differentiation under the integral sign is justified for
every integer \(r\geq0\).

We obtain

\[
(-1)^rM_m^{(r)}(x)=
\int_0^\infty
\frac{t^r\mu_m(t)}{1+e^t}e^{-xt}\,dt.
\]

Every factor in the integrand is positive for t > 0. Therefore

\[
\boxed{
(-1)^rM_m^{(r)}(x)>0,
\quad x>0,\quad r=0,1,2,\ldots.
}
\]

This proves that \(M_m\) is strictly completely monotonic.

## 7. Exact computational checks

The following project scripts provide independent exact-arithmetic checks:

- `verify_kernel_coefficients.py`: checks low-degree cancellation and the first surviving coefficient for m = 1,...,8.
- `verify_tail_coefficients.py`: checks selected tail coefficients using exact rational arithmetic.
- `verify_pairwise_formula.py`: checks the normalized coefficient identity for selected indices.
- `verify_paired_decomposition.py`: compares the direct, paper, and paired coefficient expressions for m = 1,...,8 and s = 0,...,20.

These finite computational checks support the algebraic derivation; they are not substitutes for the all-index analytical inequalities proved above.

## 8. Kernel visualizations

The following figures illustrate the behavior of the positive kernel
\\(\\mu_m(t)\\) for \\(m=1,2,3,4\\).

![Positive kernel on a logarithmic scale](positive_kernel_log_scale.png)

*Figure 1. The logarithm of the positive kernel \\(\\mu_m(t)\\).*

![Scaled positive kernel](positive_kernel_scaled.png)

*Figure 2. The scaled kernel \\(\\mu_m(t)/t^{4m-1}\\), illustrating its
behavior near the origin.*

These plots provide numerical illustrations of the kernel behavior.
The proof of positivity for every \\(t>0\\) and every positive integer
\\(m\\) is established analytically in Sections 4 and 5, independently
of the finite plotted ranges.

## Conclusion

The positivity of the kernel and its Laplace integral representation establish the strict complete monotonicity asserted in Lemma 2.4.

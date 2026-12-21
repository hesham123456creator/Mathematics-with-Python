/# Theorem 3 — Mathematical and Numerical Verification

## 1. Source

Mahmoud, M. and Almuashi, H. (2022).

"An Approximation Formula for Nielsen's Beta Function Involving the Trigamma Function."

*Mathematics*, 10, 4729.

https://doi.org/10.3390/math10244729

Theorem 3, equation (16), and its accompanying proof.

## 2. Statement of Theorem 3

Define

\[
F(s)=
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s),
\]

where \(\beta(s)\) is Nielsen's beta function and \(\psi'(s)\)
is the trigamma function.

Set

\[
\boxed{\sigma(s)=s^5F(s),\qquad s>0.}
\]

Theorem 3 states that \(\sigma\) is strictly increasing
on \((0,\infty)\), and

\[
\boxed{
0<\sigma(s)<\frac{49}{120},
\qquad s>0.
}
\]

The endpoint limits are

\[
\lim_{s\to0^+}\sigma(s)=0,
\qquad
\lim_{s\to\infty}\sigma(s)=\frac{49}{120}.
\]

## 3. Laplace Representation of the Derivative

The paper establishes the representation

\[
\boxed{
\sigma'(s)=
s^4\int_0^\infty e^{-st}K(t)\,dt,
}
\]

where

\[
K(t)=
\frac{m(t)e^{-3t/2}}{27(e^{2t}-1)^2}.
\]

The auxiliary function is

\[
\begin{aligned}
m(t)={}&-27e^{5t/2}t^2
-54e^{7t/2}t^2
-27e^{9t/2}t^2\\
&+90e^{3t/2}t
+135e^{5t/2}t
-207e^{7t/2}t
-27e^{9t/2}t\\
&+9e^{11t/2}t
-6e^{2t}t
+3e^{4t}t+3t\\
&+208e^{3t/2}
-216e^{5t/2}
-200e^{7t/2}
+216e^{9t/2}\\
&-8e^{11t/2}
-16e^{2t}+8e^{4t}+8.
\end{aligned}
\]

The central analytical task is to prove

\[
m(t)>0,\qquad t>0.
\]

Since the remaining factors in \(K(t)\) are positive,

\[
K(t)>0,\qquad t>0.
\]

Consequently,

\[
\sigma'(s)>0,\qquad s>0.
\]

## 4. Exact Taylor Expansion of \(m(t)\)

The exponential representation gives an entire Taylor series

\[
m(t)=\sum_{r=7}^{\infty}c_rt^r.
\]

The first twenty coefficients are

\[
c_r>0,\qquad 7\leq r\leq26.
\]

The exact symbolic calculations give:

| Power | Exact coefficient |
|---:|---:|
| \(t^7\) | \(153/160\) |
| \(t^8\) | \(3473/1120\) |
| \(t^9\) | \(23563/4480\) |
| \(t^{10}\) | \(3304163/537600\) |
| \(t^{11}\) | \(23771543/4300800\) |
| \(t^{12}\) | \(72073021/17740800\) |
| \(t^{13}\) | \(719523341/283852800\) |
| \(t^{14}\) | \(38836308383/28178841600\) |
| \(t^{15}\) | \(16503914196013/24797380608000\) |
| \(t^{16}\) | \(7182473003897/24797380608000\) |
| \(t^{17}\) | \(11397477274003/99189522432000\) |
| \(t^{18}\) | \(10183224174059897/242815950913536000\) |
| \(t^{19}\) | \(27562668794800823/1942527607308288000\) |
| \(t^{20}\) | \(1239688163864594033/276810184041431040000\) |
| \(t^{21}\) | \(2568895942714902679/1937671288290017280000\) |
| \(t^{22}\) | \(428947480570000501/1159966485506949120000\) |
| \(t^{23}\) | \(35494192493938036189/363765489854979244032000\) |
| \(t^{24}\) | \(122689699708378183999/5019963759998713567641600\) |
| \(t^{25}\) | \(1625663466842958699257/278886875555484087091200000\) |
| \(t^{26}\) | \(623698635091326968990549/469868607935879589931253760000\) |

All twenty coefficients have been verified exactly using SymPy rational arithmetic.

## 5. General Taylor Coefficient

For every integer \(r\geq27\), the paper's general
coefficient formula is

\[
\boxed{
c_r=\frac{V(r)}{40425\,2^{r+2}r!},
}
\]

where

\[
\begin{aligned}
V(r)={}&
-698544r^2 5^r
-712800r^2 7^r
-215600r^2 9^r\\
&+9430344r5^r
-8850600r7^r
+121275r8^r\\
&-754600r9^r
+264600r11^r\\
&-121275r4^{r+1}
+1078000r3^{r+2}\\
&+11211200\,3^{r+1}
-117600\,11^{r+1}\\
&-1397088\,5^{r+2}
-660000\,7^{r+2}\\
&+431200\,9^{r+2}
-40425\,4^{r+3}
+40425\,2^{3r+5}.
\end{aligned}
\]

The symbolic verification program independently derives
this expression from the exponential representation of
\(m(t)\) and verifies the identity exactly.

Because the denominator of \(c_r\) is positive, it remains
to establish

\[
V(r)>0,\qquad r\geq27.
\]

## 6. Analytical Positivity of \(V(r)\)

Introduce the polynomials

\[
P(r)=264600r-1293600,
\]

\[
Q(r)=36976r^2+14999r+793800,
\]

and

\[
A_4(r)=485100r+2587200,
\]

\[
A_9(r)=215600r^2+754600r-34927200,
\]

\[
A_5(r)=698544r^2-9430344r+34927200,
\]

\[
A_7(r)=712800r^2+8850600r+32340000.
\]

Define

\[
\begin{aligned}
L_1(r)={}&11^rP(r)-4^rA_4(r)-9^rA_9(r)\\
&-5^rA_5(r)-7^rA_7(r),
\end{aligned}
\]

and

\[
L_2(r)=
11^rP(r)
-9^r\left(A_4(r)+A_9(r)+A_5(r)+A_7(r)\right).
\]

### 6.1 First comparison

Exact algebra gives

\[
\begin{aligned}
V(r)-L_1(r)
=40425\big[&
32\,2^{3r}
+240r\,3^r\\
&+832\,3^r
+3r\,8^r
\big].
\end{aligned}
\]

Every term on the right-hand side is positive for \(r\geq27\).

Therefore,

\[
V(r)>L_1(r).
\]

### 6.2 Second comparison

Exact algebra also gives

\[
\begin{aligned}
L_1(r)-L_2(r)
={}&(9^r-4^r)A_4(r)\\
&+(9^r-5^r)A_5(r)\\
&+(9^r-7^r)A_7(r).
\end{aligned}
\]

For \(r\geq27\), the three exponential differences
are positive.

The polynomials \(A_4,A_5,A_7\) are positive on this
interval. This follows by checking their values and
derivatives at \(r=27\), together with their nonnegative
second derivatives.

Hence

\[
L_1(r)>L_2(r).
\]

### 6.3 Reduction to an exponential inequality

The exact identity

\[
A_4(r)+A_9(r)+A_5(r)+A_7(r)=44Q(r)
\]

gives

\[
L_2(r)=11^rP(r)-44Q(r)9^r.
\]

For \(r\geq27\), \(P(r)>0\). Thus \(L_2(r)>0\)
is equivalent to

\[
\boxed{
\left(\frac{11}{9}\right)^r
>
\frac{44Q(r)}{P(r)}.
}
\]

### 6.4 Induction

Set

\[
R(r)=\frac{44Q(r)}{P(r)}.
\]

At the initial point,

\[
\left(\frac{11}{9}\right)^{27}-R(27)
=
13.71539051194273974283504\ldots>0.
\]

For the induction step, exact algebra gives

\[
\frac{11}{9}R(r)-R(r+1)
=
\frac{11\varepsilon(r)}
{33075(9r-44)(9r-35)},
\]

where

\[
\begin{aligned}
\varepsilon(r)={}&
5161745790
+604101173(r-27)\\
&+24298807(r-27)^2
+332784(r-27)^3.
\end{aligned}
\]

All coefficients of this polynomial in \(r-27\) are
strictly positive.

Also,

\[
9r-44>0,\qquad 9r-35>0
\]

for every \(r\geq27\).

Therefore,

\[
\frac{11}{9}R(r)>R(r+1).
\]

Suppose

\[
\left(\frac{11}{9}\right)^r>R(r).
\]

Multiplying by \(11/9\) yields

\[
\left(\frac{11}{9}\right)^{r+1}
>
\frac{11}{9}R(r)>R(r+1).
\]

By mathematical induction,

\[
\boxed{
\left(\frac{11}{9}\right)^r>R(r),
\qquad r\geq27.
}
\]

It follows that \(L_2(r)>0\).

Combining the three comparisons,

\[
V(r)>L_1(r)>L_2(r)>0.
\]

Consequently,

\[
\boxed{V(r)>0,\qquad r\geq27.}
\]

## 7. Positivity of the Auxiliary Function

We have established:

- \(c_r>0\) for \(7\leq r\leq26\).
- \(c_r>0\) for every integer \(r\geq27\).

Thus all coefficients in the Taylor expansion of \(m(t)\)
are strictly positive.

Since \(m(t)\) is a finite sum of exponential functions
multiplied by polynomials, its Taylor series converges
for every real \(t\).

Therefore, for \(t>0\),

\[
m(t)=\sum_{r=7}^{\infty}c_rt^r>0.
\]

Hence

\[
\boxed{m(t)>0,\qquad t>0.}
\]

The Laplace kernel consequently satisfies

\[
\boxed{K(t)>0,\qquad t>0.}
\]

## 8. Kernel Endpoint Behavior

The kernel has the following exact expansion near the origin:

\[
K(t)=
\frac{17}{1920}t^5
-\frac{551}{241920}t^6
-\frac{11}{21504}t^7
-\frac{3709}{19353600}t^8
+O(t^9).
\]

In particular,

\[
K(t)\sim\frac{17}{1920}t^5
\qquad(t\to0^+).
\]

At infinity, the exact limits are

\[
\lim_{t\to\infty}\frac{K(t)}{t}=\frac13
\]

and

\[
\lim_{t\to\infty}
\left(K(t)-\frac{t}{3}\right)
=-\frac8{27}.
\]

Thus

\[
K(t)=\frac{t}{3}-\frac8{27}+o(1)
\qquad(t\to\infty).
\]

These endpoint estimates show that

\[
\int_0^\infty e^{-st}K(t)\,dt
\]

is finite for every \(s>0\).

Since \(K(t)>0\), the Laplace representation gives

\[
\sigma'(s)
=s^4\int_0^\infty e^{-st}K(t)\,dt>0.
\]

Therefore,

\[
\boxed{\sigma'(s)>0,\qquad s>0.}
\]

This establishes strict monotonicity.

## 9. Endpoint Limits of \(\sigma(s)\)

At the origin, the symbolic expansions give

\[
\sigma(s)=
\frac{s^3}{9}
-\frac{2s^4}{27}
+O(s^5).
\]

Therefore,

\[
\boxed{\lim_{s\to0^+}\sigma(s)=0.}
\]

Using the asymptotic expansions

\[
\psi'(s)=
\frac1s+\frac1{2s^2}+\frac1{6s^3}
-\frac1{30s^5}+O(s^{-7})
\]

and

\[
\beta(s)=
\frac1{2s}+\frac1{4s^2}
-\frac1{8s^4}+O(s^{-6}),
\]

the limit at infinity is

\[
\boxed{
\lim_{s\to\infty}\sigma(s)=\frac{49}{120}.
}
\]

Because \(\sigma\) is strictly increasing and has these
endpoint limits,

\[
\boxed{
0<\sigma(s)<\frac{49}{120},
\qquad s>0.
}
\]

Both bounds are sharp as limiting bounds.

This completes the analytical proof of Theorem 3.

## 10. Improved Double Inequality for Nielsen's Beta Function

Recall that

\[
\sigma(s)=
s^5\left[
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s)
\right].
\]

The established bounds imply

\[
0<
\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
-\psi'(s)-2\beta(s)
<
\frac{49}{120s^5}.
\]

Dividing by \(2\) and rearranging yields

\[
\boxed{
\begin{aligned}
&\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s)-\frac{49}{240s^5}\\
&\hspace{1cm}<\beta(s)\\
&\hspace{1cm}<
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s),
\end{aligned}
\qquad s>0.
}
\]

Equivalently, the upper bound is

\[
\beta(s)<
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac12\psi'(s).
\]

The lower bound improves the approximation estimate
by an explicit term of order \(s^{-5}\).

## 11. High-Precision Numerical Verification

The Python verification program uses mpmath with
80 decimal digits of working precision.

### 11.1 Positivity of \(m(t)\) and \(K(t)\)

| \(t\) | \(m(t)\) | \(K(t)\) |
|---:|---:|---:|
| 0.01 | \(9.8779109021057\times10^{-15}\) | \(8.8313391999376\times10^{-13}\) |
| 0.05 | \(8.7909981324475\times10^{-10}\) | \(2.7309327609535\times10^{-9}\) |
| 0.1 | \(1.3256774333391\times10^{-7}\) | \(8.6211236340573\times10^{-8}\) |
| 0.5 | \(0.039968334881396\) | \(0.00023683322854145\) |
| 1 | \(30.098261384478\) | \(0.0060934397246615\) |
| 2 | \(166099.96909774\) | \(0.10661608762852\) |
| 5 | \(28853676140829\) | \(1.2183682448181\) |
| 8 | \(8.1504744308318\times10^{20}\) | \(2.3488864314158\) |

All eight numerical tests are positive.

### 11.2 Laplace representation

The direct numerical derivative and the Laplace integral
were compared at five positive values of \(s\).

| \(s\) | Absolute difference |
|---:|---:|
| 0.5 | \(3.1139549424\times10^{-74}\) |
| 1 | \(2.37552544744\times10^{-73}\) |
| 2 | \(8.64180327951\times10^{-73}\) |
| 5 | \(3.97310088471\times10^{-73}\) |
| 10 | \(3.8910249123\times10^{-75}\) |

These results provide high-precision numerical consistency
checks of the Laplace representation. They do not replace
its analytical proof.

### 11.3 Monotonicity and sharp bounds

The computed values of \(\sigma(s)\) were:

| \(s\) | \(\sigma(s)\) |
|---:|---:|
| 0.05 | 0.000013370851726274305637 |
| 0.1 | 0.00010221481775216211316 |
| 0.25 | 0.0013581020220538327829 |
| 0.5 | 0.0080293274749643995454 |
| 1 | 0.03543823869854961136 |
| 2 | 0.10448179764563478797 |
| 5 | 0.23434636031796284976 |
| 10 | 0.31117045954869289644 |
| 20 | 0.35737213712913089228 |
| 50 | 0.38741843537494721455 |
| 100 | 0.39779120424475249129 |

Every sampled value satisfies

\[
0<\sigma(s)<\frac{49}{120}.
\]

The sampled values are also strictly increasing.

These numerical tests illustrate the theorem; the proof
of monotonicity and the sharp bounds is analytical.

## 12. Graphical Verification

The Python program generates two figures.

### Graph 1 — Positivity of the auxiliary function

File:

`theorem_3_m_positive.png`

This graph illustrates \(m(t)>0\) over the selected
positive interval.

### Graph 2 — Strict increase of the scaled remainder

File:

`theorem_3_sigma_increasing.png`

This graph illustrates the strict increase of \(\sigma(s)\)
and its approach to the limiting value \(49/120\).

The graphs are numerical illustrations. The all-coefficient
argument and Laplace representation establish the global
mathematical results.

## 13. Reproducibility

The accompanying program is

`verify_theorem_3.py`.

Run from the repository root:

```bash
python special_functions/nielsen_beta_2022/theorem_3/verify_theorem_3.py

python special_functions/nielsen_beta_2022/theorem_3/verify_theorem_3.py
```

## 14. Final Verification Status

**Exact initial Taylor coefficients:** PASS.

**General coefficient formula:** PASS.

**Positivity certificates for V(r):** PASS.

**Induction base case:** PASS.

**Induction step:** PASS.

**Analytical positivity of m(t):** PASS.

**Kernel endpoint analysis:** PASS.

**Endpoint limits of sigma(s):** PASS.

**High-precision positivity checks:** PASS.

**Numerical Laplace representation:** PASS.

**Numerical monotonicity and bounds:** PASS.

**Graph generation:** PASS.

### Final conclusion

Theorem 3 is established analytically using the positive Taylor coefficients of the auxiliary function, the exact coefficient inequalities, the induction argument, and the positive Laplace kernel.

Therefore,

\[
\boxed{
\sigma'(s)>0,\qquad
0<\sigma(s)<\frac{49}{120},
\qquad s>0.
}
\]

The numerical computations provide independent consistency checks and reproducibility.

Theorem 3 is mathematically verified with respect to the Laplace representation stated in the original paper.

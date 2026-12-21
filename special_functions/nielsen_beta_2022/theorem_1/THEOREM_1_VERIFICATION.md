# Theorem 1 — Complete Monotonicity Verification

## 1. Objective

We independently verify Theorem 1 from the 2022 paper on Nielsen's beta function.

The function is

\[
H(s)=2\beta(s)
-\frac{2(6s^2+12s+5)}{3s^2(2s+3)}
+\frac{49}{120s^5}+\psi'(s),\qquad s>0.
\]

The objective is to establish strict complete monotonicity:

\[
(-1)^n H^{(n)}(s)>0,
\qquad s>0,\quad n=0,1,2,\ldots
\]

## 2. Laplace representation

The representation used in the proof is

\[
H(s)=\int_0^\infty e^{-st}K(t)\,dt,
\]

where

\[
K(t)=
\frac{h(t)e^{-3t/2}}{8640(e^{2t}-1)}
\]

and

\[
\begin{aligned}
h(t)={}&-147e^{3t/2}t^4+147e^{7t/2}t^4\\
&+9600e^{3t/2}t+8640e^{5t/2}t\\
&-960e^{7t/2}t+16640e^{3t/2}\\
&-17280e^{5t/2}+640e^{7t/2}\\
&-640e^{2t}+640.
\end{aligned}
\]

## 3. Positivity of h(t)

The Taylor expansion at the origin is

\[
\begin{aligned}
h(t)={}&153t^6+\frac{10159}{28}t^7
+\frac{25283}{56}t^8\\
&+\frac{747299}{1920}t^9
+\frac{290803}{1120}t^{10}\\
&+\frac{50455445}{354816}t^{11}
+O(t^{12}).
\end{aligned}
\]

The coefficients of degrees zero through five vanish exactly.

For the infinite tail, the coefficient formula is

\[
\begin{aligned}
U(r)={}&1512\left(
189(r-5)^5r-35^4r
-5(3r-7)7^r+70(5r+13)3^r
\right)\\
&-(2401\,3^r-81\,7^r)(r-3)(r-2)(r-1)r.
\end{aligned}
\]

For integers \(r\geq11\), the lower bound established in the verification is

\[
U(r)>3^rA(r)+5^rB(r),
\]

where

\[
A(r)=1428840+520440r-25520r^2
+13920r^3-2320r^4
\]

and

\[
B(r)=285768r-1481760.
\]

Define

\[
P(r)=2320r^4-13920r^3+25520r^2
-520440r-1428840
\]

and \(R(r)=P(r)/B(r)\).

The induction inequality

\[
R(r)<\left(\frac53\right)^r,\qquad r\geq11
\]

was checked using the exact difference

\[
\frac53R(r)-R(r+1)
=
\frac{5Q(r)}
{3969(27r-140)(27r-113)},
\]

where

\[
\begin{aligned}
Q(r)={}&3132(r-11)^5+126266(r-11)^4\\
&+2004712(r-11)^3+15048292(r-11)^2\\
&+47492336(r-11)+25456347.
\end{aligned}
\]

All coefficients of Q are positive, and the base case was verified exactly.

The separate comparison \(U(r)>3^rA(r)+5^rB(r)\) was audited by writing

\[
D(r)=U(r)-3^rA(r)-5^rB(r).
\]

For \(r\geq12\), put \(x=r-12\). The polynomial \(C(r)\) satisfies

\[
C(x+12)=81x^4+3402x^3+53379x^2+348138x+743040>0.
\]

Furthermore,

\[
\begin{aligned}
P_6(x+12)={}&285768x^6+13431096x^5
+260048880x^4\\
&+2660500080x^3+15192855720x^2\\
&+43701695856x+30407493312>0.
\end{aligned}
\]

Since \(B(r)>0\) for \(r\geq12\), consider

\[
q(r)=\frac{(7^r-3^r)C(r)}{5^rB(r)}
=\left(\frac75\right)^r
\left(1-\left(\frac37\right)^r\right)
\frac{C(r)}{B(r)}.
\]

Direct differentiation gives

\[
\left(\frac{C(r)}{B(r)}\right)'
=
\frac{3(81r^4-884r^3+2817r^2-3080r+22400)}
{392(27r-140)^2}.
\]

With \(r=x+12\), the polynomial in the numerator becomes

\[
243x^4+9012x^3+122931x^2+727536x+1629456,
\]

which is positive for \(x\geq0\). Hence \(C(r)/B(r)\) is strictly increasing on \([12,\infty)\). The other two factors in \(q(r)\) are also positive and strictly increasing there. Therefore \(q(r)\) is strictly increasing.

At the initial point,

\[
q(12)=\frac{238060999072}{11005859375}>1.
\]

It follows that

\[
(7^r-3^r)C(r)>5^rB(r),\qquad r\geq12.
\]

Using the exact decomposition

\[
D(r)=(7^r-3^r)C(r)-5^rB(r)+P_6(r),
\]

we conclude that \(D(r)>0\) for \(r\geq12\).

The exceptional case was checked exactly:

\[
D(11)=798614859917808>0.
\]

Consequently, all coefficients in the infinite tail are positive. Together with the positive coefficients of degrees six through ten, this establishes

\[
\boxed{h(t)>0\quad(t>0).}
\]

## 4. Endpoint behavior of the Laplace kernel

At the origin, exact symbolic expansion gives

\[
\boxed{
K(t)=\frac{17}{1920}t^5
-\frac{551}{483840}t^6+O(t^7).
}
\]

In particular, \(K(t)=O(t^5)\) as \(t\to0^+\).

At infinity,

\[
\lim_{t\to\infty}
\frac{h(t)}{e^{7t/2}t^4}=147
\]

and

\[
\boxed{
\lim_{t\to\infty}\frac{K(t)}{t^4}
=\frac{49}{2880}.
}
\]

Thus \(K(t)=O(t^4)\) as \(t\to\infty\).

## 5. Convergence and differentiation

For every \(s>0\) and integer \(n\geq0\),

\[
\int_0^\infty t^ne^{-st}K(t)\,dt<\infty.
\]

Near zero, the integrand is \(O(t^{n+5})\). At infinity, it is \(O(t^{n+4}e^{-st})\).

On a neighborhood of any fixed \(s_0>0\), the derivatives of the integrand are dominated by an integrable function of the form

\[
t^ne^{-s_0t/2}K(t).
\]

The dominated convergence theorem therefore justifies differentiation under the integral sign at every order:

\[
H^{(n)}(s)=
(-1)^n\int_0^\infty t^ne^{-st}K(t)\,dt.
\]

Since \(K(t)>0\) for \(t>0\),

\[
\boxed{
(-1)^nH^{(n)}(s)>0
\quad(s>0,\ n\geq0).
}
\]

Hence H is strictly completely monotonic on \((0,\infty)\).

## 6. Numerical and symbolic verification

The Python verification script is:

`verify_theorem_1_kernel.py`

The following checks passed:

- Exact Taylor expansion of \(h(t)\).
- Exact coefficient of \(t^5\) in the kernel.
- Exact asymptotic limit of \(h(t)\).
- Exact asymptotic limit of \(K(t)\).
- High-precision positivity checks at eight positive test points.
- Generation of both graphs.

## 7. Graphs

### Positivity of h(t)

![Positivity of h(t)](theorem_1_h_positive.png)

### Positivity of the Laplace kernel

![Positivity of K(t)](theorem_1_kernel_positive.png)

The graphs illustrate the positive behavior on the plotted interval. The proof of positivity for all positive t comes from the coefficient argument, not from numerical plotting.

## 8. Final conclusion

Subject to the stated Laplace representation, the exact coefficient argument and endpoint estimates establish

\[
\boxed{
H\text{ is strictly completely monotonic on }(0,\infty).
}
\]

The symbolic and numerical checks are recorded in the accompanying Python script.


## 9. Reference

Mahmoud, M.; Almuashi, H. (2022). An Approximation Formula for Nielsen’s Beta Function Involving the Trigamma Function. *Mathematics*, 10, 4729. https://doi.org/10.3390/math10244729.

**Source location:** Theorem 1, equation (12), page 3; proof, page 4. The original eight-page PDF is preserved at `references/Mahmoud_Almuashi_2022.pdf`.


## Corollary 1 — Direct consequence of Theorem 1

The original paper states Corollary 1 immediately after Theorem 1
(page 4, equation (13)). It is a direct consequence and requires
no independent proof.

Since Theorem 1 establishes that \(H\) is completely monotonic,
we have \(H(s)\geq 0\) for \(s>0\). Moreover, our positivity proof
establishes \(K(t)>0\) for every \(t>0\). Consequently, its Laplace
representation gives \(H(s)>0\) for every \(s>0\).

Substituting the definition of \(H(s)\) and rearranging yields
the stronger strict inequality

\[
\boxed{
\beta(s)>
\frac{6s^2+12s+5}{3s^2(2s+3)}
-\frac{49}{240s^5}
-\frac12\psi'(s),\qquad s>0.
}
\]

Thus, Corollary 1 follows directly from Theorem 1, with strict
inequality supplied by the positivity of the Laplace kernel.

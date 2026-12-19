# Hegazy et al. (2019) — Lemma 3.1

## 1. Source

Ahmed Hegazy, Mansour Mahmoud, Ahmed Talat, and Hesham Moustafa,
"Some best approximation formulas and inequalities for the Bateman's
G-function", Journal of Computational Analysis and Applications,
Vol. 27, No. 1, 2019, pp. 118–135.

The result studied here is Lemma 3.1, formula (16).

## 2. Statement of the approximation

The lemma considers the approximation

\[
G(n)\approx
\ln\left(1+\frac{1}{n+a}\right)+\frac{b}{n(n+c)},
\]

where

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right),
\]

and

\[
a=\frac{\theta_1+\theta_2-5}{9},\qquad b=a+1,
\]

\[
c=\frac{\theta_1^2+\theta_2^2+2\theta_1+2\theta_2-21}{54},
\]

\[
\theta_1=\sqrt[3]{91+63\sqrt2},\qquad
\theta_2=\sqrt[3]{91-63\sqrt2}.
\]

Define the approximation error by

\[
\nu_n=
G(n)-\ln\left(1+\frac{1}{n+a}\right)
-\frac{b}{n(n+c)}.
\]

The paper states that \(\nu_n\to0\), with convergence speed estimated
by \(n^{-5}\).

## 3. Parameter verification

High-precision numerical values are

\[
\begin{aligned}
a&=0.2096403690747341570758709040003541\ldots,\\
b&=1.2096403690747341570758709040003541\ldots,\\
c&=0.4852043646681544444589882112844630\ldots.
\end{aligned}
\]

The three equations used in the paper's coefficient matching are

\[
a-b+1=0,
\]

\[
3a^2+9a-3b(c+2)+7=0,
\]

\[
a^3+\frac92a^2+8a+5-b(c^2+3c+4)=0.
\]

All three equations were verified to simplify to exactly zero in
SymPy.

## 4. Two-step error difference

Using the recurrence

\[
G(n)+G(n+1)=\frac{2}{n},
\]

the analysis studies

\[
\Delta_n=\nu_n-\nu_{n+2}.
\]

With \(t=1/n\), the expansion is

\[
\Delta_n=C_6t^6+C_7t^7+C_8t^8+C_9t^9+C_{10}t^{10}
+O(t^{11}),
\]

because the coefficients \(C_3,C_4,C_5\) vanish exactly.

The first coefficients are

\[
C_3=4(a-b+1),
\]

\[
C_4=-2(3a^2+9a-3bc-6b+7),
\]

\[
C_5=4(2a^3+9a^2+16a-2bc^2-6bc-8b+10).
\]

The exact symbolic calculation confirms

\[
C_3=C_4=C_5=0.
\]

Numerical values of the next coefficients are

\[
\begin{aligned}
C_6&=-3.79721779387556541084244505277\ldots,\\
C_7&=34.2442895573515502300301766440\ldots,\\
C_8&=-193.672735992087457024587634599\ldots,\\
C_9&=885.070722926539599999664271834\ldots,\\
C_{10}&=-3583.616153398130605646279410868\ldots.
\end{aligned}
\]

The compact expression for \(C_6\) was independently compared with
the direct series coefficient; the symbolic difference is exactly zero.

## 5. Asymptotic expansion of the error

Since \(\nu_n\to0\), the two-step difference gives

\[
\nu_n=\sum_{j=0}^{\infty}\Delta_{n+2j}.
\]

Writing

\[
S_p(n)=\sum_{j=0}^{\infty}(n+2j)^{-p},
\]

and applying the Euler–Maclaurin expansion gives the coefficients

\[
L=\frac{C_6}{10},
\]

\[
K=\frac{C_6}{2}+\frac{C_7}{12},
\]

\[
J=C_6+\frac{C_7}{2}+\frac{C_8}{14},
\]

\[
Q=\frac76C_7+\frac12C_8+\frac1{16}C_9.
\]

Thus the derived expansion is

\[
\boxed{
\nu_n=
\frac{L}{n^5}+\frac{K}{n^6}
+\frac{J}{n^7}+\frac{Q}{n^8}
+O(n^{-9}).
}
\]

The coefficients are

\[
\begin{aligned}
L&=-0.379721779387556541084244505277\ldots,\\
K&= 0.955081899508179813747958860615\ldots,\\
J&=-0.508839871777465797583616344946\ldots,\\
Q&=-1.567776662891528243946260891617\ldots.
\end{aligned}
\]

## 6. Numerical verification

High-precision computations confirm the successive limits

\[
n^5\nu_n\longrightarrow L,
\]

\[
n(n^5\nu_n-L)\longrightarrow K,
\]

\[
n^2\left(n^5\nu_n-L-\frac{K}{n}\right)\longrightarrow J,
\]

and

\[
n^3\left(n^5\nu_n-L-\frac{K}{n}-\frac{J}{n^2}\right)
\longrightarrow Q.
\]

The numerical values approach the predicted coefficients as \(n\)
increases.

## 7. Figures

- `lemma_3_1_asymptotic_errors.png`
- `lemma_3_1_remainder_verification.png`

These figures accompany the numerical asymptotic and remainder studies.

## 8. Proof status and remaining work

**Verified exactly:**
- The radical parameter equations.
- The cancellations \(C_3=C_4=C_5=0\).
- The symbolic expression for \(C_6\), including its independent
  comparison with the direct coefficient calculation.

**Verified numerically:**
- The high-precision values of \(C_6,\ldots,C_{10}\).
- The successive asymptotic limits for \(L,K,J,Q\).

**Remaining analytical work:**
- Present a complete, carefully justified Euler–Maclaurin argument.
- Establish explicit uniform bounds for the Taylor remainder of
  \(\Delta(t)\) on the required complex disk.
- Sum the remainder bounds along the sequence \(n+2j\).
- State the final asymptotic theorem with a fully controlled
  \(O(n^{-9})\) remainder.

Numerical agreement is supporting evidence, not a substitute for
these analytical remainder estimates.

# Hegazy et al. (2019), Lemma 3.2(2): complete monotonicity of \(L_2\)

## Statement

Let
\[
L_2(x)=\ln\left(1+\frac{1}{x-1/\sqrt3}\right)
+\frac{1-\sqrt{2/3}}{x(x+1)}-G(x),
\quad x>\sqrt{2/3},
\]
where
\[
G(x)=\psi\!\left(\frac{x+1}{2}\right)-\psi\!\left(\frac{x}{2}\right).
\]
We prove that \(L_2\) is completely monotonic on \((\sqrt{2/3},\infty)\).

## 1. Kernel representation

The source gives
\[
L_2'(x)=\int_0^\infty
\frac{e^{-(x+1)t}}{1+e^t}\nu_2(t)\,dt,
\]
where, with \(s=1/\sqrt6\),
\[
\nu_2(t)=\sum_{k=3}^{\infty}
\frac{2^{k+1}}{(k+1)!}C_2(k)t^{k+1},
\]
and
\[
C_2(k)=s^{k+1}-(s+1)^{k+1}
+(k+1)\left(s+\frac12\right).
\]

## 2. Exact coefficient sign

By the binomial theorem,
\[
C_2(k)=
-\sum_{r=0}^{k}\binom{k+1}{r}s^r
+(k+1)\left(s+\frac12\right).
\]
For \(k\ge3\), retaining the terms \(r=0,1,2\) in the positive sum gives the strict upper bound
\[
\begin{aligned}
C_2(k)
&<-1-(k+1)s-\binom{k+1}{2}s^2
 +(k+1)\left(s+\frac12\right)\\
&=-1-\frac{k(k+1)}{12}+\frac{k+1}{2}\\
&=-\frac{(k-2)(k-3)}{12}\le0.
\end{aligned}
\]
The inequality is strict also at \(k=3\), because the omitted terms \(r=3,\ldots,k\) are positive (in particular the \(r=3\) term is positive). Thus
\[
C_2(k)<0,\qquad k\ge3.
\]
Every coefficient in the series for \(\nu_2\) is negative, and therefore
\[
\boxed{\nu_2(t)<0\quad(t>0).}
\]

## 3. Complete monotonicity of \(-L_2'\)

Put
\[
q_2(t)=-\frac{e^{-t}}{1+e^t}\nu_2(t)>0.
\]
Then
\[
-L_2'(x)=\int_0^\infty e^{-xt}q_2(t)\,dt.
\]
The series begins at \(k=3\), so \(\nu_2(t)=O(t^4)\) and \(q_2(t)=O(t^4)\) as \(t\to0^+\).

For large \(t\), the exponential-series representation of \(\nu_2\) gives
\[
\nu_2(t)=O\!\left((1+t)e^{2(s+1)t}\right).
\]
Since \(e^{-t}/(1+e^t)=O(e^{-2t})\), it follows that
\[
q_2(t)=O\!\left((1+t)e^{2st}\right)
=O\!\left((1+t)e^{\sqrt{2/3}\,t}\right).
\]
Thus for \(x>\sqrt{2/3}\) and every integer \(m\ge0\), the function
\(t^m e^{-xt}q_2(t)\) is integrable. The bound is locally uniform in \(x\) on the open domain, so differentiation under the integral sign is justified:
\[
(-1)^m\frac{d^m}{dx^m}[-L_2'(x)]
=\int_0^\infty t^m e^{-xt}q_2(t)\,dt>0.
\]
Hence \(-L_2'\) is completely monotonic.

## 4. Positivity of \(L_2\)

The integral representation gives \(L_2'(x)<0\). Moreover,
\[
G(x)=x^{-1}+O(x^{-2}),
\]
\[
\ln\left(1+\frac{1}{x-1/\sqrt3}\right)
=x^{-1}+O(x^{-2}),
\]
and the rational term is \(O(x^{-2})\). Therefore
\[
\lim_{x\to\infty}L_2(x)=0.
\]
Since \(L_2\) is strictly decreasing to zero, \(L_2(x)>0\) throughout its domain. Combining this with the derivative signs proves
\[
\boxed{L_2\text{ is completely monotonic on }
(\sqrt{2/3},\infty).}
\]

## Source

Hegazy, Mahmoud, Talat and Moustafa (2019), “Some best approximation formulas and inequalities for the Bateman’s G-function,” *Journal of Computational Analysis and Applications*, 27(1), pp. 118–135, Lemma 3.2(2), printed p. 125.

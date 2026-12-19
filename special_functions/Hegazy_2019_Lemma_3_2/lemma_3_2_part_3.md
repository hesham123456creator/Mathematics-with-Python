# Hegazy et al. (2019) — Lemma 3.2(3)

## Part 3: Kernel representation and coefficient-sign analysis

### 1. Definition

The third function in Lemma 3.2 is

\[
L_3(x)=G(x)
-\ln\left(1+\frac{1}{x+\sqrt{2/3}}\right)
-\frac{1+\sqrt{2/3}}{x(x+1)},\qquad x>0.
\]

Put

\[
a=\sqrt{\frac23},\qquad s=\frac1{\sqrt6},
\qquad a=2s,\qquad b=1+a.
\]

Using the integral representation

\[
G(x)=2\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt,
\]

differentiation gives

\[
G'(x)=-2\int_0^\infty
\frac{t e^{-xt}}{1+e^{-t}}\,dt.
\]

Consequently,

\[
L_3'(x)=\int_0^\infty e^{-xt}R(t)\,dt,
\]

where

\[
R(t)=
-\frac{2t}{1+e^{-t}}
+e^{-at}-e^{-(a+1)t}
+bt(1-e^{-t}).
\]

### 2. Series kernel and exact identity

The representation used in the proof of Lemma 3.2(3) is

\[
L_3'(x)=
\int_0^\infty
\frac{e^{-(x+a+1)t}}{1+e^t}\nu_3(t)\,dt,
\]

with

\[
\nu_3(t)=\sum_{k=3}^{\infty}
\frac{2^{k+1}}{k!}C_3(k)t^{k+1},
\]

and

\[
C_3(k)=
\left(s-\frac12\right)(1+s)^k
+\frac1{k+1}
-\left(s+\frac12\right)s^k.
\]

The series summation gives

\[
\begin{aligned}
\nu_3(t)=2t\bigg\{&
\left(s-\frac12\right)
\left[e^{2(1+s)t}-1-2(1+s)t-2(1+s)^2t^2\right]\\
&+\frac{e^{2t}-1}{2t}-1-t-\frac23t^2\\
&-\left(s+\frac12\right)
\left[e^{2st}-1-2st-2s^2t^2\right]
\bigg\}.
\end{aligned}
\]

An exact SymPy calculation verified

\[
\boxed{\nu_3(t)=(1+e^t)e^{(a+1)t}R(t).}
\]

The symbolic difference between the two expressions was exactly zero.

### 3. Taylor expansion at the origin

The Taylor expansion computed with SymPy is

\[
\begin{aligned}
\nu_3(t)={}&-\frac{2\sqrt6}{27}t^4\\
&-\left(\frac{2\sqrt6}{27}+\frac1{15}\right)t^5\\
&-\left(\frac{4\sqrt6}{81}+\frac1{15}\right)t^6\\
&-\left(\frac{2\sqrt6}{81}+\frac{358}{8505}\right)t^7\\
&-\left(\frac{29\sqrt6}{2835}+\frac{169}{8505}\right)t^8\\
&-\left(\frac{31\sqrt6}{8505}+\frac{157}{20412}\right)t^9
+O(t^{10}).
\end{aligned}
\]

All six displayed coefficients were checked by SymPy and have sign \(-1\). In particular,

\[
\nu_3(t)=-\frac{2\sqrt6}{27}t^4+O(t^5),
\]

so \(\nu_3(t)<0\) for all sufficiently small positive \(t\).

### 4. Proof that \(C_3(k)<0\)

For \(k\geq3\), the binomial theorem gives the strict inequality

\[
(1+s)^k>
1+ks+\frac{k(k-1)}2s^2,
\qquad s=\frac1{\sqrt6}.
\]

Since \(s-\frac12<0\), multiplication reverses the inequality. Also,

\[
-\left(s+\frac12\right)s^k<0.
\]

It follows that

\[
C_3(k)<
\left(s-\frac12\right)
\left(1+ks+\frac{k(k-1)}2s^2\right)
+\frac1{k+1}.
\]

Exact symbolic simplification gives

\[
C_3(k)<
\frac{(k-3)P(k)}{72(k+1)},
\]

where

\[
P(k)=(\sqrt6-3)k^2
+(3-3\sqrt6)k-(12+4\sqrt6).
\]

Since \(\sqrt6<3\), all three coefficients of \(P(k)\) are strictly negative. Thus \(P(k)<0\) for \(k\geq3\).

For \(k>3\), the displayed upper bound is strictly negative. For \(k=3\), the binomial estimate is strict, so \(C_3(3)<0\) as well. Therefore,

\[
\boxed{C_3(k)<0\quad\text{for every integer }k\geq3.}
\]

### 5. Absolute convergence

For \(k\geq3\),

\[
|C_3(k)|\leq
\left(\frac12-s\right)(1+s)^k
+\frac1{k+1}
+\left(s+\frac12\right)s^k.
\]

For each fixed \(t>0\), the absolute series is therefore bounded by a finite linear combination of exponential series with arguments \(2(1+s)t\), \(2t\), and \(2st\). Each converges.

Hence the defining series for \(\nu_3(t)\) converges absolutely for every \(t>0\).

Because every term has a strictly negative coefficient and \(t>0\),

\[
\boxed{\nu_3(t)<0\quad(t>0).}
\]

### 6. Numerical graph

The script `verify_lemma_3_2_part_3.py` plots the series-summed expression on \(0.01\leq t\leq2\).

The generated file is

`lemma_3_2_part3_kernel.png`

The numerical sampling used 1500 points and reported:

- Maximum sampled value: approximately \(-1.83943654\times10^{-9}\).
- Minimum sampled value: approximately \(-67.57724994\).
- All sampled values were strictly negative.

The graph is an illustration and numerical consistency check; the global sign conclusion above follows from the analytical coefficient argument, not from sampling.

### 7. Remaining work

The following steps are still required before declaring the complete-monotonicity proof finished:

1. Justify the Laplace-integral representation involving \(\nu_3(t)\), including the interchange of the infinite series and the integral.
2. Establish the required integrability and differentiation conditions.
3. Deduce complete monotonicity of \(-L_3'(x)\).
4. Establish \(L_3(x)>0\), using the limit at infinity and the sign of its derivative.
5. Conclude complete monotonicity of \(L_3\).

**Status:** The exact kernel identity, Taylor expansion, coefficient-sign argument, and pointwise absolute convergence of the defining series have been verified. The Laplace-integral justification and final complete-monotonicity conclusion remain pending.

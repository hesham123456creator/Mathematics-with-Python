# Hegazy et al. (2019), Lemma 3.2(1): complete monotonicity of \(L_1\)

## Statement

Let
\[
G(x)=\psi\!\left(\frac{x+1}{2}\right)-\psi\!\left(\frac{x}{2}\right),
\quad
L_1(x)=\ln\left(1+\frac1{x+a}\right)
+\frac{a+1}{x(x+c)}-G(x).
\]
Here \(a,c\) are the parameters in equation (17) of Hegazy et al. (2019). We prove that \(L_1\) is completely monotonic on \((0,\infty)\).

## 1. Kernel representation

The source gives
\[
L_1'(x)=\int_0^\infty
\frac{e^{-(x+a+1)t}}{1+e^t}\nu_1(t)\,dt,
\]
where
\[
\nu_1(t)=\sum_{k=0}^\infty\frac{N_k}{k!}t^{k+1},
\]
and
\[
N_k=(a+2)^kC_1(k)-\frac{a+1}{c}(a+1)^k-\frac{2^{k+1}}{k+1},
\]
with
\[
C_1(k)=2-\frac{a+1}{c}
+\frac{a+1}{c}\left[
\left(\frac{a+1-c}{a+2}\right)^k+
\left(\frac{a+2-c}{a+2}\right)^k
\right].
\]

## 2. Exact algebraic reduction

Set
\[
\theta_1=\sqrt[3]{91+63\sqrt2},\quad
\theta_2=\sqrt[3]{91-63\sqrt2},\quad
u=\theta_1+\theta_2.
\]
Then \(\theta_1\theta_2=7\), so
\[
P(u):=u^3-21u-182=0.
\]
The parameters reduce to
\[
a=\frac{u-5}{9},\qquad a+1=\frac{u+4}{9},\qquad
c=\frac{u^2+2u-35}{54}.
\]
Exact reduction modulo \(P\) yields
\[
N_0=N_1=0,\quad N_2=\frac{P(u)}{243},\quad
N_3=-\frac{(u^2-10u-218)P(u)}{13122},
\]
and
\[
N_4=-\frac{35u^2+190u-1123}{2430},
\]
\[
N_5=-\frac{167u^2+382u-3871}{1458},
\]
\[
N_6=-\frac{19915u^2+14798u-329243}{40824}.
\]
Thus \(N_0=N_1=N_2=N_3=0\).

## 3. Rational sign certification

Exact rational endpoint evaluations give
\[
P(172/25)=-12802/15625<0,\qquad
P(689/100)=392769/1000000>0.
\]
Since \(P'(u)=3u^2-21>0\) on this interval,
\[
6.88<u<6.89.
\]
The three quadratic numerators in \(N_4,N_5,N_6\) are increasing for \(u>6.88\), and their values at \(u=6.88\) are respectively
\[
230113/125,\quad 4163753/625,\quad 89403977/125,
\]
all positive. Therefore \(N_4,N_5,N_6<0\).

Let
\[
r_1=\frac{a+1-c}{a+2},\qquad r_2=\frac{a+2-c}{a+2}.
\]
Rational interval arithmetic over \(6.88<u<6.89\) gives
\[
0.327031171443<r_1<0.329020791415,
\]
\[
0.779519859226<r_2<0.781737089202,
\]
and
\[
-0.068073720326<C_1(7)<-0.038870966564.
\]
Thus \(0<r_1,r_2<1\), and \(C_1(k)\) is strictly decreasing in \(k\). Hence
\[
C_1(k)\le C_1(7)<0,\qquad k\ge7.
\]
It follows that \(N_k<0\) for every \(k\ge7\). In summary,
\[
N_k=0\ (0\le k\le3),\qquad N_k<0\ (k\ge4),
\]
so
\[
\boxed{\nu_1(t)<0\quad(t>0).}
\]

## 4. Complete monotonicity

Define
\[
q(t)=-\frac{e^{-(a+1)t}}{1+e^t}\nu_1(t)>0.
\]
Then
\[
-L_1'(x)=\int_0^\infty e^{-xt}q(t)\,dt.
\]
The coefficient cancellations imply \(\nu_1(t)=O(t^5)\) at zero, hence \(q(t)=O(t^5)\). From the closed form
\[
\begin{aligned}
\nu_1(t)={}&t\left[
\left(2-\frac{a+1}{c}\right)e^{(a+2)t}
+\frac{a+1}{c}\left(e^{(a+1-c)t}
+e^{(a+2-c)t}-e^{(a+1)t}\right)\right]\\
&-(e^{2t}-1),
\end{aligned}
\]
one obtains \(q(t)=O(t)\) at infinity (the term with largest exponential growth after multiplication by \(e^{-(a+1)t}/(1+e^t)\) is \(O(t)\); the remaining exponential terms decay). Thus \(t^m e^{-xt}q(t)\) is integrable for every \(x>0\) and integer \(m\ge0\). Differentiation under the integral sign is justified locally uniformly in \(x>0\), giving
\[
(-1)^m\frac{d^m}{dx^m}[-L_1'(x)]
=\int_0^\infty t^m e^{-xt}q(t)\,dt>0.
\]
Therefore \(-L_1'\) is completely monotonic.

Also \(L_1'(x)<0\). The standard asymptotics
\[
G(x)=x^{-1}+O(x^{-2}),\quad
\ln(1+(x+a)^{-1})=x^{-1}+O(x^{-2}),\quad
\frac{a+1}{x(x+c)}=O(x^{-2})
\]
show \(L_1(x)\to0\) as \(x\to\infty\). Since \(L_1\) is strictly decreasing to zero, \(L_1(x)>0\). For \(m\ge1\), complete monotonicity of \(-L_1'\) gives
\[
(-1)^mL_1^{(m)}(x)\ge0.
\]
Together with \(L_1>0\), this proves that \(L_1\) is completely monotonic on \((0,\infty)\).

## 5. Discrepancy in the source's printed decimal

The source prints the \(t^7\) coefficient as \(-0.243\). The exact coefficient formula gives
\[
N_6/6!=-0.02439966435660366\ldots,
\]
so the printed value appears to have a decimal-place error. The proof uses the exact coefficient formula.

## Verification status

Run `verify_lemma_3_2_part_1.py` to reproduce the exact symbolic reductions and rational interval checks. The plot is illustrative; it does not replace the analytical proof.

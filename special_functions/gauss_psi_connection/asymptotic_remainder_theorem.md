# An Explicit Asymptotic Expansion for the Gauss-Psi Remainder Bound

## 1. Definitions

Let

\[
D(z)=\sum_{n=1}^{\infty}
\frac{2H_n}{n+2}z^n,
\qquad 0<z<1,
\]

where \(H_n\) denotes the nth harmonic number.

The remainder after the first \(N\) terms is

\[
R_N(z)=\sum_{n=N+1}^{\infty}
\frac{2H_n}{n+2}z^n.
\]

For an integer \(p\geq 1\), put

\[
m=N+p+1.
\]

Define the sharper upper bound

\[
U_{\mathrm{new}}(N,z,p)
=
L_p(N,z)
+
2z^m\left[
\frac{1}{(m+1)(1-z)}
+C_m S_m(z)
\right],
\]

where

\[
C_m=H_m-\frac{m+2}{m+1},
\]

and

\[
S_m(z)=
\sum_{j=0}^{\infty}
\frac{z^j}{m+j+2}.
\]

The finite lower sum is

\[
L_p(N,z)=
\sum_{n=N+1}^{m-1}
\frac{2H_n}{n+2}z^n.
\]

We study the normalized error

\[
Q_m(z)=
\frac{m^3(1-z)^3}{2z^{m+2}}
\left(U_{\mathrm{new}}-R_N(z)\right).
\]

## 2. Exact series representation

Since

\[
H_{m+j}=H_m+
\sum_{k=1}^{j}\frac{1}{m+k},
\]

and

\[
R_m(z)=
2z^m\sum_{j=0}^{\infty}
\frac{H_{m+j}}{m+j+2}z^j,
\]

direct subtraction gives

\[
\boxed{
U_{\mathrm{new}}-R_N(z)
=
2z^m
\sum_{j=0}^{\infty}
\frac{z^j}{(m+1)(m+j+2)}
\sum_{k=1}^{j}\frac{k-1}{m+k}.
}
\]

Consequently, with \(x=1/m\),

\[
Q_m(z)=
\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}z^j H_j(x),
\]

where

\[
H_j(x)=
\frac{1}{(1+x)(1+(j+2)x)}
\sum_{k=1}^{j}
\frac{k-1}{1+kx}.
\]

## 3. Taylor expansion

For fixed \(j\), write

\[
H_j(x)=
\sum_{n=0}^{7}h_n(j)x^n+\mathcal R_j(x),
\]

where

\[
h_n(j)=\frac{H_j^{(n)}(0)}{n!}.
\]

In particular,

\[
h_0(j)=\frac{j(j-1)}{2}.
\]

The first seven nonconstant coefficients are

\[
h_1(j)=
-\frac{j(j-1)(5j+11)}{6},
\]

\[
h_2(j)=
\frac{j(j-1)(13j^2+51j+56)}{12},
\]

\[
h_3(j)=
-\frac{j(j-1)(77j^3+427j^2+852j+622)}{60},
\]

\[
h_4(j)=
\frac{j(j-1)(87j^4+621j^3+1771j^2
+2391j+1304)}{60},
\]

\[
h_5(j)=
-\frac{j(j-1)(669j^5+5835j^4+21571j^3
+42011j^2+43012j+18666)}{420},
\]

\[
h_6(j)=
\frac{j(j-1)(481j^6+4957j^5+22499j^4
+57107j^3+84946j^2+70050j+25168)}{280},
\]

\[
\begin{aligned}
h_7(j)=
-\frac{j(j-1)}{2520}\big(&4609j^7+54811j^6
+294937j^5\\
&+922165j^4+1794484j^3\\
&+2161522j^2+1490016j+455628\big).
\end{aligned}
\]

Define

\[
q_n(z)=
\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}h_n(j)z^j.
\]

Each \(h_n(j)\) is a polynomial, so the sums can be evaluated using

\[
\sum_{j=0}^{\infty}j^r z^j
=
\left(z\frac{d}{dz}\right)^r\frac{1}{1-z}.
\]

## 4. Explicit asymptotic coefficients

The resulting coefficients are

\[
q_0(z)=1,
\]

\[
q_1(z)=
-\frac{7-2z}{1-z},
\]

\[
q_2(z)=
\frac{3z^2-12z+35}{(1-z)^2},
\]

\[
q_3(z)=
\frac{4z^3-23z^2+20z-155}{(1-z)^3},
\]

\[
q_4(z)=
\frac{5z^4-32z^3+154z^2+266z+651}
{(1-z)^4},
\]

\[
q_5(z)=
\frac{6z^5-47z^4+28z^3-1778z^2
-3570z-2667}{(1-z)^5},
\]

\[
q_6(z)=
\frac{7z^6-60z^5+489z^4+4516z^3
+23829z^2+29688z+10795}{(1-z)^6},
\]

\[
q_7(z)=
\frac{8z^7-79z^6-168z^5-17293z^4
-118648z^3-277401z^2-206680z-43435}
{(1-z)^7}.
\]

## 5. Explicit Taylor remainder estimate

For fixed \(j,k\), define

\[
f_{j,k}(x)=
\frac{1}
{(1+x)(1+(j+2)x)(1+kx)}.
\]

Leibniz's rule gives

\[
\begin{aligned}
f_{j,k}^{(8)}(x)
=8!\sum_{r+s+t=8}
\frac{(j+2)^s k^t}
{(1+x)^{r+1}
(1+(j+2)x)^{s+1}
(1+kx)^{t+1}}.
\end{aligned}
\]

For \(x\geq0\), all denominators are at least one.
Moreover, \(k\leq j\leq j+2\).

There are

\[
\binom{10}{2}=45
\]

nonnegative integer triples \((r,s,t)\) satisfying
\(r+s+t=8\).

It follows that

\[
|f_{j,k}^{(8)}(x)|
\leq 45\cdot 8!(j+2)^8.
\]

Since

\[
H_j(x)=
\sum_{k=1}^{j}(k-1)f_{j,k}(x),
\]

we obtain

\[
|H_j^{(8)}(x)|
\leq
45\cdot8!(j+2)^8
\sum_{k=1}^{j}(k-1).
\]

Thus,

\[
|H_j^{(8)}(x)|
\leq
\frac{45}{2}8!
j(j-1)(j+2)^8.
\]

Taylor's theorem therefore yields

\[
\boxed{
|\mathcal R_j(x)|
\leq
\frac{45}{2}x^8j(j-1)(j+2)^8.
}
\]

## 6. Summation of the remainder

For \(0<z<1\), the series

\[
\sum_{j=0}^{\infty}
j(j-1)(j+2)^8z^j
\]

converges.

Consequently, summing the Taylor remainder estimates gives

\[
\left|
Q_m(z)-\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
\right|
\leq
\frac{45(1-z)^3}{2z^2m^8}
\sum_{j=0}^{\infty}
j(j-1)(j+2)^8z^j.
\]

Using the geometric moments, this becomes

\[
\boxed{
\left|
Q_m(z)-\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
\right|
\leq
\frac{K(z)}{m^8},
}
\]

where

\[
K(z)=\frac{45P(z)}{(1-z)^8},
\]

and

\[
\begin{aligned}
P(z)={}&z^8-11z^7+61z^6+2329z^5\\
&+70915z^4+433039z^3\\
&+791551z^2+450979z+65536.
\end{aligned}
\]

## 7. Main theorem

**Theorem.** For every fixed \(z\in(0,1)\) and every positive integer \(m\), the normalized error associated with the sharper Gauss-Psi remainder upper bound satisfies

\[
\boxed{
Q_m(z)=
\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
+\mathcal R_8(m,z),
}
\]

with

\[
\boxed{
|\mathcal R_8(m,z)|
\leq
\frac{45P(z)}{(1-z)^8m^8}.
}
\]

In particular,

\[
Q_m(z)=
1-\frac{7-2z}{(1-z)m}
+\frac{3z^2-12z+35}{(1-z)^2m^2}
+\cdots+O_z(m^{-8}).
\]

This completes the explicit asymptotic remainder estimate.

## 8. Numerical verification

At \(z=0.7\), the computed remainder constant is

\[
K(0.7)\approx 641315584272.778.
\]

The numerical tests at \(m=20,50,100,200\) satisfy the
derived upper bound.

These numerical experiments provide additional confirmation
of the analytical estimate.

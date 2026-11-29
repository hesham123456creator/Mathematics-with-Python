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

## 5. Improved explicit Taylor remainder estimate

For fixed j and k, define

\[
f_{j,k}(x)=
\frac{1}
{(1+x)(1+(j+2)x)(1+kx)}.
\]

Leibniz's rule gives

\[
f_{j,k}^{(8)}(x)
=
8!\sum_{r+s+t=8}
\frac{(j+2)^s k^t}
{(1+x)^{r+1}
(1+(j+2)x)^{s+1}
(1+kx)^{t+1}}.
\]

For x >= 0, all denominators are at least one.

Consequently,

\[
0\leq f_{j,k}^{(8)}(x)
\leq
8!\sum_{r+s+t=8}(j+2)^s k^t.
\]

Since

\[
H_j(x)=\sum_{k=1}^{j}(k-1)f_{j,k}(x),
\]

we obtain

\[
0\leq H_j^{(8)}(x)\leq 8!S_j,
\]

where

\[
S_j=
\sum_{k=1}^{j}(k-1)
\sum_{r+s+t=8}(j+2)^s k^t.
\]

Symbolic summation yields

\[
\begin{aligned}
S_j=\frac{j(j-1)}{2520}\big(&4861j^8+65541j^7\\
&+407961j^6+1515441j^5\\
&+3640452j^4+5752128j^3\\
&+5815958j^2+3438558j+913776\big).
\end{aligned}
\]

Taylor's theorem therefore gives

\[
\boxed{
\left|
H_j(x)-\sum_{n=0}^{7}h_n(j)x^n
\right|
\leq x^8S_j.
}
\]

## 6. Improved explicit remainder constant

For each fixed \(0<z<1\), the quantity \(S_j\) is a polynomial
in \(j\) of degree 10. Consequently, the series
\[
\sum_{j=0}^{\infty}S_jz^j
\]
converges. Thus, the series of absolute Taylor remainder
bounds is convergent, which justifies summing the estimates
term by term. We obtain
\[
\left|
Q_m(z)-\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
\right|
\leq
\frac{(1-z)^3}{z^2m^8}
\sum_{j=0}^{\infty}S_jz^j.
\]

Using the geometric moments

\[
\sum_{j=0}^{\infty}j^r z^j
=
\left(z\frac{d}{dz}\right)^r
\frac{1}{1-z},
\]

we obtain

\[
\boxed{
\left|
Q_m(z)-\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
\right|
\leq\frac{K_8(z)}{m^8},
}
\]

where

\[
\boxed{
K_8(z)=
\frac{
\begin{aligned}
&9z^8-96z^7+1496z^6\\
&+50622z^5+582648z^4\\
&+2096204z^3+2786124z^2\\
&+1308582z+174251
\end{aligned}
}{(1-z)^8}.
}
\]

## 7. Positivity of the improved constant

Let P(z) denote the numerator of K_8(z).

Write

\[
\begin{aligned}
P(z)={}&P_0(z)+96z^6(1-z),
\end{aligned}
\]

where

\[
\begin{aligned}
P_0(z)={}&9z^8+1400z^6+50622z^5\\
&+582648z^4+2096204z^3\\
&+2786124z^2+1308582z+174251.
\end{aligned}
\]

For 0 < z < 1, every term of P_0(z) is positive and

\[
96z^6(1-z)>0.
\]

Therefore,

\[
P(z)>0.
\]

Since (1-z)^8 > 0, we conclude that

\[
\boxed{K_8(z)>0,\qquad 0<z<1.}
\]

## 8. Main theorem and numerical verification

**Theorem.** For every positive integer m and every fixed z in (0,1), the normalized error associated with the sharper Gauss-Psi remainder upper bound satisfies

\[
\boxed{
Q_m(z)=
\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
+\mathcal R_8(m,z),
}
\]

where

\[
\boxed{
|\mathcal R_8(m,z)|
\leq\frac{K_8(z)}{m^8}.
}
\]

Here q_0,...,q_7 are the explicit coefficients given in Section 4.

At z = 0.7,

\[
K_8(0.7)\approx
50648187350.4540466392.
\]

The symbolic verification independently reconstructs S_j, verifies the rational expression for K_8(z), and establishes its positivity on the full interval 0 < z < 1.

These results provide an explicit eighth-order remainder estimate with an improved constant.

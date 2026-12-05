# An Explicit Asymptotic Expansion for the Gauss–Psi Remainder Bound

## 1. Introduction and preliminaries

Let

\[
D(z)=\sum_{n=1}^{\infty}
\frac{2H_n}{n+2}z^n,
\qquad 0<z<1,
\]

where \(H_n\) denotes the \(n\)th harmonic number, defined by

\[
H_n=\sum_{k=1}^{n}\frac{1}{k},
\qquad n\geq1.
\]

The harmonic numbers are related to the digamma function by
the classical identity
\[
H_n=\psi(n+1)+\gamma,
\]
where \(\psi\) denotes the digamma function and \(\gamma\)
is the Euler--Mascheroni constant
(see [2, equation (5.4.14)]). Consequently, the function \(D(z)\) admits the equivalent representation
\[
D(z)=2\sum_{n=1}^{\infty}
\frac{\psi(n+1)+\gamma}{n+2}z^n.
\]

The Gauss hypergeometric function is defined by the power series
\[
{}_2F_1(a,b;c;z)
=
\sum_{n=0}^{\infty}
\frac{(a)_n(b)_n}{(c)_n n!}z^n,
\qquad |z|<1,
\]
where \(a,b,c\) are complex parameters, with
\(c\notin\{0,-1,-2,\ldots\}\), and \((a)_n\) denotes the
Pochhammer symbol (rising factorial), defined by
\[
(a)_0=1,\qquad
(a)_n=a(a+1)\cdots(a+n-1),\quad n\geq1.
\]
For the standard definition and properties of this function,
see [2, Section 15.2].

The defining series can therefore be expressed as a parameter derivative of the Gauss hypergeometric function:
\[
D(z)=
\left.
\frac{\partial}{\partial a}
{}_2F_1(a,2;3;z)
\right|_{a=1}.
\]
For further background on parameter derivatives of the Gauss hypergeometric function, see [3].

Indeed, for every integer \(n\geq1\), we have
\[
\left.\frac{d}{da}(a)_n\right|_{a=1}
=n!H_n,
\qquad
\frac{(2)_n}{(3)_n}=\frac{2}{n+2}.
\]
For \(n=0\), the derivative of \((a)_0=1\) is zero.

Since the hypergeometric series and its derivative with respect to \(a\) converge locally uniformly for \(a\) in a neighborhood of \(1\) and \(z\) in compact subsets of the unit disk \(|z|<1\), term-by-term differentiation is justified. Substituting the above identities into the differentiated series, and evaluating at \(a=1\), yields precisely the defining series for \(D(z)\).

The series defining \(D(z)\) also admits the closed-form representation

\[
D(z)=\frac{2}{z^2}
\left[
-z-(1-z)\ln(1-z)
+\frac12\ln^2(1-z)
\right],
\qquad 0<z<1.
\]

This identity follows from the classical generating function of the harmonic numbers (see [1, Section 7.4, equation (7.57)]). The digamma and hypergeometric representations above provide additional perspectives on the same function. In the present work, we focus on explicit upper bounds for the truncation remainder of its defining power series and on a detailed asymptotic analysis of the associated normalized error.

Rigorous computation of generalized hypergeometric functions, including bounds for the tails of convergent series and extensions to parameter derivatives using truncated power-series arithmetic, has been studied by Johansson [4, Sections 2.3 and 4.1]. The present work considers a more specialized problem: the asymptotic analysis of the remainder associated with the harmonic-number series \(D(z)\), which we also express through the digamma function. We derive an explicit higher-order expansion of a normalized remainder, establish a rational eighth-order remainder constant, and obtain a refined finite-index estimate together with an asymptotic optimality result.

Throughout, let \(N\) be a nonnegative integer and \(p\) a positive integer. Thus, \(m=N+p+1\geq 2\).

The remainder after the first \(N\) terms is

\[
R_N(z)=\sum_{n=N+1}^{\infty}
\frac{2H_n}{n+2}z^n.
\]

The quantity \(R_N(z)\) is the tail of the power series defining \(D(z)\), obtained after removing the terms with indices \(1,\ldots,N\).

Define the following explicit upper bound

\[
U_{\mathrm{new}}(N,z,p)
=
L_p(N,z)
+
2z^m\left[
\frac{1}{(m+1)(1-z)}
+C_m A_m(z)
\right],
\]

where

\[
C_m=H_m-\frac{m+2}{m+1},
\]

and

\[
A_m(z)=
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
\left(U_{\mathrm{new}}(N,z,p)-R_N(z)\right).
\]

## 2. Exact series representation

Using the identity
\[
H_{m+j}=H_m+
\sum_{k=1}^{j}\frac{1}{m+k},
\]
we write the tail beginning at \(n=m\) as
\[
T_m(z):=
\sum_{n=m}^{\infty}\frac{2H_n}{n+2}z^n
=
2z^m\sum_{j=0}^{\infty}
\frac{H_{m+j}}{m+j+2}z^j.
\]

By the definition of \(m\), we have
\[
R_N(z)=L_p(N,z)+T_m(z).
\]
Using the definitions of \(C_m\) and \(H_{m+j}\), we obtain, for every integer \(j\geq 0\),
\[
\frac{1}{m+1}
+\frac{C_m-H_{m+j}}{m+j+2}
=
\frac{1}{(m+1)(m+j+2)}
\sum_{k=1}^{j}\frac{k-1}{m+k}.
\]
To make the identity explicit, we use
\[
C_m-H_{m+j}
=-\frac{m+2}{m+1}
-\sum_{k=1}^{j}\frac{1}{m+k}.
\]
Consequently,
\[
\begin{aligned}
&\frac{1}{m+1}
+\frac{C_m-H_{m+j}}{m+j+2}\\
&=\frac{1}{(m+1)(m+j+2)}
\left[
j-(m+1)\sum_{k=1}^{j}\frac{1}{m+k}
\right]\\
&=\frac{1}{(m+1)(m+j+2)}
\sum_{k=1}^{j}\frac{k-1}{m+k}.
\end{aligned}
\]
Substituting this identity into the difference between the upper bound and the remainder gives
\[
\boxed{
U_{\mathrm{new}}(N,z,p)-R_N(z)
=
2z^m
\sum_{j=0}^{\infty}
\frac{z^j}{(m+1)(m+j+2)}
\sum_{k=1}^{j}\frac{k-1}{m+k}.
}
\]

Since \(m\geq2\) and \(0<z<1\), every term in the series on the right-hand side is nonnegative.
Moreover, the inner sum is strictly positive for every \(j\geq2\). 
The series converges by comparison with a geometric series. Indeed, since
\[
0\leq \frac{k-1}{m+k}\leq 1
\qquad (1\leq k\leq j),
\]
we have
\[
\begin{aligned}
0
&\leq
\frac{1}{(m+1)(m+j+2)}
\sum_{k=1}^{j}\frac{k-1}{m+k}\\
&\leq
\frac{j}{(m+1)(m+j+2)}
\leq \frac{1}{m+1}.
\end{aligned}
\]
Hence, the series is dominated by
\[
\frac{1}{m+1}\sum_{j=0}^{\infty}z^j,
\]
which converges for \(0<z<1\).

Consequently, the exact difference is strictly positive, and we obtain
\[
\boxed{
U_{\mathrm{new}}(N,z,p)>R_N(z),
\qquad 0<z<1.
}
\]

Thus, \(U_{\mathrm{new}}(N,z,p)\) is indeed an upper bound for the remainder \(R_N(z)\).

Setting \(x=1/m\), we obtain
\[
Q_m(z)=
\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}z^j F_j(x),
\]

where

\[
F_j(x)=
\frac{1}{(1+x)(1+(j+2)x)}
\sum_{k=1}^{j}
\frac{k-1}{1+kx}.
\]

## 3. Taylor expansion

For each fixed nonnegative integer \(j\), Taylor's theorem gives the expansion of \(F_j(x)\) about \(x=0\) through order seven:
\[
F_j(x)=
\sum_{n=0}^{7}h_n(j)x^n+\rho_{j,8}(x),
\]

where

\[
h_n(j)=\frac{F_j^{(n)}(0)}{n!},
\qquad n=0,1,\ldots,7,
\]

and the eighth-order Taylor remainder is defined by

\[
\boxed{
\rho_{j,8}(x):=
F_j(x)-\sum_{n=0}^{7}h_n(j)x^n.
}
\]


In particular,

\[
h_0(j)=\frac{j(j-1)}{2}.
\]

The remaining coefficients are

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

For each nonnegative integer \(j\) and each integer \(k\) satisfying \(1\leq k\leq j\), define

\[
f_{j,k}(x)=
\frac{1}
{(1+x)(1+(j+2)x)(1+kx)}.
\]

Here \(r,s,t\) range over nonnegative integers satisfying \(r+s+t=8\).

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

For \(x\geq 0\), all denominators are at least one.

Since \(r+s+t=8\), the sign factor in each term is \((-1)^8=1\). Thus, every term in the expression for \(f_{j,k}^{(8)}(x)\) is nonnegative.

Consequently,

\[
0\leq f_{j,k}^{(8)}(x)
\leq
8!\sum_{r+s+t=8}(j+2)^s k^t.
\]

Since

\[
F_j(x)=\sum_{k=1}^{j}(k-1)f_{j,k}(x),
\]

we obtain

\[
0\leq F_j^{(8)}(x)\leq 8!S_j,
\]

where

\[
S_j=
\sum_{k=1}^{j}(k-1)
\sum_{r+s+t=8}(j+2)^s k^t.
\]

A direct evaluation of the finite sums over \(k\) and the indices
\(r,s,t\), subject to \(r+s+t=8\), gives

\[
\begin{aligned}
S_j=\frac{j(j-1)}{2520}\big(&4861j^8+65541j^7\\
&+407961j^6+1515441j^5\\
&+3640452j^4+5752128j^3\\
&+5815958j^2+3438558j+913776\big).
\end{aligned}
\]

For \(x\geq 0\), Taylor's theorem therefore gives

\[
\boxed{
\left|
F_j(x)-\sum_{n=0}^{7}h_n(j)x^n
\right|
\leq x^8S_j.
}
\]

## 6. Improved explicit remainder constant

For each fixed \(0<z<1\), the quantity \(S_j\) is a polynomial
in \(j\) of degree 10.
Consequently, the series \(\sum_{j=0}^{\infty}S_jz^j\) converges. 
The Taylor remainder bounds are therefore summable, which justifies summing the Taylor expansions term by term. It follows that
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

### Comparison with the preliminary coarse constant

Recall that the preliminary derivative estimate gives
\[
S_j\leq \frac{45}{2}j(j-1)(j+2)^8.
\]

Indeed, there are exactly

\[
\binom{10}{2}=45
\]

triples of nonnegative integers \((r,s,t)\) satisfying \(r+s+t=8\). Moreover, for \(1\leq k\leq j\) and every triple \((r,s,t)\) satisfying \(r+s+t=8\),

\[
(j+2)^s k^t\leq(j+2)^8.
\]

Consequently,

\[
\begin{aligned}
S_j
&\leq 45(j+2)^8
\sum_{k=1}^{j}(k-1)\\
&=\frac{45}{2}j(j-1)(j+2)^8.
\end{aligned}
\]

Define the corresponding preliminary coarse constant by
\[
K_{\mathrm{coarse}}(z)
=
\frac{45}{2}\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}j(j-1)(j+2)^8z^j.
\]

Since both sides of the termwise inequality are nonnegative and the corresponding series converge for every \(0<z<1\), summing over \(j\geq0\) yields
\[
\begin{aligned}
K_8(z)
&=\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}S_jz^j\\
&\leq
\frac{45}{2}\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}j(j-1)(j+2)^8z^j\\
&=K_{\mathrm{coarse}}(z).
\end{aligned}
\]

Consequently,
\[
\boxed{
0<K_8(z)\leq K_{\mathrm{coarse}}(z),
\qquad 0<z<1.
}
\]

Thus, the improved constant is no larger than the preliminary coarse constant throughout the entire interval.

## 7. Positivity of the improved constant

Let \(P(z)\) denote the numerator of \(K_8(z)\).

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

For \(0<z<1\), every term of \(P_0(z)\) is positive and

\[
96z^6(1-z)>0.
\]

Therefore,

\[
P(z)>0.
\]

Since \((1-z)^8>0\), we conclude that

\[
\boxed{K_8(z)>0,\qquad 0<z<1.}
\]

Combining this positivity result with the comparison established
in Section 6, we obtain

\[
\boxed{
0<K_8(z)\leq K_{\mathrm{coarse}}(z),
\qquad 0<z<1.
}
\]

## 8. Main theorem and numerical evaluation

**Theorem.** For every integer \(m\geq 2\) and every \(z\in(0,1)\), the normalized error associated with the Gauss-Psi remainder upper bound satisfies

\[
\boxed{
Q_m(z)=
\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
+\mathcal R_8(m,z),
}
\]

Here \(\mathcal R_8(m,z)\) denotes the remainder after truncating the expansion at order \(m^{-7}\). Moreover, the remainder satisfies

\[
\boxed{
|\mathcal R_8(m,z)|
\leq\frac{K_8(z)}{m^8}.
}
\]

The coefficients \(q_0,\ldots,q_7\) are given explicitly in Section 4.

At \(z=0.7\),

\[
K_8(0.7)\approx
50648187350.4540466392.
\]

The accompanying symbolic verification independently reconstructs \(S_j\), verifies the rational expression for \(K_8(z)\), and establishes its positivity throughout the interval \(0<z<1\).

These results provide an explicit eighth-order remainder estimate with the positive rational function \(K_8(z)\), which serves as the remainder constant for each fixed \(z\in(0,1)\). Its asymptotic optimality is established in Section 10.

## 9. Refined finite-\(m\) remainder bound

The eighth derivative admits a stronger estimate.

Since \(j+2\geq 1\) and \(k\geq 1\), for every \(u\geq0\),

\[
\begin{aligned}
&(1+u)^{r+1}
(1+(j+2)u)^{s+1}
(1+ku)^{t+1}\\
&\qquad\geq (1+u)^{r+s+t+3}
=(1+u)^{11}.
\end{aligned}
\]

Consequently,

\[
0\leq F_j^{(8)}(u)
\leq \frac{8!S_j}{(1+u)^{11}}.
\]

Recall from Section 3 that the eighth-order Taylor remainder is
\[
\rho_{j,8}(x)
:=
F_j(x)-\sum_{n=0}^{7}h_n(j)x^n.
\]

Using the definitions of \(Q_m(z)\) and \(q_n(z)\), together with \(x=1/m\), we obtain the exact identity

\[
\begin{aligned}
Q_m(z)-\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
&=
\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}z^j
\left[
F_j(1/m)-\sum_{n=0}^{7}\frac{h_n(j)}{m^n}
\right]\\
&=
\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}z^j
\rho_{j,8}(1/m).
\end{aligned}
\]

Consequently, the global remainder is given by

\[
\boxed{
\mathcal R_8(m,z)
=
\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}z^j
\rho_{j,8}(1/m).
}
\]

Since \(F_j\) is eight times continuously differentiable on \([0,\infty)\), the integral form of Taylor's theorem gives
\[
\boxed{
\rho_{j,8}(x)
=
\frac{1}{7!}
\int_0^x (x-u)^7F_j^{(8)}(u)\,du.
}
\]

Applying the derivative bound to the integral representation, we obtain

\[
\begin{aligned}
0\leq \rho_{j,8}(x)
&\leq
8S_j\int_0^x
\frac{(x-u)^7}{(1+u)^{11}}\,du\\
&=
x^8S_j \Phi(x).
\end{aligned}
\]

This motivates the introduction of the refinement factor \(\Phi\), defined by

\[
\boxed{
\Phi(x)=8\int_0^1
\frac{(1-t)^7}{(1+tx)^{11}}\,dt.
}
\]

For \(x>0\), the integrand is positive on \(0\leq t<1\), and its denominator is strictly greater than one for \(0<t<1\). Hence \(0<\Phi(x)<1\). At \(x=0\), direct evaluation gives \(\Phi(0)=1\).

Summing the refined Taylor remainder estimates over \(j\), and using the convergence established in Section 6, yields the following result.

**Refined remainder theorem.** For every integer \(m\geq2\) and every \(z\in(0,1)\),

\[
\boxed{
\left|
Q_m(z)-\sum_{n=0}^{7}\frac{q_n(z)}{m^n}
\right|
\leq
\frac{K_8(z)}{m^8}\Phi(1/m).
}
\]

In particular, since \(\Phi(1/m)<1\), this bound is strictly sharper than the estimate in Section 8.

Moreover,

\[
\lim_{m\to\infty}\Phi(1/m)=1.
\]

Thus, the refined finite-\(m\) estimate retains the same leading remainder constant \(K_8(z)\). Its asymptotic optimality is established rigorously in Section 10.

This refinement provides a sharper finite-\(m\) remainder estimate without changing the eighth-order asymptotic constant.


## 10. Asymptotic optimality of the eighth-order constant

We now prove that the constant \(K_8(z)\) in the eighth-order remainder estimate is asymptotically optimal.

For each fixed \(j\), Taylor's theorem gives

\[
\lim_{x\to 0^+}\frac{\rho_{j,8}(x)}{x^8}
=\frac{F_j^{(8)}(0)}{8!}
=S_j.
\]

Moreover, the integral representation established in Section 9 shows that
\[
\rho_{j,8}(x)\geq 0,\qquad x\geq0.
\]
Combining this nonnegativity with the original remainder estimate established in Section 5, we obtain
\[
0\leq \frac{\rho_{j,8}(x)}{x^8}\leq S_j,
\qquad x>0.
\]

Fix \(z\in(0,1)\). Since \(S_j\) is a polynomial in \(j\), the series

\[
\sum_{j=0}^{\infty}S_jz^j
\]

converges.

For each fixed \(j\), the quotient converges to \(S_j\) as \(x\to0^+\). Moreover, the terms are dominated by the summable sequence \(S_jz^j\). The dominated convergence theorem for series therefore permits us to interchange the limit and the infinite sum.

Taking \(x=1/m\), we obtain

\[
\begin{aligned}
\lim_{m\to\infty}m^8\mathcal R_8(m,z)
&=
\frac{(1-z)^3}{z^2}
\lim_{m\to\infty}
\sum_{j=0}^{\infty}
z^j\frac{\rho_{j,8}(1/m)}{(1/m)^8}\\
&=
\frac{(1-z)^3}{z^2}
\sum_{j=0}^{\infty}S_jz^j\\
&=K_8(z).
\end{aligned}
\]

Since every \(\rho_{j,8}(x)\) is nonnegative, we also have
\(\mathcal R_8(m,z)\geq0\). Therefore,

\[
\boxed{
\lim_{m\to\infty}
m^8\left|\mathcal R_8(m,z)\right|
=K_8(z).
}
\]

This establishes the asymptotic optimality of \(K_8(z)\) as the leading constant in the eighth-order remainder estimate. Indeed, suppose that, for some fixed \(z\in(0,1)\), a constant \(C(z)<K_8(z)\) satisfied

\[
\left|\mathcal R_8(m,z)\right|
\leq \frac{C(z)}{m^8}
\]

for all sufficiently large integers \(m\). Multiplying by \(m^8\) and taking the limit would give

\[
K_8(z)
=\lim_{m\to\infty}m^8\left|\mathcal R_8(m,z)\right|
\leq C(z),
\]

which is a contradiction.

This optimality concerns the leading constant in the asymptotic behavior of the eighth-order remainder. It does not assert optimality of the original upper bound \(U_{\mathrm{new}}(N,z,p)\) among all possible upper bounds.

Finally, because \(\Phi(1/m)\to1\) as \(m\to\infty\), the refined estimate in Section 9 has the same asymptotically optimal leading constant.


## 11. Conclusion

In this work, we have established a refined upper bound for the remainder \(R_N(z)\) associated with the series

\[
D(z)=\sum_{n=1}^{\infty}\frac{2H_n}{n+2}z^n,
\qquad 0<z<1.
\]

The main results can be summarized as follows:

1. We derived an explicit upper bound \(U_{\mathrm{new}}(N,z,p)\) and established an exact representation for the difference between this bound and the remainder.

2. We introduced the normalized error \(Q_m(z)\) and obtained an explicit asymptotic expansion through the term of order \(m^{-7}\).

3. We established an eighth-order remainder estimate with an explicit positive rational constant \(K_8(z)\).

4. We refined the finite-\(m\) estimate by introducing the factor \(\Phi(1/m)\), which is strictly less than one for every finite \(m\geq2\).

5. We proved the asymptotic optimality of \(K_8(z)\) as the leading constant in the eighth-order remainder estimate.

In particular, for each fixed \(z\in(0,1)\), the normalized error satisfies

\[
Q_m(z)\longrightarrow 1
\qquad (m\to\infty),
\]

and consequently,

\[
U_{\mathrm{new}}(N,z,p)-R_N(z)
\sim
\frac{2z^{m+2}}{m^3(1-z)^3}.
\]

These results provide explicit error estimates together with a precise description of their asymptotic behavior.

## 12. References

[1] R. L. Graham, D. E. Knuth, and O. Patashnik, *Concrete Mathematics: A Foundation for Computer Science*, 2nd ed., Addison-Wesley, Reading, MA, 1994.

[2] NIST Digital Library of Mathematical Functions, Release 1.2.8, September 15, 2026. F. W. J. Olver, A. B. Olde Daalhuis, D. W. Lozier, B. I. Schneider, R. F. Boisvert, C. W. Clark, B. R. Miller, B. V. Saunders, H. S. Cohl, and M. A. McClain, eds. National Institute of Standards and Technology. https://dlmf.nist.gov/.

[3] L. U. Ancarani and G. Gasaneo, “Derivatives of any order of the Gaussian hypergeometric function \({}_2F_1(a,b,c;z)\) with respect to the parameters \(a\), \(b\) and \(c\),” *Journal of Physics A: Mathematical and Theoretical*, vol. 42, 395208, 2009. https://doi.org/10.1088/1751-8113/42/39/395208.

[4] F. Johansson, “Computing hypergeometric functions rigorously,” *ACM Transactions on Mathematical Software*, vol. 45, no. 3, pp. 1–26, 2019. https://doi.org/10.1145/3328732.

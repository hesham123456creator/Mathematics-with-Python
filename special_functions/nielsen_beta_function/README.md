# Nielsen Beta Function

## 1. Introduction

This project studies the ordinary Nielsen beta function, including its analytical properties, integral and series representations, recurrence relation, derivatives, asymptotic expansion, and rigorous inequalities.

The function is defined for \(x>0\) by

\[
\boxed{
\beta(x)=\sum_{n=0}^{\infty}\frac{(-1)^n}{x+n}
}
\]

It is also known as the ordinary Dirichlet beta-type function associated with the digamma function.

## 2. Mathematical Representations

### 2.1 Digamma representation

The function admits the representation

\[
\boxed{
\beta(x)=\frac12\left[
\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right)
\right]
}
\]

where \(\psi\) denotes the digamma function.

### 2.2 Integral representation

For \(x>0\),

\[
\boxed{
\beta(x)=\int_0^1\frac{t^{x-1}}{1+t}\,dt
}
\]

This representation is particularly useful for establishing positivity, monotonicity, convexity, and inequalities.

### 2.3 Positive series representation

An accelerated positive-term representation is

\[
\boxed{
\beta(x)=
\sum_{k=0}^{\infty}
\frac{k!}{2^{k+1}(x)_{k+1}}
}
\]

where

\[
(x)_{k+1}=x(x+1)\cdots(x+k)
\]

is the rising factorial.

The terms can be computed recursively:

\[
T_0=\frac{1}{2x},
\qquad
T_{k+1}=T_k\frac{k+1}{2(x+k+1)}.
\]

## 3. Recurrence Relation

The Nielsen beta function satisfies

\[
\boxed{
\beta(x)+\beta(x+1)=\frac1x
}
\]

This identity is used to verify the numerical implementation.

Some exact values are

\[
\beta(1)=\ln 2,
\]

\[
\beta(2)=1-\ln 2,
\]

\[
\beta(3)=\ln 2-\frac12.
\]

## 4. Analytical Properties

### 4.1 Positivity

From the integral representation,

\[
\beta(x)=\int_0^1\frac{t^{x-1}}{1+t}\,dt,
\]

the integrand is strictly positive for \(0<t<1\). Therefore,

\[
\boxed{\beta(x)>0,\qquad x>0.}
\]

### 4.2 Strict monotonicity

Differentiating under the integral sign gives

\[
\boxed{
\beta'(x)=
\int_0^1\frac{t^{x-1}\ln t}{1+t}\,dt.
}
\]

Since \(\ln t<0\) for \(0<t<1\), we obtain

\[
\boxed{\beta'(x)<0,\qquad x>0.}
\]

Thus, the function is strictly decreasing.

### 4.3 Strict convexity

Differentiating once more gives

\[
\boxed{
\beta''(x)=
\int_0^1\frac{t^{x-1}(\ln t)^2}{1+t}\,dt.
}
\]

The integrand is strictly positive for \(0<t<1\). Hence,

\[
\boxed{\beta''(x)>0,\qquad x>0.}
\]

Therefore, the function is strictly convex.

### 4.4 Limiting behavior

As \(x\to0^+\), the recurrence relation gives

\[
\beta(x)=\frac1x-\beta(x+1),
\]

and consequently,

\[
\boxed{\lim_{x\to0^+}\beta(x)=+\infty.}
\]

Furthermore, the integral representation implies

\[
0<\beta(x)<\int_0^1t^{x-1}\,dt=\frac1x.
\]

Therefore,

\[
\boxed{\lim_{x\to\infty}\beta(x)=0.}
\]

The horizontal asymptote at infinity is \(y=0\).

## 5. Asymptotic Expansion

Using the substitution \(t=e^{-u}\), the integral representation becomes

\[
\beta(x)=\int_0^\infty
\frac{e^{-xu}}{1+e^{-u}}\,du.
\]

Near \(u=0\), the kernel has the expansion

\[
\frac{1}{1+e^{-u}}
=
\frac12+\frac{u}{4}
-\frac{u^3}{48}
+\frac{u^5}{480}
-\frac{17u^7}{80640}
+\cdots.
\]

Applying Watson's lemma yields the asymptotic expansion

\[
\boxed{
\begin{aligned}
\beta(x)\sim{}&
\frac{1}{2x}
+\frac{1}{4x^2}
-\frac{1}{8x^4}
+\frac{1}{4x^6}\\
&-\frac{17}{16x^8}
+\frac{31}{4x^{10}}
-\cdots,
\qquad x\to\infty.
\end{aligned}
}
\]

This is an asymptotic expansion, not necessarily a convergent series.

### Numerical comparison

The implementation compares the exact digamma evaluation with successive asymptotic approximations for selected positive values of \(x\).

The numerical results show that including more terms substantially improves the approximation for sufficiently large \(x\).

## 6. Rigorous Two-Sided Bounds

For every \(x>0\), the ordinary Nielsen beta function satisfies

\[
\boxed{
\frac{1}{2x}+\frac{1}{4x^2}-\frac{1}{8x^4}
<
\beta(x)
<
\frac{1}{2x}+\frac{1}{4x^2}.
}
\]

### Proof

Starting from the integral representation and using \(t=e^{-u}\), we have

\[
\beta(x)=\int_0^\infty
\frac{e^{-xu}}{1+e^{-u}}\,du.
\]

For \(u>0\),

\[
\frac12+\frac{u}{4}-\frac{u^3}{48}
<
\frac{1}{1+e^{-u}}
<
\frac12+\frac{u}{4}.
\]

These inequalities follow from

\[
v-\frac{v^3}{3}<\tanh v<v,
\qquad v>0,
\]

by setting \(v=u/2\) and using

\[
\frac{1}{1+e^{-u}}
=
\frac12+\frac12\tanh\left(\frac{u}{2}\right).
\]

Multiplying by \(e^{-xu}\) and integrating over \((0,\infty)\), we obtain

\[
\begin{aligned}
\beta(x)
&>
\frac12\int_0^\infty e^{-xu}\,du
+\frac14\int_0^\infty ue^{-xu}\,du\\
&\quad-\frac1{48}\int_0^\infty u^3e^{-xu}\,du\\
&=
\frac{1}{2x}+\frac{1}{4x^2}-\frac{1}{8x^4}.
\end{aligned}
\]

Similarly,

\[
\begin{aligned}
\beta(x)
&<
\frac12\int_0^\infty e^{-xu}\,du
+\frac14\int_0^\infty ue^{-xu}\,du\\
&=
\frac{1}{2x}+\frac{1}{4x^2}.
\end{aligned}
\]

This proves the two-sided inequality.

### Numerical verification

The Python implementation verifies the bounds at the following eight test points:

\[
x\in\{0.5,1,2,5,10,20,50,100\}.
\]

All eight numerical tests returned `True`.

The numerical tests provide computational confirmation, while the integral argument establishes the result analytically.

### Graphical illustration

The following figure illustrates the exact function and its rigorous
lower and upper bounds.

![Nielsen Beta Function: Two-Sided Bounds](nielsen_beta_bounds.png)

## 7. Python Implementation

The project implements several numerical approaches to evaluate the Nielsen beta function.

### Implemented functions

| Function | Purpose |
|---|---|
| `beta_digamma(x)` | Evaluation using the digamma representation |
| `beta_series(x)` | Evaluation using the positive-term series |
| `beta_integral(x)` | Evaluation using numerical quadrature |
| `beta_recurrence_residual(x)` | Verification of the recurrence relation |
| `beta_positivity(x)` | Numerical positivity test |
| `beta_derivative(x)` | Evaluation of the first derivative |
| `beta_second_derivative(x)` | Evaluation of the second derivative |
| `beta_asymptotic(x, order)` | Asymptotic approximation |
| `beta_first_bounds(x)` | Evaluation of the rigorous two-sided bounds |

### Requirements

The implementation uses:

- Python
- NumPy
- SciPy
- Matplotlib

Install the required packages with:

```bash
pip install numpy scipy matplotlib
```

### Running the project

From the project directory, run:

```bash
python nielsen_beta.py
```

The program compares the numerical representations, checks the recurrence relation, tests positivity, investigates monotonicity and convexity, compares asymptotic approximations, and verifies the two-sided bounds.


## 8. Sharpness and Asymptotic Quality of the Improved Bounds

The improved two-sided inequalities established in this project are

\[
L(x)<\beta(x)<U_6(x),\qquad x>0,
\]

where

\[
L(x)=\frac{1}{2x}+\frac{1}{4x^2}-\frac{1}{8x^4}
\]

and

\[
U_6(x)=L(x)+\frac{1}{4x^6}.
\]

For the numerical implementation, we also retain the original upper bound

\[
U_2(x)=\frac{1}{2x}+\frac{1}{4x^2}.
\]

Since

\[
U_6(x)-U_2(x)=\frac{2-x^2}{8x^6},
\]

the sharper global upper estimate is obtained by taking

\[
\boxed{\beta(x)<\min\{U_2(x),U_6(x)\},\qquad x>0.}
\]

In particular, \(U_6\) is sharper for \(x>\sqrt{2}\), while \(U_2\) is sharper for \(0<x<\sqrt{2}\).


### Proof of the Improved Upper Bound

We prove that, for every \(x>0\),

\[
\boxed{
\beta(x)<
\frac{1}{2x}+\frac{1}{4x^2}
-\frac{1}{8x^4}+\frac{1}{4x^6}.
}
\]

We first establish the auxiliary inequality

\[
\boxed{
\tanh v<v-\frac{v^3}{3}+\frac{2v^5}{15},
\qquad v>0.
}
\]

**Proof of the auxiliary inequality.**

Define

\[
g(v)=v-\frac{v^3}{3}+\frac{2v^5}{15}-\tanh v.
\]

Differentiation gives

\[
g'(v)=\tanh^2v-v^2+\frac{2v^4}{3}.
\]

We first recall that

\[
\tanh v>v-\frac{v^3}{3},
\qquad v>0.
\]

Indeed, the function

\[
f(v)=\tanh v-v+\frac{v^3}{3}
\]

satisfies

\[
f'(v)=v^2-\tanh^2v>0,
\]

because \(0<\tanh v<v\). Since \(f(0)=0\), the inequality follows.

For \(0<v<\sqrt{3/2}\), the quantity \(v-v^3/3\) is positive. Squaring the preceding inequality yields

\[
\tanh^2v>
\left(v-\frac{v^3}{3}\right)^2
=
v^2-\frac{2v^4}{3}+\frac{v^6}{9}.
\]

Consequently,

\[
g'(v)>\frac{v^6}{9}>0.
\]

For \(v\geq\sqrt{3/2}\), we have

\[
\frac{2v^4}{3}-v^2\geq0,
\]

and hence

\[
g'(v)=\tanh^2v+
\left(\frac{2v^4}{3}-v^2\right)>0.
\]

Thus \(g'(v)>0\) for all \(v>0\). Since \(g(0)=0\), we conclude that \(g(v)>0\), proving the auxiliary inequality.

**Proof of the improved upper bound.**

Using the identity

\[
\frac{1}{1+e^{-u}}
=
\frac12+\frac12\tanh\left(\frac{u}{2}\right),
\]

the auxiliary inequality, with \(v=u/2\), gives

\[
\frac{1}{1+e^{-u}}
<
\frac12+\frac{u}{4}
-\frac{u^3}{48}+\frac{u^5}{480},
\qquad u>0.
\]

Recall the integral representation

\[
\beta(x)=
\int_0^\infty
\frac{e^{-xu}}{1+e^{-u}}\,du.
\]

Multiplying the pointwise inequality by \(e^{-xu}>0\)
and integrating over \((0,\infty)\), we obtain

\[
\begin{aligned}
\beta(x)
&<
\frac12\int_0^\infty e^{-xu}\,du
+\frac14\int_0^\infty ue^{-xu}\,du\\
&\quad-\frac1{48}\int_0^\infty u^3e^{-xu}\,du
+\frac1{480}\int_0^\infty u^5e^{-xu}\,du\\
&=
\frac{1}{2x}+\frac{1}{4x^2}
-\frac{1}{8x^4}+\frac{1}{4x^6}.
\end{aligned}
\]

Therefore,

\[
\boxed{\beta(x)<U_6(x),\qquad x>0.}
\]

This completes the proof.

Define the lower-bound and upper-bound errors by

\[
E_L(x)=\beta(x)-L(x),
\]

and

\[
E_U(x)=U_6(x)-\beta(x).
\]

Using the asymptotic expansion

\[
\beta(x)=
\frac{1}{2x}+\frac{1}{4x^2}
-\frac{1}{8x^4}+\frac{1}{4x^6}
-\frac{17}{16x^8}+O(x^{-10}),
\]

we obtain

\[
E_L(x)=\frac{1}{4x^6}
-\frac{17}{16x^8}+O(x^{-10}),
\]

and

\[
E_U(x)=\frac{17}{16x^8}+O(x^{-10}).
\]

Consequently,

\[
\boxed{\lim_{x\to\infty}4x^6E_L(x)=1}
\]

and

\[
\boxed{\lim_{x\to\infty}
\frac{16x^8}{17}E_U(x)=1.}
\]

These limits show that the lower-bound error is asymptotically of order \(x^{-6}\), whereas the upper-bound error is of order \(x^{-8}\).

### Numerical sharpness study

The following table illustrates the convergence of the normalized errors.

| \(x\) | \(4x^6E_L(x)\) | \(\frac{16x^8}{17}E_U(x)\) |
|---:|---:|---:|
| 5 | 0.86545166 | 0.79146080 |
| 10 | 0.96029990 | 0.93411997 |
| 20 | 0.98956360 | 0.98224960 |
| 30 | 0.99531555 | 0.99200156 |
| 50 | 0.99830615 | 0.99638180 |

Both normalized errors approach 1 as \(x\) increases, in agreement with the theoretical asymptotic results.

Thus, the improved upper bound provides a substantially sharper asymptotic estimate than the lower bound, with an error of order \(x^{-8}\).

## 9. Conclusion

The project provides a computational and analytical study of the ordinary Nielsen beta function.

The main results include:

- Equivalent digamma, integral, and series representations.
- A functional recurrence relation.
- Strict positivity and strict monotonicity.
- Strict convexity.
- An asymptotic expansion as \(x\to\infty\).
- Explicit rigorous two-sided bounds.

The numerical implementation supports the analytical investigation and provides a framework for further study of inequalities and refinements for the Nielsen beta function.

## Hypergeometric Representations

This extension studies hypergeometric representations of the ordinary
Nielsen beta function and its derivatives.

### 1. Original hypergeometric representation

For \(x>0\), the Nielsen beta function admits the representation

\[
\boxed{
\beta(x)=\frac{1}{x}\,
{}_2F_1(1,x;x+1;-1).
}
\]

This identity follows from the Gauss hypergeometric series and the
Pochhammer relation

\[
\frac{(x)_n}{(x+1)_n}=\frac{x}{x+n}.
\]

### 2. Pfaff transformation

Applying Pfaff's transformation gives an alternative representation:

\[
\boxed{
\beta(x)=\frac{1}{2x}\,
{}_2F_1\left(1,1;x+1;\frac12\right).
}
\]

Equivalently, this yields the positive-term series

\[
\boxed{
\beta(x)=\frac{1}{2x}
\sum_{n=0}^{\infty}
\frac{n!}{(x+1)_n\,2^n}.
}
\]

This representation is particularly useful for numerical evaluation
and for investigating new inequalities and bounds.

### 3. Hypergeometric representations of the derivatives

For every nonnegative integer \(m\),

\[
\boxed{
\beta^{(m)}(x)=
\frac{(-1)^m m!}{x^{m+1}}
{}_{m+2}F_{m+1}
\left(
\begin{matrix}
1,\underbrace{x,\ldots,x}_{m+1}\\
\underbrace{x+1,\ldots,x+1}_{m+1}
\end{matrix};-1
\right).
}
\]

An independent integral representation is

\[
\beta^{(m)}(x)=
\int_0^1
\frac{t^{x-1}(\ln t)^m}{1+t}\,dt.
\]

Consequently, the Nielsen beta function is completely monotonic:

\[
\boxed{
(-1)^m\beta^{(m)}(x)>0,
\qquad x>0,\quad m=0,1,2,\ldots
}
\]

### 4. Numerical verification

The script `hypergeometric_connection.py` provides numerical
verification of:

- The original hypergeometric representation.
- The representation obtained through Pfaff's transformation.
- The generalized hypergeometric formulas for derivatives of orders
  \(m=0,\ldots,4\).
- Complete monotonicity for derivative orders \(m=0,\ldots,5\).

The numerical results are compared with independent digamma and
integral representations using arbitrary-precision arithmetic
provided by `mpmath`.


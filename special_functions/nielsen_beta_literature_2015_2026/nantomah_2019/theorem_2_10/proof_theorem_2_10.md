# Theorem 2.10 — Analytical Proof

## 1. Source

K. Nantomah (2019), *New Inequalities for Nielsen's Beta Function*,
Theorem 2.10, inequalities (15) and (16), page 777.

## 2. Definitions

The Nielsen beta function is
\[
\beta(x)=\int_0^\infty \frac{e^{-xt}}{1+e^{-t}}\,dt,
\qquad x>0.
\]

The trigamma function is
\[
\psi'(x)=\sum_{n=0}^{\infty}\frac{1}{(n+x)^2},
\qquad x>0.
\]

Using the integral representation,
\[
\psi'(x)=\int_0^\infty
\frac{t e^{-xt}}{1-e^{-t}}\,dt.
\]

## 3. Inequality (15)

We aim to establish
\[
\frac14\psi'\left(\frac{x+1}{2}\right)
<
\beta(x)
<
\frac14\psi'\left(\frac{x}{2}\right).
\]

Using the series representation,
\[
\beta(x)=\sum_{n=0}^\infty
\left(\frac1{2n+x}-\frac1{2n+x+1}\right).
\]

By the mean value theorem, for each \(n\geq0\), there exists
\(\theta_n\in(0,1)\) such that
\[
\frac1{2n+x}-\frac1{2n+x+1}
=\frac1{(2n+x+\theta_n)^2}.
\]

Consequently,
\[
\frac1{(2n+x+1)^2}
<
\frac1{2n+x}-\frac1{2n+x+1}
<
\frac1{(2n+x)^2}.
\]

Summing over \(n\geq0\), we obtain
\[
\sum_{n=0}^\infty\frac1{(2n+x+1)^2}
<
\beta(x)
<
\sum_{n=0}^\infty\frac1{(2n+x)^2}.
\]

Since
\[
\sum_{n=0}^\infty\frac1{(2n+x)^2}
=\frac14\psi'\left(\frac{x}{2}\right),
\]
we conclude that
\[
\boxed{
\frac14\psi'\left(\frac{x+1}{2}\right)
<
\beta(x)
<
\frac14\psi'\left(\frac{x}{2}\right).
}
\]

## 4. Inequality (16): Analytical Proof

We aim to establish
\[
\frac14\psi'\left(\frac{x}{2}+\frac14\right)
<
\beta(x)
<
\frac18\left[
\psi'\left(\frac{x}{2}\right)
+\psi'\left(\frac{x}{2}+\frac12\right)
\right].
\]

From the series representation,
\[
\beta(x)=\sum_{n=0}^{\infty}
\left(\frac1{2n+x}-\frac1{2n+x+1}\right).
\]

For \(a>0\), define
\[
f_a(u)=\frac1{(a+u)^2},\qquad 0\leq u\leq1.
\]

We have
\[
f_a''(u)=\frac6{(a+u)^4}>0.
\]
Thus, \(f_a\) is strictly convex on \([0,1]\).

By the strict midpoint inequality for convex functions,
\[
f_a\left(\frac12\right)
<
\int_0^1 f_a(u)\,du.
\]

Also, by the strict Hermite–Hadamard inequality,
\[
\int_0^1 f_a(u)\,du
<
\frac{f_a(0)+f_a(1)}2.
\]

Since
\[
\int_0^1\frac{du}{(a+u)^2}
=\frac1a-\frac1{a+1},
\]
we obtain
\[
\frac1{(a+\frac12)^2}
<
\frac1a-\frac1{a+1}
<
\frac12\left(\frac1{a^2}+\frac1{(a+1)^2}\right).
\]

Taking \(a=2n+x\), we get
\[
\frac1{(2n+x+\frac12)^2}
<
\frac1{2n+x}-\frac1{2n+x+1}
<
\frac12\left[
\frac1{(2n+x)^2}
+\frac1{(2n+x+1)^2}
\right].
\]

Summing over \(n\geq0\), and using
\[
\sum_{n=0}^{\infty}\frac1{(2n+x+\frac12)^2}
=
\frac14\psi'\left(\frac{x}{2}+\frac14\right),
\]
together with
\[
\sum_{n=0}^{\infty}\frac1{(2n+x)^2}
=\frac14\psi'\left(\frac{x}{2}\right)
\]
and
\[
\sum_{n=0}^{\infty}\frac1{(2n+x+1)^2}
=
\frac14\psi'\left(\frac{x}{2}+\frac12\right),
\]
we conclude that
\[
\boxed{
\frac14\psi'\left(\frac{x}{2}+\frac14\right)
<
\beta(x)
<
\frac18\left[
\psi'\left(\frac{x}{2}\right)
+\psi'\left(\frac{x}{2}+\frac12\right)
\right].
}
\]

Both inequalities are strict for every \(x>0\).

## 5. Sharpness Comparison

We now compare the bounds in (15) and (16).

### 5.1 Comparison of the lower bounds

For every \(n\geq0\) and \(x>0\),
\[
2n+x+\frac12<2n+x+1.
\]
Consequently,
\[
\frac1{(2n+x+\frac12)^2}
>
\frac1{(2n+x+1)^2}.
\]

Summing over \(n\geq0\), we obtain
\[
\boxed{
\frac14\psi'\left(\frac{x}{2}+\frac14\right)
>
\frac14\psi'\left(\frac{x+1}{2}\right).
}
\]

Thus, the lower bound in (16) is strictly sharper than the lower bound in (15).

### 5.2 Comparison of the upper bounds

For every \(n\geq0\) and \(x>0\),
\[
\frac12\left[
\frac1{(2n+x)^2}
+\frac1{(2n+x+1)^2}
\right]
<
\frac1{(2n+x)^2}.
\]

Summing over \(n\geq0\), we obtain
\[
\boxed{
\frac18\left[
\psi'\left(\frac{x}{2}\right)
+\psi'\left(\frac{x}{2}+\frac12\right)
\right]
<
\frac14\psi'\left(\frac{x}{2}\right).
}
\]

Thus, the upper bound in (16) is strictly sharper than the upper bound in (15).

Therefore, the second pair of inequalities provides strictly sharper lower and upper bounds for \(\beta(x)\) than the first pair, for every \(x>0\).

## 6. Verification Status

- Inequality (15): analytical proof established.
- Inequality (16): analytical proof established using the strict Hermite–Hadamard inequality.
- Sharpness comparison: analytically established.
- High-precision numerical verification: pending.
- Graphical verification: pending.

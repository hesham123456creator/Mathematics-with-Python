# Nantomah (2019), Theorem 2.3

## 1. Original statement

**Source:** K. Nantomah, "New Inequalities for Nielsen's Beta Function,"
*Communications in Mathematics and Applications*, 10(4) (2019), 773–781,
Theorem 2.3, inequality (11), p. 775.

For \(x>0\) and \(0\le r<s\),
\[
\boxed{
\frac{s-r}{2(x+s)^2}
<
\beta(x+r)-\beta(x+s)
<
\frac{s-r}{(x+r)^2}.
}
\tag{11}
\]

Here \(\beta\) denotes Nielsen's beta function.

## 2. Preliminary properties

Theorem 2.1, inequality (8), of the same paper gives
\[
-\frac{1}{t^2}<\beta'(t)<-\frac{1}{2t^2},
\qquad t>0.
\tag{1}
\]

Moreover, the integral representation
\[
\beta(t)=\int_0^\infty\frac{e^{-tu}}{1+e^{-u}}\,du
\]
allows differentiation under the integral sign and gives
\[
\beta''(t)=\int_0^\infty
\frac{u^2e^{-tu}}{1+e^{-u}}\,du>0,
\qquad t>0.
\]
Thus \(\beta'\) is strictly increasing on \((0,\infty)\).

## 3. Independent analytical proof

Fix \(x>0\) and \(0\le r<s\). By the mean value theorem, there exists
\(c\in(x+r,x+s)\) such that
\[
\frac{\beta(x+s)-\beta(x+r)}{s-r}=\beta'(c).
\]

Since \(\beta'\) is strictly increasing,
\[
\beta'(x+r)<\beta'(c)<\beta'(x+s).
\]

Using (1) at the two endpoints, we obtain
\[
-\frac{1}{(x+r)^2}
<
\beta'(x+r)
<
\beta'(c)
<
\beta'(x+s)
<
-\frac{1}{2(x+s)^2}.
\]

Consequently,
\[
-\frac{1}{(x+r)^2}
<
\frac{\beta(x+s)-\beta(x+r)}{s-r}
<
-\frac{1}{2(x+s)^2}.
\]

Multiplying by the positive number \(s-r\), and then rearranging, yields
\[
\boxed{
\frac{s-r}{2(x+s)^2}
<
\beta(x+r)-\beta(x+s)
<
\frac{s-r}{(x+r)^2}.
}
\]

This proves Theorem 2.3. Both inequalities are strict.

## 4. Source proof versus independent proof

The published proof uses the mean value theorem, the monotonicity of
\(\beta'\), and inequality (8) of Theorem 2.1.

The proof above makes the strict convexity justification explicit through
the positive integral representation of \(\beta''\).

## 5. Verification status

Analytical proof: established.

High-precision numerical verification: pending.

Graphical illustration: pending.

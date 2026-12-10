# Rigorous Sign Analysis of H(t)

## 1. Definitions

For \(t>0\), define

\[
K'(t)=-\frac{1}{t^2}
+\frac{e^{-t/2}(1+e^{-t})}
{2(1-e^{-t})^2},
\]

and put \(q=e^{-t}\). Define

\[
F(t)=
\sum_{n=1}^{6}\frac{n}{2^n}(1-q)^{n-1}
+\frac{14}{128}(1-q)^6,
\]

\[
P(t)=qF(t),
\qquad
H(t)=12K'(t)-P(t).
\]

The apparent singularity of \(K'(z)\) at \(z=0\) is removable. Indeed,

\[
K'(z)=-\frac{1}{z^2}
+\frac{\cosh(z/2)}{4\sinh^2(z/2)}
\]

has a Taylor expansion at the origin. Its other singularities are outside the disk \(|z|\leq 2\).

The purpose of this note is to establish the sign of \(H\) on
\(0<t\leq20\) and the existence and uniqueness of its zero in
\((5.16,5.18)\).

## 2. Cauchy estimate for \(K'\)

Let \(z=x+iy\), with \(|z|=2\). We use

\[
|\sinh(z/2)|^2
=\sinh^2(x/2)+\sin^2(y/2).
\]

Since \(|y|\leq2<\pi\), the elementary sine inequality gives

\[
|\sin(y/2)|\geq\frac{|y|}{\pi}.
\]

Also, \(|\sinh(x/2)|\geq |x|/2\geq |x|/\pi\).
Consequently,

\[
|\sinh(z/2)|^2
\geq\frac{x^2+y^2}{\pi^2}
=\frac{4}{\pi^2}.
\]

Furthermore,

\[
|\cosh(z/2)|^2
=\sinh^2(x/2)+\cos^2(y/2)
\leq\cosh^2(1).
\]

It follows that

\[
\begin{aligned}
|K'(z)|
&\leq\frac14+
\frac{\pi^2\cosh(1)}{16}\\
&<\frac54.
\end{aligned}
\]

The final inequality follows from the elementary estimates
\(\pi<22/7\) and \(\cosh(1)<31/20\).

Thus, on \(|z|=2\),

\[
|12K'(z)|<15.
\]

By the Cauchy coefficient estimate, if the Taylor polynomial of
\(K'\) is retained through degree 20, then for \(0\leq t<2\),

\[
\left|12K'(t)-12\sum_{k=0}^{20}c_kt^k\right|
\leq
15\frac{(t/2)^{21}}{1-t/2},
\]

where \(c_k\) are the Taylor coefficients of \(K'\).

This is the remainder bound used in the stable interval evaluation
on \([0.1,1]\).

## 3. Analytical positivity near the origin

Write the Taylor expansion

\[
H(t)=\sum_{k=0}^{21}h_kt^k+R_{21}(t).
\]

Exact symbolic expansion gives

\[
h_0=h_1=h_3=0,\qquad h_2=\frac{13}{160},
\]

and

\[
|h_k|<2,\qquad 4\leq k\leq21.
\]

The exact coefficients used to verify these inequalities are:

| \(k\) | \(h_k\) |
|---:|---:|
| 0 | \(0\) |
| 1 | \(0\) |
| 2 | \(13/160\) |
| 3 | \(0\) |
| 4 | \(-305/16128\) |
| 5 | \(0\) |
| 6 | \(-31829/614400\) |
| 7 | \(1/4\) |
| 8 | \(-26096333/45416448\) |
| 9 | \(85/96\) |
| 10 | \(-20950884880717/20288765952000\) |
| 11 | \(467/480\) |
| 12 | \(-5769931973/7474249728\) |
| 13 | \(1835/3456\) |
| 14 | \(-48308231954928283/149425200562176000\) |
| 15 | \(428347/2419200\) |
| 16 | \(-57979748714362289119/656528624738264678400\) |
| 17 | \(3449779/85155840\) |
| 18 | \(-168296584579422057713/9768138825321676800000\) |
| 19 | \(510991697/74724249600\) |
| 20 | \(-5434576510871309735077/2133632766941601988608000\) |
| 21 | \(56713669/63402393600\) |

### 3.1. Cauchy bound for the full remainder

On \(|z|=2\), let \(q=e^{-z}\). Then

\[
|q|\leq e^2<8,\qquad |1-q|\leq1+e^2<9.
\]

Therefore,

\[
|P(z)|
\leq
8\left[
\sum_{n=1}^{6}\frac{n}{2^n}9^{n-1}
+\frac{14}{128}9^6
\right]
=\frac{4153919}{8}.
\]

Combining this with the bound for \(12K'\),

\[
|H(z)|
\leq 15+\frac{4153919}{8}
=\frac{4154039}{8}
<600000.
\]

The Cauchy remainder estimate after degree 21 is consequently

\[
|R_{21}(t)|
\leq600000\frac{(t/2)^{22}}{1-t/2},
\qquad 0\leq t<2.
\]

### 3.2. Positive lower bound

For \(0<t\leq0.1\), the coefficient bounds give

\[
\begin{aligned}
H(t)
&\geq\frac{13}{160}t^2
-2\sum_{k=4}^{21}t^k
-600000\frac{(t/2)^{22}}{1-t/2}\\
&\geq t^2\left[
\frac{13}{160}
-\frac{2t^2}{1-t}
-\frac{600000}{2^{22}}
 \frac{t^{20}}{1-t/2}
\right].
\end{aligned}
\]

The two subtracted functions in the brackets are increasing for
\(0<t\leq0.1\). Hence the bracket is bounded below by its value at
\(t=0.1\).

Exact rational arithmetic gives

\[
B(0.1)=
\frac{1058406399999999999973}
{17930649600000000000000}>0.
\]

It follows that

\[
\boxed{H(t)>0\quad(0<t\leq0.1).}
\]

## 4. Stable interval verification on [0.1, 1]

Direct interval evaluation of the expression for \(K'\) can suffer
from cancellation near the origin. The stable method instead evaluates
the Taylor polynomial of \(K'\) through degree 20 by Horner's method
and encloses its remainder using

\[
15\frac{(b/2)^{21}}{1-b/2},
\]

where \(b\) is the right endpoint of the interval under consideration.

The function \(P\) is evaluated directly using interval arithmetic.

Using 40-digit interval arithmetic and 900 subintervals of width
\(0.001\), the computation certifies

\[
\boxed{H(t)>0\quad(0.1\leq t\leq1).}
\]

Together with Section 3, this gives

\[
\boxed{H(t)>0\quad(0<t\leq1).}
\]

## 5. Interval sign verification away from the origin

The direct interval formula is used on the following compact
intervals, subdivided into intervals of width \(0.001\).

### Positive interval

The computation certifies

\[
\boxed{H(t)>0\quad(1\leq t\leq5.16)}
\]

using 4160 subintervals.

Combining this result with Sections 3 and 4 gives

\[
\boxed{H(t)>0\quad(0<t\leq5.16).}
\]

### Negative interval

The computation certifies

\[
\boxed{H(t)<0\quad(5.18\leq t\leq20)}
\]

using 14820 subintervals.

## 6. Uniqueness of the zero

Differentiating \(H(t)=12K'(t)-P(t)\) gives

\[
H'(t)=12K''(t)-P'(t).
\]

With \(q=e^{-t}\), put

\[
g(t)=\frac{e^{-t/2}(1+q)}{2(1-q)^2}.
\]

Then

\[
K''(t)=\frac{2}{t^3}
+g(t)\left(
-\frac12-\frac{q}{1+q}-\frac{2q}{1-q}
\right).
\]

Writing \(P(t)=qF(t)\), we have

\[
P'(t)=q(F'(t)-F(t)).
\]

These expressions are evaluated using interval arithmetic.
The derivative verification on 20 subintervals of width \(0.001\)
certifies

\[
\boxed{H'(t)<0\quad(5.16\leq t\leq5.18).}
\]

The function \(H\) is continuous on this interval. The sign
certificates give

\[
H(5.16)>0,\qquad H(5.18)<0.
\]

By the intermediate value theorem, there exists a zero
\(t_0\in(5.16,5.18)\). Since \(H'(t)<0\) throughout this interval,
the zero is unique there.

The sign certificates on the intervals outside this bracket also
exclude any other zero in \((0,20)\). Therefore,

\[
\boxed{\text{\(H\) has exactly one zero in }(0,20),
\text{ and it belongs to }(5.16,5.18).}
\]

No conclusion about zeros for \(t>20\) is asserted here.

## 7. Computational reproducibility and scope

The interval calculations are implemented in
`verify_H_intervals.py` using `mpmath.iv` at 40 decimal digits.
The exact Taylor coefficients are generated with SymPy rational
arithmetic.

The recorded verification results are:

- \(H>0\) on \([1,5.16]\): 4160 subintervals.
- \(H<0\) on \([5.18,20]\): 14820 subintervals.
- \(H'<0\) on \([5.16,5.18]\): 20 subintervals.
- Stable \(H>0\) on \([0.1,1]\): 900 subintervals.
- Analytical \(H>0\) on \((0,0.1]\): exact rational lower bound.

The ordinary direct interval evaluation near the origin may fail to
certify a sign because its enclosure is too wide. Such a failure is
inconclusive; it does not imply that \(H\) is negative. The stable
Taylor method and the analytical origin estimate address this issue.

For publication-grade computer-assisted proof, the outward rounding
and interval guarantees of the numerical implementation should be
independently documented or reproduced with a validated interval
arithmetic package.

Finally, this note establishes properties of the explicitly defined
function \(H\). A mathematical connection between this function and
the Nielsen beta function has not yet been established and is not
claimed here.

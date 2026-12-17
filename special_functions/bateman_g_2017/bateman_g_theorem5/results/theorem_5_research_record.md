# Theorem 5: Admissible Parameter Interval and Error Bound for Bateman's G-Function

## 1. Source and research scope

**Source:** Mansour Mahmoud, Ahmed Talat, and Hesham Moustafa, “Some Approximations of the Bateman's G-function,” *Journal of Computational Analysis and Applications*, Vol. 23, No. 6 (2017), pp. 1165–1178.

**Result studied:** Theorem 5, printed pages 1176–1177.

This research record examines the published theorem, its dependence on Lemmas 4.3 and 4.4, the algebraic implications used in its proof, and independent high-precision numerical checks.

The published analytical argument and the computational checks are kept distinct.

## 2. Definitions

The Bateman G-function is defined, for \(x>0\), by

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right),
\]

where \(\psi\) denotes the digamma function.

Its integral representation is

\[
G(x)=2\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

The approximation considered in the paper is

\[
M(\mu,x)=
\ln\left(1+\frac{1}{x+\mu}\right)
+\frac{2}{x(x+1)},
\]

and its error is

\[
e_\mu(x)=G(x)-M(\mu,x).
\]

Define the reference error

\[
a(x)=G(x)-\frac1x-\frac{1}{2x^2}.
\]

## 3. Published statement of Theorem 5

Let

\[
x_1\simeq 2.6925094.
\]

For each fixed \(x>x_1\), define

\[
I_x=(L(x),U(x)),
\]

where

\[
L(x)=
\frac{1}{
\exp\left(
-\frac{2}{x(x+1)}
+\frac1x+\frac{1}{2x^2}
\right)-1
}-x
\]

and

\[
U(x)=
\frac{1}{
\exp\left(
2G(x)-\frac{2}{x(x+1)}
-\frac1x-\frac{1}{2x^2}
\right)-1
}-x.
\]

Theorem 5 asserts that \(I_x\) is a nonempty open interval contained in

\[
\left(1,\frac{4}{e^2-4}\right),
\]

and, for every \(\mu\in I_x\),

\[
\boxed{
|e_\mu(x)|
<
\left|
G(x)-\frac1x-\frac{1}{2x^2}
\right|.
}
\]

The parameter interval depends on the fixed value of \(x\). The theorem does not assert that one constant parameter works for every \(x>x_1\).

## 4. Analytical proof

### 4.1 The endpoint functions

For convenience, write

\[
A(x)=
-\frac{2}{x(x+1)}
+\frac1x+\frac{1}{2x^2}
\]

and

\[
B(x)=
2G(x)-\frac{2}{x(x+1)}
-\frac1x-\frac{1}{2x^2}.
\]

Then

\[
L(x)=\frac1{e^{A(x)}-1}-x,
\qquad
U(x)=\frac1{e^{B(x)}-1}-x.
\]

Direct algebra gives

\[
\boxed{
A(x)=\frac{2x^2-x+1}{2x^2(x+1)}.
}
\]

The numerator is positive for all real \(x\), since its discriminant is

\[
(-1)^2-4(2)(1)=-7<0.
\]

Consequently,

\[
A(x)>0,\qquad x>0.
\]

The positivity of \(B(x)\) on the theorem's domain follows from the preceding published results, in particular Lemma 4.4.

### 4.2 Nonemptiness and interval inclusion

The paper establishes the following two endpoint inequalities.

**Lemma 4.3, inequality (25):**

For \(x>x_0\simeq2.5315129\),

\[
U(x)>L(x)>1.
\]

**Lemma 4.4, inequality (26):**

For \(x>x_1\simeq2.6925094\),

\[
U(x)<\frac4{e^2-4}.
\]

Since \(x_1>x_0\), both results apply whenever \(x>x_1\). Therefore,

\[
\boxed{
1<L(x)<U(x)<\frac4{e^2-4}.
}
\]

It follows that \(I_x=(L(x),U(x))\) is nonempty and satisfies the interval inclusion claimed in Theorem 5.

This is the analytical interval argument from the original paper. The numerical endpoint tests below are independent diagnostics, not substitutes for these lemmas.

### 4.3 Verification of equation (27)

Take \(\mu>L(x)\). Since \(A(x)>0\),

\[
\frac1{e^{A(x)}-1}<x+\mu.
\]

All quantities being positive, this is equivalent to

\[
e^{A(x)}-1>\frac1{x+\mu}.
\]

Taking logarithms gives

\[
A(x)>
\ln\left(1+\frac1{x+\mu}\right).
\]

Using the definition of \(M\), this becomes

\[
-M(\mu,x)>
-\frac1x-\frac1{2x^2}.
\]

Adding \(G(x)\) gives

\[
\boxed{
G(x)-M(\mu,x)>
G(x)-\frac1x-\frac1{2x^2}.
}
\tag{27}
\]

Thus the lower endpoint of the admissible interval yields the lower bound for the approximation error.

### 4.4 Verification of equation (28)

Take \(\mu<U(x)\). On the theorem's domain, \(B(x)>0\), so

\[
x+\mu<
\frac1{e^{B(x)}-1}.
\]

Again, all quantities are positive. Therefore,

\[
\frac1{x+\mu}>e^{B(x)}-1,
\]

and hence

\[
\ln\left(1+\frac1{x+\mu}\right)>B(x).
\]

Substituting the definition of \(B(x)\) into \(M\) yields

\[
M(\mu,x)>
2G(x)-\frac1x-\frac1{2x^2}.
\]

Consequently,

\[
\boxed{
G(x)-M(\mu,x)<
-G(x)+\frac1x+\frac1{2x^2}.
}
\tag{28}
\]

Thus the upper endpoint yields the upper bound for the approximation error.

### 4.5 Completion of the proof

Combining (27) and (28), for every \(\mu\in I_x\),

\[
a(x)<e_\mu(x)<-a(x).
\]

The published inequality (6) states that

\[
\frac1{2x^2+\frac32}
<
G(x)-\frac1x
<
\frac1{2x^2},
\qquad x>0.
\]

Its upper bound gives

\[
a(x)=G(x)-\frac1x-\frac1{2x^2}<0.
\]

Therefore,

\[
a(x)<e_\mu(x)<-a(x)
\]

implies

\[
\boxed{
|e_\mu(x)|<-a(x)=|a(x)|.
}
\]

This is precisely the error estimate in Theorem 5.

## 5. Independent numerical verification

### 5.1 Computational environment

- Python
- mpmath
- Working precision: 80 decimal digits in the final verification script
- Digamma function evaluated using `mp.digamma`
- Exponential differences evaluated using `mp.expm1`
- Logarithms evaluated using `mp.log1p`

The script is:

`verification/verify_theorem_5.py`

### 5.2 Endpoint verification

The upper endpoint of the parameter range is

\[
\frac4{e^2-4}
=
1.1802696335602473693057123403\ldots
\]

The following values were obtained:

| \(x\) | \(L(x)\) | \(U(x)\) | \(U(x)-L(x)\) |
|---:|---:|---:|---:|
| 2.7 | 1.0082315992 | 1.1464034880 | 0.1381718887 |
| 3 | 1.0185032948 | 1.1256626126 | 0.1071593178 |
| 5 | 1.0345119040 | 1.0662750778 | 0.0317631738 |
| 10 | 1.0255585471 | 1.0320643245 | 0.0065057774 |
| 100 | 1.0032580605 | 1.0033095635 | 0.0000515030 |

All five tests satisfy

\[
1<L(x)<U(x)<\frac4{e^2-4}.
\]

The interval widths decrease across these sampled points. This observation is numerical and is not asserted here as a theorem for all \(x>x_1\).

### 5.3 Direct error-bound verification

For each tested \(x\), the parameter was chosen as the midpoint

\[
\mu(x)=\frac{L(x)+U(x)}2.
\]

The calculated errors were:

| \(x\) | \(\mu(x)\) | \(|e_{\mu(x)}(x)|\) | \(|a(x)|\) |
|---:|---:|---:|---:|
| 2.7 | 1.0773175436 | \(6.2709559\times10^{-5}\) | \(3.8294738\times10^{-3}\) |
| 3 | 1.0720829537 | \(3.0773004\times10^{-5}\) | \(2.5945278\times10^{-3}\) |
| 5 | 1.0503934909 | \(9.0795395\times10^{-7}\) | \(3.7230555\times10^{-4}\) |
| 10 | 1.0288114358 | \(6.9313866\times10^{-9}\) | \(2.4519850\times10^{-5}\) |
| 100 | 1.0032838120 | \(6.3414190\times10^{-16}\) | \(2.4995002\times10^{-9}\) |

The margin

\[
|a(x)|-|e_{\mu(x)}(x)|
\]

was positive in every test.

The 80-digit verification script reported:

`ALL NUMERICAL TESTS PASSED.`

These tests confirm the implementation and illustrate the strict inequality at the selected points. They do not independently establish the inequality over the entire continuous domain.

## 6. Graphical verification

Two figures were generated using `verification/plot_theorem_5.py`.

### Figure 1: Admissible parameter interval

File:

`plots/theorem_5_admissible_interval.png`

The figure displays:

- \(L(x)\), the lower endpoint;
- \(U(x)\), the upper endpoint;
- the midpoint parameter;
- the shaded admissible interval;
- the constant boundaries \(1\) and \(4/(e^2-4)\).

The plot uses a logarithmic horizontal axis and covers \(2.7\leq x\leq1000\).

### Figure 2: Approximation error comparison

File:

`plots/theorem_5_error_comparison.png`

The figure compares

\[
|e_{\mu(x)}(x)|
\]

with

\[
\left|G(x)-\frac1x-\frac1{2x^2}\right|.
\]

Both axes are logarithmic. The plotted midpoint approximation error remains below the reference error throughout the sampled plotting range.

The figures are visual diagnostics and do not replace the analytical proof.

## 7. Final conclusions

Theorem 5 has been examined at three levels:

1. **Published analytical argument:** The interval inclusion follows from Lemmas 4.3 and 4.4, and the error estimate follows from equations (27) and (28), together with inequality (6).
2. **Independent algebraic examination:** The endpoint transformations and the two error inequalities have been derived explicitly.
3. **Numerical and graphical checks:** The Python implementation passed its 80-digit tests at five selected points, and both research plots were generated and visually inspected.

The analytical proof establishes the theorem for every fixed \(x>x_1\) and every \(\mu\in I_x\). The computational tests provide independent numerical support at the stated sample points.

## 8. Reproducibility

Run the numerical verification:

```bash
python special_functions/bateman_g_2017/bateman_g_theorem5/verification/verify_theorem_5.py
```

Generate the plots:

```bash
python special_functions/bateman_g_2017/bateman_g_theorem5/verification/plot_theorem_5.py
```

## 9. Research files

```text
bateman_g_theorem5/
├── plots/
│   ├── theorem_5_admissible_interval.png
│   └── theorem_5_error_comparison.png
├── results/
│   └── theorem_5_research_record.md
└── verification/
    ├── verify_theorem_5.py
    └── plot_theorem_5.py
```

**Status:** Analytical proof reviewed; numerical verification passed; both figures generated and visually inspected.

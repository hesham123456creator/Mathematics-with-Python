# Exactly Two Simple Zeros of a Digamma Function in a Vertical Strip

## 1. Main Result

Consider
\[
D(s)=s\left[
\psi\left(\frac{s+1}{2}\right)
-\psi\left(\frac{s}{2}\right)
\right],
\]
where \(\psi\) is the digamma function.

The main result establishes that \(D(s)\) has exactly two zeros in
\[
-2<\operatorname{Re}(s)<-1.
\]

The zeros form a conjugate pair, numerically approximated by
\[
s_\pm\approx
-1.3465164914758603341
\pm1.0551600642781702897\,i.
\]

Both zeros are simple.

## 2. Proof Strategy

The proof combines analytic localization, the argument principle,
rigorous interval arithmetic, and local fixed-point certification.

### 2.1 Analytic Localization

An integral representation gives the bound
\[
|\operatorname{Im}(s)|
<
\sqrt{\frac32+\frac{4(10+7\sqrt7)}{54}}
\approx1.9006871891.
\]

Thus all zeros in the open strip lie inside the rectangle
\[
-2<\operatorname{Re}(s)<-1,\qquad
|\operatorname{Im}(s)|<3.1944.
\]

### 2.2 Holomorphic Regularization

Define
\[
F(s)=(s+1)(s+2)D(s).
\]

Using the digamma recurrence relation,
\[
\begin{aligned}
F(s)={}&s(s+1)(s+2)
\left[
\psi\left(\frac{s+5}{2}\right)
-\psi\left(\frac{s+4}{2}\right)
-\frac{2}{s+3}
\right]\\
&+2(s^2+2s+2).
\end{aligned}
\]

This function is holomorphic on a neighborhood of the closed
rectangle
\[
-2\leq\operatorname{Re}(s)\leq-1,\qquad
|\operatorname{Im}(s)|\leq3.1944.
\]

### 2.3 Boundary Certification

The horizontal and vertical boundary segments are certified to be
nonzero using rigorous Arb interval enclosures.

Each segment image is enclosed in a disk excluding the origin.
This also justifies the homotopy from the continuous boundary image
to its polygonal approximation.

The horizontal and vertical certifications each use 2,000
subsegments per side. All 8,000 boundary segments pass.

### 2.4 Winding Number

The full-strip winding certification uses 2,000 subdivisions on
each side, giving 8,000 polygon edges.

The total argument-change enclosure is
\[
12.56637061435917295385057353311801153678867759750042328
\]
with a rigorous error enclosure of approximately \(5.31\times10^{-54}\).

The winding-number enclosure is
\[
2.000000000000000000000000000000000000000000000000000000
\]
with a rigorous error enclosure of approximately \(2.25\times10^{-55}\).

Thus the polygon winding number is rigorously certified as \(2\).

By the argument principle, \(F\) has exactly two zeros, counted
with multiplicity, inside the rectangle.

### 2.5 Local Certification

The refined interval Newton/Banach fixed-point certification
establishes one zero in each of two disjoint boxes.

The coordinate half-width is \(10^{-12}\). For each box, the
computed contraction factor satisfies
\[
Q<8.93\times10^{-10}<1.
\]

The fixed-point image lies strictly inside the corresponding box.
Consequently, each box contains exactly one zero.

The contraction estimate also implies that the derivative does
not vanish in either box. Hence both zeros are simple.

Together with the global count, these two local certifications
account for all zeros in the strip.

## 3. Corollary for the Classical Nielsen Beta Function


The classical Nielsen beta function is defined by
\[
\beta(s)=\frac12\left[
\psi\left(\frac{s+1}{2}\right)
-\psi\left(\frac{s}{2}\right)
\right].
\]

Therefore,
\[
D(s)=2s\beta(s).
\]

Since \(s\neq0\) throughout the strip
\[
-2<\operatorname{Re}(s)<-1,
\]
the zeros of \(D(s)\) and \(\beta(s)\) coincide there, with the
same multiplicities.

Consequently, the classical Nielsen beta function has exactly
two zeros in this strip. They are the conjugate pair
\[
s_\pm\approx
-1.3465164914758603341
\pm1.0551600642781702897\,i,
\]
and both are simple.

This is a direct corollary of the main theorem.

## 4. Certification Scripts

| File | Purpose |
|---|---|
| `certify_full_strip_horizontal.py` | Certifies nonvanishing on the horizontal boundary sides. |
| `certify_full_strip_vertical.py` | Certifies nonvanishing on the vertical boundary sides. |
| `certify_full_strip_winding.py` | Certifies the polygon winding number for the full rectangle. |
| `certify_two_zeros_interval_newton_refined.py` | Certifies the two local zeros and their simplicity. |
| `verification_results_audited.txt` | Stores the consolidated output of the four certification scripts. |

## 5. Requirements

The scripts use:

- Python
- `python-flint` version `0.9.0`
- Arb and Acb interval arithmetic
- Python standard-library `decimal` module

Install the dependency with:

```bash
python -m pip install python-flint==0.9.0
```

## 6. Reproducing the Certifications

From this directory, run the four scripts individually:

```bash
python certify_full_strip_horizontal.py
python certify_full_strip_vertical.py
python certify_full_strip_winding.py
python certify_two_zeros_interval_newton_refined.py
```

To reproduce all four certifications and save their combined output
in `verification_results_audited.txt`, run:

```bash
{
    python certify_full_strip_horizontal.py
    python certify_full_strip_vertical.py
    python certify_full_strip_winding.py
    python certify_two_zeros_interval_newton_refined.py
} | tee verification_results_audited.txt
```

The consolidated record contains the boundary results, winding
number enclosure, and both local fixed-point certificates.

## 7. Main Manuscript

The accompanying manuscript is:

`two_simple_zeros_digamma_strip.pdf`

The LaTeX source is:

`two_simple_zeros_digamma_strip.tex`

## 8. Research Status

The proof combines:

1. Analytic localization of all possible zeros.
2. Holomorphic regularization on the closed rectangle.
3. Rigorous nonvanishing certification on the boundary.
4. A winding-number computation giving a global zero count of two.
5. Two disjoint local fixed-point certificates proving existence,
   uniqueness, and simplicity of both zeros.

The four scripts provide the interval-certification components of
the proof. Their consolidated audited output is preserved in
`verification_results_audited.txt`.

The result also yields the corresponding two-zero theorem for the
classical Nielsen beta function in the same vertical strip.

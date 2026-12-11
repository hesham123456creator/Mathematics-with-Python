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

### 2.4 Winding Number

The full-strip winding certification uses 2,000 subdivisions on
each side, giving 8,000 polygon edges.

The reported total argument-change enclosure is centered at
\(4\pi\), and the winding-number enclosure contains only the integer
\(2\).

By the argument principle, \(F\) has exactly two zeros, counted
with multiplicity, inside the rectangle.

### 2.5 Local Certification

The refined interval Newton/Banach fixed-point certification
establishes one zero in each of two disjoint boxes.

The coordinate half-width is \(10^{-12}\). The reported contraction
and image bounds establish existence and uniqueness in each box.
The derivative is nonzero there, so both zeros are simple.

Together with the global count, these two local certifications
account for all zeros in the strip.

## 3. Certification Scripts

| File | Purpose |
|---|---|
| `certify_full_strip_horizontal.py` | Certifies nonvanishing on the horizontal boundary sides. |
| `certify_full_strip_vertical.py` | Certifies nonvanishing on the vertical boundary sides. |
| `certify_full_strip_winding.py` | Certifies the polygon winding number for the full rectangle. |
| `certify_two_zeros_interval_newton_refined.py` | Certifies the two local zeros and their simplicity. |

## 4. Requirements

The scripts use:

- Python
- `python-flint` version `0.9.0`
- Arb and Acb interval arithmetic
- Python standard-library `decimal` module

Install the dependency with:

```bash
python -m pip install python-flint==0.9.0
```

## 5. Reproducing the Certifications

From this directory, run:

```bash
python certify_full_strip_horizontal.py
python certify_full_strip_vertical.py
python certify_full_strip_winding.py
python certify_two_zeros_interval_newton_refined.py
```


## 6. Main Manuscript

The accompanying manuscript is:

`two_simple_zeros_digamma_strip.pdf`

## 7. Research Status

The proof combines:

1. Analytic localization of all possible zeros.
2. Holomorphic regularization on the closed rectangle.
3. Rigorous nonvanishing certification on the boundary.
4. A winding-number computation giving a global zero count of two.
5. Two disjoint local fixed-point certificates proving that both zeros exist and are simple.

The four scripts provide the interval-certification components of the proof.

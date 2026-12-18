# On Some Inequalities of the Bateman's G-Function (2017)

## 1. Reference

**Authors:** Mansour Mahmoud and Hanan Almuashi

**Title:** On Some Inequalities of the Bateman's G-Function

**Journal:** Journal of Computational Analysis and Applications

**Volume:** 22  
**Number:** 4  
**Year:** 2017  
**Pages:** 672–683

**Source PDF:** `references/Mansour_Almuashi_2017.pdf`

This project is dedicated to a careful mathematical study and verification
of the results in this paper.

## 2. The Bateman G-Function

The paper defines

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right),
\]

where \(\psi\) is the digamma function.

For \(x>0\), its integral representation is

\[
G(x)=\int_0^\infty
\frac{2e^{-xt}}{1+e^{-t}}\,dt.
\]

We also use the Nielsen beta-function normalization

\[
G(x)=2\beta(x),
\]

where

\[
\beta(x)=\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

## 3. Project Objectives

The objectives are:

1. Study the inequalities and approximation formulas established
   in the 2017 paper.
2. Reconstruct the mathematical proofs carefully.
3. Verify the stated results symbolically and numerically.
4. Investigate remainder terms and their sharp bounds.
5. Generate clear graphs accompanying mathematically verified results.
6. Record any discrepancies between the paper's statements and
   independently established conclusions.
7. Preserve a clear distinction between published results,
   our derivations, and numerical evidence.

## 4. Theorem 1: Asymptotic Expansion and Remainder

Theorem 1 gives the expansion

\[
G(x)=\frac{1}{x}
+\sum_{n=1}^{m}
\frac{(2^{2n}-1)B_{2n}}{n x^{2n}}
+\frac{(2^{2m+2}-1)B_{2m+2}}
{(m+1)x^{2m+2}}\theta_1,
\]

where \(m=1,2,3,\ldots\).

The paper states that \(\theta_1\) is independent of \(x\)
and satisfies

\[
0<\theta_1<1.
\]

This statement and its proof require careful mathematical examination.

### 4.1 Our Remainder Investigation

Our independent derivation introduces the parameter

\[
\theta_m(x)=
\frac{(-1)^m(m+1)x^{2m+2}}
{(2^{2m+2}-1)|B_{2m+2}|}
\int_0^\infty R_m(t)e^{-xt}\,dt.
\]

The resulting representation is

\[
G(x)=\frac{1}{x}
+\sum_{n=1}^{m}
\frac{(2^{2n}-1)B_{2n}}{n x^{2n}}
+\frac{(2^{2m+2}-1)B_{2m+2}}
{(m+1)x^{2m+2}}\theta_m(x).
\]

The established bounds are

\[
0<\theta_m(x)<1,
\qquad x>0,\quad m\geq 1.
\]

**Important distinction:** This derivation gives an
\(x\)-dependent remainder parameter. It does not establish
that the parameter is independent of \(x\), as stated in the paper.

The constant-parameter assertion must therefore be investigated
separately.

### 4.2 Theorem 1 Research Files

The current investigation is organized in:

`theorem_1_remainder/`

It contains:

- `README.md`
- `proof_and_research_record.md`
- `verify_theorem1_remainder.py`
- `numerical_verification.csv`
- `verification_summary.txt`
- `theta_remainder_plot.png`

These files contain the derivation, numerical tests, verification
record, and visualization.

## 5. Research Methodology

For every theorem or inequality, we aim to:

1. Record the exact statement from the original paper.
2. Identify its assumptions and domain.
3. Reconstruct the proof step by step.
4. Check all algebraic and analytic transformations.
5. Perform high-precision numerical verification.
6. Investigate sharpness and possible improvements.
7. Generate appropriate graphs.
8. Document conclusions and unresolved questions.

Numerical agreement is supporting evidence, not a substitute
for a rigorous proof.

## 6. Project Structure

```text
mansour_2017/
│
├── README.md
│
├── references/
│   └── Mansour_Almuashi_2017.pdf
│
└── theorem_1_remainder/
    ├── README.md
    ├── proof_and_research_record.md
    ├── verify_theorem1_remainder.py
    ├── numerical_verification.csv
    ├── verification_summary.txt
    └── theta_remainder_plot.png

```

## 7. Research Principles

- The original paper is the primary reference.
- Published statements must be distinguished from our own results.
- Numerical tests alone do not constitute a proof.
- All computations must be reproducible.
- Every verified result should have a mathematical record and, where appropriate, a corresponding graph.
- Unresolved claims must remain explicitly identified as unresolved.

## 8. Current Status

**Theorem 1:** Remainder investigation initiated.

The x-dependent remainder representation and its bounds have been derived and numerically investigated. Further work is required to examine analytically the paper’s assertion that the remainder parameter is independent of x.

---

**Project:** `mansour_2017`  
**Research area:** Special Functions — Bateman’s G-Function  
**Primary reference:** Mahmoud and Almuashi (2017)

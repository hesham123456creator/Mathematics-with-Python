# Theorem 2 — Bateman's G-Function

## Research objective

Independent proof and numerical investigation of Theorem 2 from Mansour and Almuashi (2017).

## Main results

1. Strict upper and lower bounds proved using the partial-fraction expansion of tanh(t/2).
2. Positive integral representation of the signed remainder.
3. Strict monotonicity of every signed remainder.
4. First three higher-order asymptotic remainder coefficients.

## Numerical verification

Run from the repository root:

```bash
python special_functions/mansour_2017/theorem_2/verify_theorem2_remainder.py
```

Precision: 60 decimal digits using mpmath.

## Files

- `proof_and_research_record.md`: analytical proof and research record.
- `verify_theorem2_remainder.py`: numerical verification script.
- `numerical_results.csv`: computed numerical values.
- `signed_remainder_plot.png`: signed remainder graph.

## Verification status

- Analytical proof: recorded.
- Numerical sign checks: PASS.
- Numerical derivative checks: PASS.
- Asymptotic coefficient checks: consistent with theoretical limits.

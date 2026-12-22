# Nantomah (2019) — Theorem 2.19

## Overview

This folder contains the analytical proof, high-precision numerical verification, and graphical illustrations of Theorem 2.19.

## Analytical proof

See `proof_theorem_2_19.md`. The proof establishes strict inequalities using the integral representation and strict convexity of Nielsen beta, followed by the strict Hermite–Hadamard inequality.

## Numerical verification

Run `python verify_theorem_2_19.py`.

- Precision: 80 decimal digits.
- Test points: 1000 logarithmically spaced points.
- Interval: [1e-8, 1e8].
- Lower inequality: PASS.
- Upper inequality: PASS.
- Overall result: PASS.

## Figures

- `theorem_2_19_bounds.png`: logarithmic bounds comparison over [1e-8, 1e2].
- `theorem_2_19_margins.png`: positive logarithmic margins over [1e-8, 1e8].

Regenerate both figures using `python plot_theorem_2_19.py`.

## Reference

K. Nantomah, “New Inequalities for Nielsen’s Beta Function,” *Communications in Mathematics and Applications*, 10(4) (2019), 773–781.

DOI: https://doi.org/10.26713/cma.v10i4.1233

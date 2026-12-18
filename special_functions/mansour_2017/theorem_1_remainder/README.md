# Theorem 1 — 2017 paper: Nielsen beta normalization

Normalization: \(G(x)=2\beta(x)\), where \(\beta\) is the Nielsen beta function. The digamma-difference formula is equivalent.

Contents:
- `proof_and_research_record.md` — analytical derivation and research status.
- `verify_theorem1_remainder.py` — 70-digit numerical cross-check.
- `numerical_verification.csv` — detailed numerical results.
- `verification_summary.txt` — concise verification summary.
- `theta_remainder_plot.png` — graph of normalized remainder parameters.

Run in an environment with `mpmath`, `numpy`, and `matplotlib`:

```bash
python verify_theorem1_remainder.py
```

The code independently compares the digamma remainder with the integral of the exact positive kernel. Numerical checks support the derivation but do not replace the proof.

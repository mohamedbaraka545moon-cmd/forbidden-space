# Technical Note (v2)

See the accompanying PDF at the repository root:
`technical-note.pdf`

## Title
A Continuous Trigonometric Representation of Primality and Fibonacci Numbers
via Wilson's and Lucas's Conditions — with Mathematical Addendum.

## Structure
1. Introduction
2. Preliminaries
3. Main Results (Theorem 3.1, Theorem 3.2)
4. Fibonacci Numbers (Theorem 4.1)
5. Numerical Examples (Tables 1–2)
6. Limits of the Construction and the Actual Security Model
7. Concluding Remarks
8. Addendum
   - 8.1 Exact order of vanishing
   - 8.2 Real zeros of Γ(x)+1 = kx
   - 8.3 Density of real zeros
   - 8.4 Convergence of the integral
   - 8.5 Generalized sieves (perfect square / perfect k-th power)
   - 8.6 Extension to perfect k-th powers
   - 8.7 Open problems
9. References

## Relation to this software package

This `src/` + `tests/` package is the reference implementation accompanying
the note. Run `python tests/test_all.py` to reproduce the test vectors and
measurements.

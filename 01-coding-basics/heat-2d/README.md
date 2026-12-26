# 2D steady heat conduction

A unit square with T = sin(πx) on the top edge and T = 0 on the other three.

**Equation:** ∂²T/∂x² + ∂²T/∂y² = 0

**Exact solution:** T(x, y) = sin(πx) sinh(πy) / sinh(π)

## Target

Largest error at the nodes, for the five-point central difference scheme with the linear system fully solved:

| Nodes per side | Largest error | Ratio to the grid before |
| --- | --- | --- |
| 11 | 2.83e-3 | |
| 21 | 7.12e-4 | 3.97 |
| 41 | 1.78e-4 | 3.99 |
| 81 | 4.46e-5 | 4.00 |

Halving the spacing cuts the error about four times, so the scheme is second order. If an iterative solver gives larger errors on the fine grids, tighten its tolerance first.

## To add

- [ ] Discrete equation, derived by hand
- [ ] `heat_2d.m`
- [ ] `heat_2d.py`
- [ ] Error table from both codes
- [ ] What went wrong, and how it was fixed

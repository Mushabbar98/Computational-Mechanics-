# 1D steady heat conduction

A rod of length L = 1 m, held at 0 °C on the left and 100 °C on the right.

**Equation:** k T'' + q = 0

## Case A: no heat source

- 11 nodes, q = 0
- Exact solution: T(x) = 100 x / L
- Check: a straight line, with error at round-off level

## Case B: uniform heat source

- 11 nodes, q = 1000 W/m³, k = 1 W/(m K)
- Exact solution: T(x) = 100 x / L + q x (L − x) / (2k)
- Check: T = 175 °C at x = 0.5 m, with a maximum of 180 °C at x = 0.6 m

Central differences are exact for a parabola, so the error stays at round-off on every grid. This case tests the code, not the order of the method. The 2D case tests the order.

## To add

- [ ] Discrete equation for an interior node, derived by hand
- [ ] `heat_1d.py`
- [ ] Plot of the numerical and exact solutions
- [ ] What went wrong, and how it was fixed

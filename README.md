# Computational Mechanics

Numerical solvers, schemes and mechanics, written from scratch and checked against known answers.

Each solver here follows the same three steps: derive the equations, write the code, then compare it with an exact solution or a published benchmark.

## Progress

| Phase | Folder | Planned | Finished when | Status |
| --- | --- | --- | --- | --- |
| 1. Coding basics | [`01-coding-basics`](01-coding-basics) | Jan–Feb 2027 | 2D heat solver error falls four times when the spacing is halved | Next |
| 2. Numerical methods | `02-numerical-methods` | Mar–May 2027 | Own LU, RK45 and conjugate gradient solvers pass their checks | Planned |
| 3. First CFD codes | `03-first-cfd-codes` | Jun–Aug 2027 | Cavity matches Ghia et al. (1982); shock tube matches Sod | Planned |
| 4. C++ | `04-cpp` | Sep–Oct 2027 | C++ cavity solver passes its tests | Planned |
| 5. Computational mechanics | `05-solid-mechanics-fem` | Nov 2027–Feb 2028 | FEM code passes the patch test and plate with a hole | Planned |
| 6. Turbulence and 3D CFD | `06-turbulence` | Mar–Jun 2028 | One validated 3D case with a grid study | Planned |
| 7. Optimization and surrogates | `07-optimization` | Jul–Sep 2028 | Adjoint gradients match finite differences | Planned |
| 8. Specialism | `08-specialism` | Oct–Dec 2028 | Technical report or paper draft | Planned |
| 9. Reentry and particle methods | `09-reentry-particles` | Jan–Jun 2029 | Own DSMC code and a blunt-body case | Planned |

A folder is added when its phase starts. The full list of projects is in [PROJECTS.md](PROJECTS.md).

## Rules for every solver

- The README states the equation, the boundary conditions and the discrete form.
- The result is compared with an exact solution or a cited benchmark.
- The error is shown on at least three grids where the method has an expected order.
- Known limits and failures are written down.
- Only public geometry and data are used.

# Project checklist

40 projects from basic to advanced. **Bold** marks the 16 core ones. A project is ticked only when its check passes.

## Level 1: Coding and heat conduction

- [ ] **1. [1D steady heat conduction](01-coding-basics/heat-1d)**: matches the exact line and parabola
- [ ] **2. [2D steady heat conduction](01-coding-basics/heat-2d)**: error falls 4 times when the spacing is halved
- [ ] 3. 1D transient heat conduction, explicit: stable up to r = 0.5, unstable above it
- [x] 4. [Projectile with drag](01-coding-basics/projectile): matches the exact path when drag is zero

## Level 2: Numerical methods

- [x] 5. Root finders (bisection, secant, Newton): Newton's correct digits roughly double each step
- [ ] **6. LU solver**: residual is near round-off
- [ ] **7. RK4 and adaptive RK45**: measured order matches theory
- [ ] 8. Jacobi, Gauss–Seidel and SOR: same answer as LU, iterations compared
- [ ] **9. Conjugate gradient**: needs fewer iterations than Gauss–Seidel on project 2
- [ ] 10. Eigenvalue solver: matches `numpy.linalg.eig`

## Level 3: First CFD codes

- [ ] **11. 1D advection with several schemes**: smearing and wiggles explained
- [ ] 12. Burgers' equation: shock moves at the exact speed
- [ ] **13. 2D lid-driven cavity**: matches Ghia et al. (1982)
- [ ] 14. Natural convection in a square cavity: matches de Vahl Davis (1983)
- [ ] 15. Flow past a cylinder at Re 100: Strouhal number near 0.165
- [ ] **16. Sod shock tube, finite volume**: matches the exact solution
- [ ] 17. 2D Euler solver, supersonic wedge: matches oblique shock theory
- [ ] 18. Lattice Boltzmann channel and cylinder: agrees with project 15

## Level 4: C++ and performance

- [ ] **19. Cavity solver in C++**: agrees with the Python version
- [ ] 20. Parallel version with OpenMP: speed-up measured

## Level 5: Solid mechanics and FEM

- [ ] 21. 1D bar and 2D truss: matches hand calculation
- [ ] 22. Beam deflection and natural frequencies: matches cantilever theory
- [ ] **23. 2D plane-stress FEM**: passes the patch test, plate-with-hole stress factor near 3
- [ ] 24. Plasticity in 1D, then 2D: matches the exact loading and unloading curve
- [ ] 25. Large-displacement beam: matches a published solution
- [ ] 26. Two-degree-of-freedom flutter: matches a published flutter speed

## Level 6: Turbulence and 3D CFD

- [ ] **27. Flat plate, laminar then turbulent**: matches Blasius and NASA data
- [ ] 28. Airfoil polar with RANS: compared with experiment on three grids
- [ ] **29. ONERA M6 wing in 3D**: pressure compared with wind tunnel data
- [ ] 30. Turek–Hron fluid–structure case: matches the published displacement

## Level 7: Optimization and AI

- [ ] 31. BFGS optimizer: solves the Rosenbrock function
- [ ] **32. Adjoint for a 1D problem**: gradient matches finite differences
- [ ] 33. RAE 2822 drag reduction in SU2: drag falls with lift held constant
- [ ] **34. Surrogate or reduced-order model from own CFD data**: tested on unseen cases, failures reported

## Level 8: Specialism (one path)

### Propeller and UAV path

- [ ] 35. Blade element momentum code
- [ ] 36. Propeller CFD against public data
- [ ] 37. Propeller adjoint or surrogate optimization
- [ ] 38. Coupled aeroelastic blade

### Reentry path

- [ ] 35. Reentry trajectory and heating code
- [ ] 36. Own 1D DSMC code
- [ ] 37. Blunt-body flow in SPARTA and SU2
- [ ] 38. Reentry plasma against RAM-C II flight data

## Level 9: Original work

- [ ] **39. Documented, tested solver released publicly**: someone else can run it
- [ ] **40. Original study**: submitted for peer review

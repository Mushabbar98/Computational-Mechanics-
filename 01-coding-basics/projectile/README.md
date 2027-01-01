# Projectile with drag

A 5 kg body is launched from the ground at 25 m/s and 45°. Code: [`Projectile.py`](Projectile.py).

**Equations:** with speed v = √(vx² + vy²) and k = ρ Cd A / (2m),

- dx/dt = vx, dy/dt = vy
- dvx/dt = −k v vx
- dvy/dt = −g − k v vy

**Starting values:** x = y = 0, vx = 25 cos 45°, vy = 25 sin 45°

**Data:** ρ = 1.225 kg/m³, Cd = 0.4, A = 0.2 m², m = 5 kg, g = 9.8 m/s²

**Method:** forward Euler. Each new value is the old value plus dt times its rate of change at the old time:

- x[i+1] = x[i] + dt vx[i], and the same for y
- vx[i+1] = vx[i] − dt k v[i] vx[i]
- vy[i+1] = vy[i] − dt (g + k v[i] vy[i])

## Check: no drag

With Cd = 0 the exact path is x = 25 cos 45° t and y = 25 sin 45° t − g t²/2. Largest height error up to landing:

| dt (s) | Steps (nt) | Largest height error (m) | Ratio to the row before |
| --- | --- | --- | --- |
| 0.02 | 250 | 0.355 | |
| 0.01 | 500 | 0.177 | 2.01 |
| 0.005 | 1000 | 0.088 | 2.00 |

Halving the time step halves the error, so the method is first order. The numerical path lies slightly above the exact one and closes in on it as dt shrinks. The horizontal error is at round-off level, because vx is constant without drag.

## What drag changes

Both columns are from the solver with dt = 0.01 s. Landing values are taken at the last point above the ground.

| | No drag (Cd = 0) | With drag (Cd = 0.4) |
| --- | --- | --- |
| Peak height (m) | 16.0 | 12.9 |
| Range (m) | 63.8 | 44.0 |
| Flight time (s) | 3.61 | 3.24 |
| Landing speed (m/s) | 25.0 | 18.0 |
| Landing angle below horizontal | 45° | 54° |

Drag makes the path lower and shorter, and the descent steeper than the climb.

## Limits

- Landing is not interpolated, so the landing time can be early by up to one time step.
- Cd and air density are constant, and there is no wind.
- The case with drag has no exact solution here, so only the case without drag is checked.

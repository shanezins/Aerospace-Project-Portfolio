# Two-Body Orbital Propagator

## Overview

This independent project implements a numerical two-body orbital
propagator in Python to simulate spacecraft motion around Earth.
The objective is to apply orbital mechanics fundamentals while
developing practical experience with Python and numerical integration.

## Mathematical Model

The spacecraft is represented by a six-component Cartesian state
vector containing three position and three velocity components.

Gravitational acceleration is modeled as:

$$
\mathbf{a}=-\frac{\mu}{|\mathbf{r}|^3}\mathbf{r}
$$

The equations of motion are integrated using SciPy's `solve_ivp`
function with the adaptive RK45 method.

## Simulation Parameters

| Parameter | Value |
|---|---|
| Earth's gravitational parameter | 398,600 km³/s² |
| Earth's radius | 6,371 km |
| Initial position | [7000, 0, 0] km |
| Initial velocity | [0, 8, 0] km/s |
| Simulation duration | 12,000 s |
| Output points | 1,000 |
| Relative tolerance | 1e-9 |
| Absolute tolerance | 1e-9 |

## Results
### Orbital Trajectory

![Orbital Trajectory](Figures/Orbit_Graph.png)

### Altitude vs. Time

![Altitude vs. Time](Figures/Height%20vs.%20Time.png)

### Orbital Speed vs. Time

![Orbital Speed vs. Time](Figures/Speed%20vs.%20Time.png)

The simulation generates:

- Two-dimensional orbital trajectory
- Altitude versus time
- Velocity magnitude versus time
- Semi-major axis, eccentricity, and orbital period
- Minimum and maximum orbital altitudes

## Numerical Verification

Specific orbital energy and angular momentum are monitored
throughout the simulation to evaluate numerical conservation.

Maximum absolute and percentage deviations are calculated
relative to their initial values.

## Assumptions and Limitations

- Ideal two-body gravitational model
- Spherical Earth
- No atmospheric drag, J2, solar radiation pressure,
  or third-body perturbations

## Dependencies

- Python
- NumPy
- SciPy
- Matplotlib

## Future Improvements

- Incorporate J2 and atmospheric drag perturbations
- Implement three-dimensional orbital visualization
- Expand orbital element calculations
- Explore orbit determination and state estimation

## Author

Shane Zins — Aerospace Engineering, University of South Carolina

# Task G: Simulating Change Over Time (ODE)

## CSC4104 -- Numerical Methods
### Project: Smart Monitoring System: From Raw Data to Decision

## 1. Question
How will the temperature change after the last reading?

## 2. Model
The data card says the readings come from T(t) = 20 + 5(1 − e^(−t/30)). That curve is the solution of Newton's law of heating:

**dT/dt = (25 − T) / 30, T(0) = 20**   (T in °C, t in minutes, 25 °C = equilibrium, 30 min = time constant)

Exact solution: T(t) = 25 − 5·e^(−t/30). It is used only to measure the numerical error.

## 3. Methods (`ode_solvers.py`, hand-programmed, no `scipy.integrate.odeint`)
- **Euler** (`euler_solve`): T_{n+1} = T_n + h·f(t_n, T_n). Local error O(h²), global error O(h).
- **RK4** (`rk4_solve`): four slope evaluations per step, weights 1-2-2-1 over 6. Local error O(h⁵), global error O(h⁴).
- Both return the **full path** (`t`, `y`, `h`, `steps`) and work for scalars or systems.

## 4. Input validation
| Case | Behaviour |
|---|---|
| h ≤ 0 | `ValueError` |
| t_end ≤ t0, or h larger than the whole interval | `ValueError` |
| NaN / infinite t0, t_end, h, y0 | `ValueError` |
| Solution becomes non-finite (h too large) | `ValueError` naming the time |
| h does not divide the interval | last step is shortened to land on t_end |

## 5. Results on [0, 49] min (error against the exact solution)
Exact T(49) = 24.02361219 °C.

| Method | h | Steps | T(49) | Final error | Max error |
|---|---|---|---|---|---|
| Euler | 2.0 | 25 | 24.07715368 | 5.35e-02 | 6.31e-02 |
| Euler | **0.5** | 98 | 24.03695938 | 1.33e-02 | 1.54e-02 |
| Euler | **0.1** | 490 | 24.02627242 | 2.66e-03 | 3.07e-03 |
| RK4 | 2.0 | 25 | 24.02361191 | 2.72e-07 | 3.20e-07 |
| RK4 | **0.5** | 98 | 24.02361218 | 1.04e-09 | 1.20e-09 |
| RK4 | **0.1** | 490 | 24.02361219 | 1.65e-12 | 1.90e-12 |

**Observed order** (from h = 0.5 and 0.1): Euler p = 1.00, RK4 p = 4.00, matching theory. Cutting h by 5 cuts the Euler error by about 5 and the RK4 error by about 5⁴ = 625 (measured 632).

![Task G plot](task_g_plot.png)

## 6. Truncation vs rounding
All errors above are **truncation error** (they fall exactly like h^p). **Rounding error** is about 1e-16 per operation; over 490 steps it accumulates to roughly 1e-14, far below the RK4 error at h = 0.1 (1.9e-12), so it is not visible yet. It would only take over for RK4 at much smaller h, where more steps add more rounding and the total error stops improving.

## 7. Forecast (RK4, h = 0.1)
| t (min) | 60 | 90 | 120 |
|---|---|---|---|
| T (°C) | 24.323 | 24.751 | 24.908 |

The temperature approaches 25 °C but never reaches it. The ODE crosses the 23 °C limit at **27.49 min**; the cubic trend of Task D gave 29.52 min. The difference (about 2 min) matches the ±2 min uncertainty found in Task D: the cubic uses only 49 noisy points, the ODE uses the physical model.

## 8. Limits of the method
- Euler needs h = 0.01 (4900 steps) to get an error near 3e-4 °C; RK4 reaches 1e-9 with 98 steps (4 function calls each).
- Euler is stable here only for h < 2·τ = 60 min; a larger h makes the path oscillate or blow up.
- The forecast assumes the environment stays at 25 °C and τ = 30 min. These come from the data model; real data would need them estimated, and the forecast is only as good as that estimate.

## 9. Tests (`test_ode_solvers.py`, 20 cases, all passed)
| Test | Type | Status |
|---|---|---|
| y' = y: Euler and RK4 close to e, full path length | valid | Passed |
| One step equal to the interval; shortened last step | boundary | Passed |
| h ≤ 0, t_end ≤ t0, h > interval, NaN/∞, divergence | rejected | Passed |
| One Euler step: T1 = 20 + 0.5·5/30 = 20.08333 | hand-solved | Passed |
| Errors fall with h; RK4 ≫ Euler; orders 1 and 4 | comparison | Passed |
| Harmonic oscillator as a 2-equation system | extra | Passed |

## 10. Conclusion
RK4 with h = 0.5 (98 steps) is about 10⁷ times more accurate than Euler with h = 0.5 and costs only 4× more function calls. The forecast says the system settles near 25 °C; it passes 23 °C at about 27.5 min.

# Task D: Root Finding and the Decision Point

## CSC4104 -- Numerical Methods
### Project: Smart Monitoring System: From Raw Data to Decision

## 1. Question
At what time does the temperature reach the service limit of **23 °C**?

## 2. Method
The decision is written as a root-finding problem: f(t) = T(t) - 23 = 0.

- T(t) is a cubic trend fitted by least squares (`numpy.polyfit`) to the 49 valid readings of `data.csv` (the missing reading at t = 25 is skipped).
- **Bisection** (`bisection`): halves [a, b] while keeping a sign change. Guaranteed, error bound (b-a)/2^n, linear convergence.
- **Newton** (`newton`): x_{n+1} = x_n - f(x_n)/f'(x_n). Fast (quadratic) but needs f' and a good start; no guarantee.
- Both are hand-programmed (no `scipy.optimize`).

## 3. Input validation
| Case | Behaviour |
|---|---|
| f(a)·f(b) > 0 (no sign change), e.g. [0, 10] | `ValueError` |
| a ≥ b, tol ≤ 0, max_iter ≤ 0, non-finite input | `ValueError` |
| Newton with f'(x) ≈ 0 | `ValueError` |
| Root exactly at an endpoint | returned with 0 iterations |

## 4. Results (limit = 23 °C, bracket [0, 49], Newton start x0 = 24.5)

Cubic trend: T(t) = 6.425e-5 t³ − 5.765e-3 t² + 0.2212 t + 19.84. f(0) = −3.158, f(49) = +1.397, so [0, 49] is a valid bracket; [0, 10] is rejected.

| tol | Bisection iterations | Bisection root (min) | Newton iterations | Newton root (min) |
|---|---|---|---|---|
| 1e-2 | 13 | 29.51843 | 3 | 29.52169 |
| 1e-4 | 19 | 29.52170 | 4 | 29.52169 |
| 1e-6 | 26 | 29.52169 | 4 | 29.52169 |
| 1e-8 | 33 | 29.52169 | 4 | 29.52169 |
| 1e-10 | 39 | 29.52169 | 5 | 29.52169 |

Newton history (tol = 1e-6): 24.5 → 29.18778 → 29.52143 → 29.52169420 → 29.52169420. The error roughly squares each step (quadratic convergence); bisection gains one binary digit per step (about 3.3 steps per decimal digit).

**Decision: the limit of 23 °C is reached at t ≈ 29.52 min (about 29 min 31 s).**

![Task D plot](task_d_plot.png)

## 5. Error and limits of the method
- **Numerical error:** both methods agree to < 1e-6 min, so the root-finding error is negligible (bisection bound 49/2^26 < 1e-6).
- **Model/data error (dominant):** the curve is flat near 23 °C (slope ≈ 0.049 °C/min) and readings carry ~2% noise (≈ 0.4 °C RMS). A small change in T moves the time a lot: fits of degree 2, 3 and 4 give 27.90, 29.52 and 29.26 min. The reference model of Task A crosses 23 °C at 27.49 min, so the real uncertainty is about **±2 min**, much larger than the solver tolerance.
- **Newton limits:** fails if f'(x) ≈ 0 or if the start is poor; bisection is slower but always converges once the sign change is verified. Best practice: bracket with bisection, then polish with Newton.
- A tighter tolerance cannot make the answer more accurate than the data allow.

## 6. Tests (`test_root_finding.py`, 8 tests, all passed)
| Test | Type | Status |
|---|---|---|
| √2 found by both methods, Newton needs fewer iterations | valid | Passed |
| Root at endpoint; bisection needs exactly 20 iterations for [1,2], tol 1e-6 | boundary | Passed |
| No sign change; a ≥ b; tol ≤ 0; f'(x) = 0 | rejected | Passed |
| Newton first steps for x²−2, x0 = 1.5: x1 = 1.41667, x2 = 1.414216 | hand-solved | Passed |
| Linear trend 0.1t + 20, limit 23 → t = 30; [0,10] rejected | decision | Passed |

## 7. Conclusion
Both methods agree that the system reaches 23 °C at about 29.5 min. Newton needs 4 iterations versus 26 for bisection at tol = 1e-6. The reliable statement is "about 29.5 ± 2 minutes", because noise and the flat curve dominate over numerical error.

*AI disclosure: code and report draft were produced with an AI assistant; the member must be able to explain every line.*

# Task F - Integration and Accumulated Value

## Question
How much temperature "load" has the sensor accumulated over the run? This is the area under the temperature curve, in C.min (degree-minutes). Dividing by the time gives the mean temperature.

## Methods

| Method    | Formula (equal step h)                         | Error order | Needs                     |
| --------- | ---------------------------------------------- | ----------- | ------------------------- |
| Trapezoid | h/2 * (y0 + 2y1 + ... + 2y(n-1) + yn)          | O(h^2)      | increasing x              |
| Simpson   | h/3 * (y0 + 4y1 + 2y2 + ... + 4y(n-1) + yn)    | O(h^4)      | even n, equal spacing     |

Both functions raise `ValueError` for different lengths, fewer than 2 points, or x not increasing. `simpson` also rejects an odd number of intervals and unequal spacing.

## Data
`data.csv`, 50 readings, t = 0 to 49 min. The missing reading at t = 25 was filled by linear interpolation (23.14 C). The data has 49 intervals (odd), so `simpson` rejects it; the comparison uses t = 0 to 48 (48 intervals, h = 1 min).

## Results (t = 0 to 48)
Exact value from the generating model: 25T + 150(e^(-T/30) - 1) = 1080.28 C.min.

| Method    | Result (C.min) | Absolute error |
| --------- | -------------- | -------------- |
| Trapezoid | 1080.39        | 0.11           |
| Simpson   | 1079.30        | 0.98           |

- Mean temperature over 48 min: 1079.30 / 48 = 22.49 C.
- In seconds: 1079.30 x 60 = 64758 C.s.
- Full run t = 0 to 49: Simpson on 0 to 48 plus one trapezoid for the last minute = 1103.57 C.min (exact 1104.29).

## Effect of h
Absolute error in C.min over t = 0 to 48.

| h (min) | trapz, smooth model | simpson, smooth model | trapz, sensor data | simpson, sensor data |
| ------- | ------------------- | --------------------- | ------------------ | -------------------- |
| 1       | 1.11e-02            | 8.21e-07              | 0.1055             | 0.9845               |
| 2       | 4.43e-02            | 1.31e-05              | 3.3755             | 3.6622               |
| 4       | 1.77e-01            | 2.10e-04              | 2.5155             | 2.3289               |

![plot](task_f_plot.png)

## Observations
1. On the smooth curve, trapezoid error drops about 4x when h is halved (second order) and Simpson about 16x (fourth order). Simpson is far more accurate.
2. On the real readings the picture reverses: the 2% noise (about 0.45 C per reading) dominates. Simpson weights some points 4x, so it does not beat the trapezoid, and neither error follows the order of the method.
3. Truncation error (from the method) is what the smooth columns show. The rounding of readings to 2 decimals adds at most 0.005 C per reading, which is negligible next to the noise.

## Limits
- Simpson needs an even number of equally spaced intervals; otherwise use the trapezoid, or Simpson plus one trapezoid for the last interval.
- The higher order of Simpson helps only if the data is smooth. With noisy data, the result is limited by the noise, not by the method.
- The 4% error reading at t = 10 is included as it appears in `data.csv`.

## Files
- `integration.py`: `trapz` and `simpson`
- `test_integration.py`: four tests (`python -m pytest`)
- `task_f_demo.py`: prints the results and saves the plot

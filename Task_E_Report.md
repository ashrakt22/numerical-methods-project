# Task E - Numerical Differentiation

## Methods

| Method            | Formula                         | Order  |
| ----------------- | ------------------------------- | ------ |
| Forward           | (f(x+h) - f(x)) / h             | O(h)   |
| Backward          | (f(x) - f(x-h)) / h             | O(h)   |
| Central           | (f(x+h) - f(x-h)) / (2h)        | O(h^2) |
| Second derivative | (f(x+h) - 2f(x) + f(x-h)) / h^2 | O(h^2) |

Every function raises `ValueError` if `h <= 0`.

## Experiment

f(x) = sin(x) at x = 1. Exact f'(1) = cos(1) = 0.5403, exact f''(1) = -sin(1) = -0.8415.
Absolute error for each h:

| h    | forward  | backward | central  | second   |
| ---- | -------- | -------- | -------- | -------- |
| 1e-1 | 4.29e-02 | 4.11e-02 | 9.00e-04 | 7.01e-04 |
| 1e-2 | 4.22e-03 | 4.20e-03 | 9.00e-06 | 7.01e-06 |
| 1e-3 | 4.21e-04 | 4.21e-04 | 9.01e-08 | 7.01e-08 |
| 1e-4 | 4.21e-05 | 4.21e-05 | 9.00e-10 | 3.03e-09 |
| 1e-5 | 4.21e-06 | 4.21e-06 | 1.11e-11 | 7.58e-07 |

![error plot](task_e_plot.png)

## Observations

1. Forward and backward errors drop about 10x when h drops 10x (first order).
2. Central error drops about 100x per step (second order), so it is the most accurate.
3. For the second derivative, the error starts growing again after h = 1e-4, because dividing by h^2 amplifies round-off error.
4. Very small h is not always better: truncation error shrinks with h, but round-off error grows.

## Files

- `differentiation.py`: the functions and `h_table`
- `test_differentiation.py`: tests (`python -m pytest`)
- `task_e_demo.py`: prints the table and saves the plot

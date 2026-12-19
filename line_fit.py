"""Task C: least-squares straight-line fit.

Fits y = a*x + b to a set of (x, y) points, then reports the slope, the
intercept, the residual of every point, and the sum of squared errors (SSE).

The formulas are the closed-form least-squares solution, so no iteration
is needed:

    a = (n*sum(xy) - sum(x)*sum(y)) / (n*sum(x^2) - sum(x)^2)
    b = mean(y) - a*mean(x)

Both sums are computed with math.fsum for numerical accuracy.
"""

import csv
import math


def line_fit(x, y):
    """Fit y = a*x + b by least squares.

    Returns a dict with a, b, residuals, sse, sst and r2.
    Raises ValueError if the inputs cannot define a line.
    """
    x = [float(v) for v in x]
    y = [float(v) for v in y]

    n = len(x)
    if n != len(y):
        raise ValueError("x and y must have the same number of points")
    if n < 2:
        raise ValueError("need at least 2 points to fit a line")

    sum_x = math.fsum(x)
    sum_y = math.fsum(y)
    sum_xx = math.fsum(v * v for v in x)
    sum_xy = math.fsum(xi * yi for xi, yi in zip(x, y))

    denominator = n * sum_xx - sum_x * sum_x
    if denominator == 0:
        raise ValueError("all x values are equal: a vertical line has no slope")

    a = (n * sum_xy - sum_x * sum_y) / denominator
    b = (sum_y - a * sum_x) / n

    residuals = [yi - (a * xi + b) for xi, yi in zip(x, y)]
    sse = math.fsum(r * r for r in residuals)

    mean_y = sum_y / n
    sst = math.fsum((yi - mean_y) ** 2 for yi in y)
    r2 = 1.0 if sst == 0 else 1 - sse / sst

    return {"a": a, "b": b, "residuals": residuals, "sse": sse, "sst": sst, "r2": r2}


def load_data(path="data.csv"):
    """Read time_min and temp_c from the cleaned CSV, skipping missing values."""
    x, y = [], []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if row["temp_c"] == "":
                continue  # t = 25 is missing by design
            x.append(float(row["time_min"]))
            y.append(float(row["temp_c"]))
    return x, y


def plot_fit(x, y, result, out_path="line_fit_plot.png"):
    """Scatter the points, draw the fitted line, and mark the residuals."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    a, b = result["a"], result["b"]
    x_line = [min(x), max(x)]
    y_line = [a * xi + b for xi in x_line]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2))

    ax1.scatter(x, y, s=18, color="#1f77b4", label="sensor readings")
    ax1.plot(x_line, y_line, color="#d62728", label=f"fit: y = {a:.4f}x + {b:.4f}")
    ax1.set_xlabel("time (min)")
    ax1.set_ylabel("temperature (C)")
    ax1.set_title("Least-squares fit")
    ax1.legend()

    ax2.stem(x, result["residuals"], basefmt=" ")
    ax2.axhline(0, color="black", linewidth=0.8)
    ax2.set_xlabel("time (min)")
    ax2.set_ylabel("residual (C)")
    ax2.set_title(f"Residuals (SSE = {result['sse']:.3f})")

    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    x, y = load_data()
    result = line_fit(x, y)
    print(f"points used : {len(x)}")
    print(f"a (slope)   : {result['a']:.6f}")
    print(f"b (intercept): {result['b']:.6f}")
    print(f"SSE         : {result['sse']:.6f}")
    print(f"R^2         : {result['r2']:.6f}")
    print(f"plot saved  : {plot_fit(x, y, result)}")

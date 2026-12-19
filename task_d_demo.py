"""Task D demo: when does the temperature reach the limit?  (limit = 23 C)"""
import csv
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from root_finding import bisection, newton, make_decision_function

LIMIT = 23.0   # C, service limit chosen by the team
DEGREE = 3     # smooth trend through the noisy readings


def load(path="data.csv"):
    t, y = [], []
    with open(path) as f:
        for r in csv.DictReader(f):
            if r["temp_c"].strip() != "":          # skip the missing reading
                t.append(float(r["time_min"]))
                y.append(float(r["temp_c"]))
    return np.array(t), np.array(y)


def true_crossing(limit):
    """Exact crossing of the reference model 20+5(1-exp(-t/30)) = limit."""
    return -30 * math.log(1 - (limit - 20) / 5)


def run():
    t, y = load()
    coeffs = np.polyfit(t, y, DEGREE)               # least squares (NumPy allowed)
    f, df = make_decision_function(list(coeffs), LIMIT)
    exact = true_crossing(LIMIT)

    print(f"Limit = {LIMIT} C | readings used = {len(t)} | cubic fit coeffs = {coeffs}")
    print(f"Reference-model crossing (for checking only) = {exact:.6f} min\n")

    # sign-change check examples
    print("Sign check: f(0)=%.3f  f(49)=%.3f  -> valid bracket [0, 49]" % (f(0), f(49)))
    try:
        bisection(f, 0, 10)
    except ValueError as e:
        print("Bracket [0, 10] rejected ->", e, "\n")

    print(f"{'tol':>8} | {'bis iters':>9} {'bis root':>12} | {'newt iters':>10} {'newt root':>12}")
    rows = []
    for tol in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10):
        b = bisection(f, 0, 49, tol)
        n = newton(f, df, 24.5, tol)
        rows.append((tol, b, n))
        print(f"{tol:8.0e} | {b['iterations']:9d} {b['root']:12.8f} | "
              f"{n['iterations']:10d} {n['root']:12.8f}")

    b = bisection(f, 0, 49, 1e-6)
    n = newton(f, df, 24.5, 1e-6)
    print("\nNewton iteration history (tol=1e-6):")
    for i, x in enumerate(n["history"]):
        print(f"  x{i} = {x:.10f}   f = {f(x): .3e}")
    print(f"\nDecision: limit reached at t = {n['root']:.4f} min "
          f"(~{int(n['root'])} min {round((n['root']%1)*60)} s)")
    print(f"Error vs reference model: {abs(n['root']-exact):.4f} min")

    # sensitivity: how much does the answer depend on the fitted model?
    print("\nSensitivity to the trend model (bisection, tol=1e-6):")
    for d in (2, 3, 4):
        c = np.polyfit(t, y, d)
        fd, _ = make_decision_function(list(c), LIMIT)
        print(f"  degree {d}: crossing at {bisection(fd, 0, 49, 1e-6)['root']:.4f} min")
    print(f"  local slope at the root = {df(n['root']):.4f} C/min "
          f"(flat curve + noise -> time is uncertain by about +/- 2 min)")

    # plot
    tt = np.linspace(0, 49, 300)
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].scatter(t, y, s=18, label="readings")
    ax[0].plot(tt, np.polyval(coeffs, tt), "r", label="cubic trend")
    ax[0].axhline(LIMIT, color="k", ls="--", label=f"limit {LIMIT} °C")
    ax[0].axvline(n["root"], color="g", ls=":", label=f"t = {n['root']:.2f} min")
    ax[0].set_xlabel("time (min)"); ax[0].set_ylabel("temperature (°C)")
    ax[0].set_title("Decision point"); ax[0].legend()
    for res, lab, st in ((b, "bisection", "o-"), (n, "Newton", "s-")):
        err = [max(abs(x - exact), 1e-16) for x in res["history"]]
        ax[1].semilogy(range(len(err)), err, st, label=lab)
    ax[1].set_xlabel("iteration"); ax[1].set_ylabel("|x_n - exact| (min)")
    ax[1].set_title("Convergence (tol = 1e-6)"); ax[1].legend(); ax[1].grid(True, which="both", alpha=.3)
    plt.tight_layout(); plt.savefig("task_d_plot.png", dpi=150)
    print("saved task_d_plot.png")


if __name__ == "__main__":
    run()

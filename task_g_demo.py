"""Task G demo: Euler vs RK4 on the heating ODE, h = 0.5 and 0.1 (+ h = 2)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ode_solvers import (euler_solve, rk4_solve, heating_rhs, heating_exact,
                         compare_with_exact, observed_order, T0, T_ENV, TAU)

T_END = 49.0
HS = (2.0, 0.5, 0.1)          # 0.5 and 0.1 are required; 2.0 shows the trend


def run(save_plot=True, verbose=True):
    table = {}
    for name, solver in (("Euler", euler_solve), ("RK4", rk4_solve)):
        for h in HS:
            table[(name, h)] = compare_with_exact(
                solver, heating_rhs, heating_exact, 0.0, T0, T_END, h)

    if verbose:
        print(f"ODE: dT/dt = ({T_ENV:g} - T)/{TAU:g}, T(0) = {T0:g}; exact at "
              f"t={T_END:g}: {float(heating_exact(T_END)):.8f} C")
        print(f"\n{'method':>6} {'h':>5} {'steps':>6} {'T(49)':>13} "
              f"{'final err':>11} {'max err':>11}")
        for (name, h), r in table.items():
            print(f"{name:>6} {h:5.1f} {r['steps']:6d} {r['y'][-1]:13.8f} "
                  f"{r['final_error']:11.2e} {r['max_error']:11.2e}")
        for name in ("Euler", "RK4"):
            p = observed_order(table[(name, 0.5)]["max_error"],
                               table[(name, 0.1)]["max_error"], 0.5, 0.1)
            print(f"observed order {name}: p = {p:.2f}")
        ratio = table[("Euler", 0.1)]["max_error"] / table[("RK4", 0.1)]["max_error"]
        print(f"at h = 0.1 RK4 is {ratio:,.0f}x more accurate than Euler")

        # forecast (lecture 8: how will the system change later?)
        print("\nForecast with RK4 (h = 0.1):")
        fc = rk4_solve(heating_rhs, 0.0, T0, 120.0, 0.1)
        for tt in (60, 90, 120):
            i = int(np.argmin(np.abs(fc["t"] - tt)))
            print(f"  t = {tt:3d} min -> {fc['y'][i]:.3f} C "
                  f"(exact {float(heating_exact(tt)):.3f})")

    if save_plot:
        fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
        tt = np.linspace(0, T_END, 400)
        ax[0].plot(tt, heating_exact(tt), "k", lw=2, label="exact")
        for (name, h), r in table.items():
            if h in (2.0, 0.5):
                ax[0].plot(r["t"], r["y"], "--" if name == "Euler" else ":",
                           label=f"{name}, h={h}")
        ax[0].set_xlabel("time (min)"); ax[0].set_ylabel("temperature (°C)")
        ax[0].set_title("ODE solutions"); ax[0].legend(); ax[0].grid(alpha=.3)
        for (name, h), r in table.items():
            ax[1].semilogy(r["t"][1:], np.maximum(r["error"][1:], 1e-16),
                           "-" if name == "Euler" else "--", label=f"{name}, h={h}")
        ax[1].set_xlabel("time (min)"); ax[1].set_ylabel("|error| (°C)")
        ax[1].set_title("Error vs exact solution"); ax[1].legend(fontsize=8)
        ax[1].grid(True, which="both", alpha=.3)
        plt.tight_layout(); plt.savefig("task_g_plot.png", dpi=150)
        if verbose:
            print("saved task_g_plot.png")
    return table


if __name__ == "__main__":
    run()

"""Task G: simulating change over time with ODEs (CSC4104, lecture 8).

Question answered: how will the system change later?

Both solvers are programmed by hand (no scipy.integrate.odeint).
Each returns the FULL path as a dict: t, y, h, steps, method.

Model used by the team (Newton's law of heating, matches generate_data.py):
    dT/dt = (T_ENV - T) / TAU ,   T(0) = 20 C
Exact solution:  T(t) = T_ENV - (T_ENV - T0) * exp(-t / TAU)
"""
import math
import numpy as np

T_ENV = 25.0   # C, final (equilibrium) temperature of the reference model
TAU = 30.0     # min, time constant of the reference model
T0 = 20.0      # C, temperature at t = 0


# ----------------------------------------------------------------- model
def heating_rhs(t, T, t_env=T_ENV, tau=TAU):
    """Right-hand side f(t, T) = (t_env - T) / tau."""
    return (t_env - T) / tau


def heating_exact(t, t0_temp=T0, t_env=T_ENV, tau=TAU):
    """Exact solution of the heating ODE (used to measure the error)."""
    return t_env - (t_env - t0_temp) * np.exp(-np.asarray(t, dtype=float) / tau)


# ----------------------------------------------------------------- checks
def _validate(f, t0, y0, t_end, h):
    if not callable(f):
        raise ValueError("f must be callable as f(t, y)")
    for name, v in (("t0", t0), ("t_end", t_end), ("h", h)):
        if (not isinstance(v, (int, float, np.floating, np.integer))
                or isinstance(v, bool) or not math.isfinite(v)):
            raise ValueError(f"{name} must be a finite number")
    y0 = np.asarray(y0, dtype=float)
    if not np.all(np.isfinite(y0)):
        raise ValueError("y0 must be finite")
    if h <= 0:
        raise ValueError("h must be positive")
    if t_end <= t0:
        raise ValueError("t_end must be greater than t0")
    if h > (t_end - t0) * (1 + 1e-12):
        raise ValueError("h must not exceed the whole interval t_end - t0")
    return y0


def _grid(t0, t_end, h):
    """Time grid t0, t0+h, ... ; the last step is shortened to land on t_end."""
    n = int(math.floor((t_end - t0) / h + 1e-9))
    t = [t0 + k * h for k in range(n + 1)]
    if t_end - t[-1] > 1e-9:
        t.append(t_end)
    return np.array(t)


def _solve(step, f, t0, y0, t_end, h, name):
    y0 = _validate(f, t0, y0, t_end, h)
    t = _grid(t0, t_end, h)
    y = np.zeros((len(t),) + y0.shape)
    y[0] = y0
    for k in range(len(t) - 1):
        hk = t[k + 1] - t[k]                      # == h except maybe the last
        with np.errstate(over="ignore", invalid="ignore"):
            y[k + 1] = step(f, t[k], y[k], hk)
        if not np.all(np.isfinite(y[k + 1])):
            raise ValueError(f"{name} diverged at t={t[k + 1]:.4g}: "
                             "non-finite value (h too large for this ODE?)")
    return {"t": t, "y": y, "h": h, "steps": len(t) - 1, "method": name}


# ----------------------------------------------------------------- Euler
def _euler_step(f, t, y, h):
    return y + h * np.asarray(f(t, y), dtype=float)


def euler_solve(f, t0, y0, t_end, h):
    """Euler: y_{n+1} = y_n + h f(t_n, y_n).  Local error O(h^2), global O(h)."""
    return _solve(_euler_step, f, t0, y0, t_end, h, "Euler")


# ------------------------------------------------------------------- RK4
def _rk4_step(f, t, y, h):
    k1 = np.asarray(f(t, y), dtype=float)
    k2 = np.asarray(f(t + h / 2, y + h / 2 * k1), dtype=float)
    k3 = np.asarray(f(t + h / 2, y + h / 2 * k2), dtype=float)
    k4 = np.asarray(f(t + h, y + h * k3), dtype=float)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def rk4_solve(f, t0, y0, t_end, h):
    """Classical Runge-Kutta 4.  Local error O(h^5), global O(h^4)."""
    return _solve(_rk4_step, f, t0, y0, t_end, h, "RK4")


# --------------------------------------------------------- error analysis
def compare_with_exact(solver, f, exact, t0, y0, t_end, h):
    """Run `solver` and return the path plus its error against `exact(t)`."""
    res = solver(f, t0, y0, t_end, h)
    err = np.abs(res["y"] - exact(res["t"]))
    res = dict(res)
    res["error"] = err
    res["max_error"] = float(err.max())
    res["final_error"] = float(err[-1])
    return res


def observed_order(err_big_h, err_small_h, h_big, h_small):
    """p such that error ~ h^p, estimated from two runs."""
    return math.log(err_big_h / err_small_h) / math.log(h_big / h_small)

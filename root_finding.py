"""Task D: root finding and the decision point (CSC4104).

Question answered: at what time does the system reach the limit?

Both methods are programmed by hand (no scipy.optimize).
Each returns a dict with the root, the number of iterations, the final
error estimate, and the full history (so tables/plots can be made).
"""
import math


# ----------------------------------------------------------------- helpers
def _check_common(tol, max_iter):
    if not tol > 0:
        raise ValueError("tol must be positive")
    if not (isinstance(max_iter, int) and max_iter > 0):
        raise ValueError("max_iter must be a positive integer")


def _check_number(name, v):
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v):
        raise ValueError(f"{name} must be a finite number")


# --------------------------------------------------------------- bisection
def bisection(f, a, b, tol=1e-6, max_iter=100):
    """Bisection on [a, b]. Requires f(a) and f(b) to have opposite signs.

    Error bound after n steps: (b - a) / 2**n  (guaranteed, linear convergence).
    Returns dict: root, iterations, error_bound, converged, history.
    """
    _check_number("a", a)
    _check_number("b", b)
    _check_common(tol, max_iter)
    if a >= b:
        raise ValueError("interval must satisfy a < b")
    fa, fb = f(a), f(b)
    if fa == 0:
        return {"root": a, "iterations": 0, "error_bound": 0.0, "converged": True, "history": [a]}
    if fb == 0:
        return {"root": b, "iterations": 0, "error_bound": 0.0, "converged": True, "history": [b]}
    if fa * fb > 0:
        raise ValueError(
            f"no sign change on [{a}, {b}]: f(a)={fa:.4g}, f(b)={fb:.4g}; "
            "bisection needs f(a)*f(b) < 0")

    history = []
    for n in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        history.append(c)
        half = (b - a) / 2          # error bound for the midpoint c
        if fc == 0 or half < tol:
            return {"root": c, "iterations": n, "error_bound": half,
                    "converged": True, "history": history}
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return {"root": c, "iterations": max_iter, "error_bound": (b - a) / 2,
            "converged": False, "history": history}


# ------------------------------------------------------------------ newton
def newton(f, df, x0, tol=1e-6, max_iter=50):
    """Newton-Raphson: x_{n+1} = x_n - f(x_n)/f'(x_n).

    Stops when |x_{n+1} - x_n| < tol. Rejects a (near-)zero derivative.
    Quadratic convergence near a simple root, but no guaranteed bracket.
    Returns dict: root, iterations, step_error, converged, history.
    """
    _check_number("x0", x0)
    _check_common(tol, max_iter)
    x = x0
    history = [x0]
    step = float("inf")
    for n in range(1, max_iter + 1):
        d = df(x)
        if abs(d) < 1e-12:
            raise ValueError(f"derivative is ~0 at x={x}: Newton step undefined")
        x_new = x - f(x) / d
        step = abs(x_new - x)
        x = x_new
        history.append(x)
        if not math.isfinite(x):
            raise ValueError("Newton diverged (non-finite value)")
        if step < tol:
            return {"root": x, "iterations": n, "step_error": step,
                    "converged": True, "history": history}
    return {"root": x, "iterations": max_iter, "step_error": step,
            "converged": False, "history": history}


# ------------------------------------------------------- decision helpers
def make_decision_function(coeffs, threshold):
    """Build f(t) = P(t) - threshold and f'(t) from polynomial coefficients.

    coeffs: highest power first (same order as numpy.polyfit).
    """
    if len(coeffs) < 2:
        raise ValueError("need a polynomial of degree >= 1")

    def f(t):
        r = 0.0
        for c in coeffs:
            r = r * t + c
        return r - threshold

    n = len(coeffs) - 1
    dcoeffs = [c * (n - i) for i, c in enumerate(coeffs[:-1])]

    def df(t):
        r = 0.0
        for c in dcoeffs:
            r = r * t + c
        return r

    return f, df


def decide_crossing(f, df, a, b, tol=1e-6):
    """Run both methods and report the time the limit is reached."""
    bis = bisection(f, a, b, tol)
    new = newton(f, df, (a + b) / 2, tol)
    return {"bisection": bis, "newton": new,
            "time_min": new["root"],
            "difference": abs(bis["root"] - new["root"])}

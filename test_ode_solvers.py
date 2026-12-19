import math
import numpy as np
import pytest
from ode_solvers import (euler_solve, rk4_solve, heating_rhs, heating_exact,
                         compare_with_exact, observed_order, T0)


# 1) valid case: y' = y, y(0) = 1 -> y(1) = e
def test_valid_case_exponential():
    f = lambda t, y: y
    e = euler_solve(f, 0, 1, 1, 0.001)
    r = rk4_solve(f, 0, 1, 1, 0.1)
    assert e["y"][-1] == pytest.approx(math.e, rel=2e-3)
    assert r["y"][-1] == pytest.approx(math.e, rel=1e-5)
    assert len(r["t"]) == len(r["y"]) == 11          # full path returned


# 2) boundary: step equals the whole interval; last step shortened
def test_boundary_single_step_and_uneven_last_step():
    r = euler_solve(lambda t, y: 1.0, 0, 0, 1, 1)    # one step
    assert r["steps"] == 1 and r["y"][-1] == pytest.approx(1.0)
    r = rk4_solve(lambda t, y: 1.0, 0, 0, 1, 0.4)    # 0.4, 0.4, 0.2
    assert r["t"][-1] == pytest.approx(1.0)
    assert r["y"][-1] == pytest.approx(1.0)


# 3) rejected inputs
@pytest.mark.parametrize("solver", [euler_solve, rk4_solve])
@pytest.mark.parametrize("args", [
    (0, 1, 1, 0), (0, 1, 1, -0.5), (1, 1, 1, 0.1), (2, 1, 1, 0.1),
    (0, 1, 1, 5), (0, 1, 1, float("nan")), (0, float("inf"), 1, 0.1)])
def test_rejected(solver, args):
    t0, y0, t_end, h = args
    with pytest.raises(ValueError):
        solver(lambda t, y: y, t0, y0, t_end, h)


def test_divergence_detected():
    with pytest.raises(ValueError):
        euler_solve(lambda t, y: y * y, 0, 1, 20, 1)   # y' = y^2 blows up


# 4) hand-solved: one Euler step of the heating ODE, h = 0.5
#    T1 = 20 + 0.5 * (25 - 20)/30 = 20.083333...
def test_hand_solved_euler_step():
    r = euler_solve(heating_rhs, 0, T0, 0.5, 0.5)
    assert r["y"][1] == pytest.approx(20 + 0.5 * 5 / 30)


# comparison with the exact solution, h = 0.5 and 0.1 (group test 5)
def test_euler_vs_rk4_error_and_order():
    res = {}
    for name, s in (("E", euler_solve), ("R", rk4_solve)):
        for h in (0.5, 0.1):
            res[(name, h)] = compare_with_exact(s, heating_rhs, heating_exact,
                                                0, T0, 49, h)["max_error"]
    assert res[("E", 0.1)] < res[("E", 0.5)]
    assert res[("R", 0.1)] < res[("R", 0.5)]
    assert res[("R", 0.5)] < res[("E", 0.5)] / 1000          # RK4 far better
    assert observed_order(res[("E", 0.5)], res[("E", 0.1)], 0.5, 0.1) == pytest.approx(1, abs=0.1)
    assert observed_order(res[("R", 0.5)], res[("R", 0.1)], 0.5, 0.1) == pytest.approx(4, abs=0.2)


def test_system_of_equations():
    # harmonic oscillator y'' = -y as a system; y(2*pi) = 1
    f = lambda t, y: np.array([y[1], -y[0]])
    r = rk4_solve(f, 0, [1.0, 0.0], 2 * math.pi, 0.01)
    assert r["y"][-1][0] == pytest.approx(1.0, abs=1e-6)

import math
import pytest
from root_finding import bisection, newton, make_decision_function, decide_crossing


def f(x):
    return x * x - 2          # root sqrt(2)


def df(x):
    return 2 * x


# 1) valid case: both methods find sqrt(2)  (hand-solved check below)
def test_valid_case_both_methods():
    b = bisection(f, 1, 2, 1e-8)
    n = newton(f, df, 1.5, 1e-8)
    assert b["root"] == pytest.approx(math.sqrt(2), abs=1e-7)
    assert n["root"] == pytest.approx(math.sqrt(2), abs=1e-10)
    assert b["converged"] and n["converged"]
    assert n["iterations"] < b["iterations"]          # Newton is faster


# 2) boundary: root exactly at an endpoint, and exact iteration count
def test_boundary_root_at_endpoint():
    r = bisection(lambda x: x - 1, 1, 3)
    assert r["root"] == 1 and r["iterations"] == 0


def test_bisection_iteration_count_matches_theory():
    # (b-a)/2^n < tol  ->  n = 20 for [1,2], tol=1e-6
    r = bisection(f, 1, 2, 1e-6)
    assert r["iterations"] == 20
    assert r["error_bound"] < 1e-6


# 3) rejected cases
def test_no_sign_change_rejected():
    with pytest.raises(ValueError):
        bisection(f, 2, 3)                # f(2)=2, f(3)=7


def test_bad_interval_and_tol_rejected():
    with pytest.raises(ValueError):
        bisection(f, 2, 1)
    with pytest.raises(ValueError):
        bisection(f, 1, 2, tol=0)
    with pytest.raises(ValueError):
        newton(f, df, 1.5, tol=-1)


def test_newton_zero_derivative_rejected():
    with pytest.raises(ValueError):
        newton(f, df, 0.0)                # f'(0) = 0


# 4) hand-solved: f(x)=x^2-2, x0=1.5 -> x1 = 1.5 - 0.25/3 = 1.416666...
def test_newton_hand_solved_first_step():
    n = newton(f, df, 1.5, tol=1e-12)
    assert n["history"][1] == pytest.approx(1.5 - 0.25 / 3.0)
    assert n["history"][2] == pytest.approx(1.4142156862745097)


# 5) decision function on a real-style polynomial: T(t)=0.1t+20, limit 23 -> t=30
def test_decision_crossing_linear_trend():
    fd, dfd = make_decision_function([0.1, 20.0], 23.0)
    res = decide_crossing(fd, dfd, 0, 49)
    assert res["time_min"] == pytest.approx(30.0, abs=1e-5)
    assert res["difference"] < 1e-5
    with pytest.raises(ValueError):
        bisection(fd, 0, 10)              # limit not yet reached on [0,10]

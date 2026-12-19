"""Integration tests for main.py (Task H): the loops work together on data.csv."""
import pytest
import main


@pytest.fixture(scope="module")
def out():
    return main.run(verbose=False)


def test_data_loaded(out):
    assert out["n_readings"] == 49            # 50 rows, one missing


def test_group_case_1_four_percent_accepted(out):
    assert out["trust"]["percent_error"] == pytest.approx(4, abs=0.1)
    assert bool(out["trust"]["accepted"])


def test_group_case_2_inside_vs_outside(out):
    assert out["gap"][2] == "interpolation"
    assert out["extrapolation"][2] == "extrapolation"


def test_group_case_3_decision_two_methods(out):
    bis, new = out["decision"]
    assert bis["root"] == pytest.approx(new["root"], abs=1e-5)
    assert new["iterations"] < bis["iterations"]
    assert new["root"] == pytest.approx(29.52, abs=0.01)


def test_group_case_4_simpson_odd_rejected():
    import numpy as np
    with pytest.raises(ValueError):
        main.call_integrals(np.arange(48.0), np.ones(48))      # 47 intervals


def test_group_case_5_ode_h05_h01(out):
    assert out["ode"][("RK4", 0.1)]["max_error"] < out["ode"][("Euler", 0.1)]["max_error"]
    assert out["ode"][("Euler", 0.1)]["max_error"] < out["ode"][("Euler", 0.5)]["max_error"]


def test_integral_is_sensible(out):
    tr, sp = out["total"]
    assert 1070 < sp < 1090 and abs(tr - sp) < 5     # mean temp ~22.5 C x 48 min


def test_ode_and_cubic_crossings_are_close(out):
    assert out["ode_crossing"] == pytest.approx(27.49, abs=0.05)
    assert abs(out["ode_crossing"] - out["decision"][1]["root"]) < 3   # within +/- 2-3 min


def test_every_task_reported(out):
    assert set(out["status"]) == set("ABCDEFGH")

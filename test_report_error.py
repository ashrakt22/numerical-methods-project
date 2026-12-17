import pytest
from report_error import report_error

def test_valid_case():
    r = report_error(100, 96, 5)
    assert r["abs_error"] == 4
    assert r["percent_error"] == pytest.approx(4.0)
    assert r["accepted"] is True

def test_boundary_case():
    r = report_error(100, 95, 5)      # exactly 5%
    assert r["accepted"] is True

def test_rejected_case():
    r = report_error(100, 90, 5)      # 10% error
    assert r["accepted"] is False

def test_hand_solved():
    # Sheet 1, Q2: true 23.50, sensor 23.47
    r = report_error(23.50, 23.47, 5)
    assert r["abs_error"] == pytest.approx(0.03)
    assert r["rel_error"] == pytest.approx(0.001277, rel=1e-3)

def test_zero_true_value_rejected():
    with pytest.raises(ValueError):
        report_error(0, 0.002, 5)
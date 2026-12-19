import pytest
from line_fit import line_fit


def test_perfect_line():
    # y = 2x + 1 exactly
    r = line_fit([0, 1, 2, 3], [1, 3, 5, 7])
    assert r["a"] == pytest.approx(2.0)
    assert r["b"] == pytest.approx(1.0)
    assert r["sse"] == pytest.approx(0.0)
    assert r["r2"] == pytest.approx(1.0)


def test_hand_solved():
    # Sheet example: points (1,2), (2,4), (3,5)
    # a = (3*25 - 6*11) / (3*14 - 36) = 9/6 = 1.5, b = 11/3 - 1.5*2 = 0.6667
    r = line_fit([1, 2, 3], [2, 4, 5])
    assert r["a"] == pytest.approx(1.5)
    assert r["b"] == pytest.approx(2 / 3)
    assert r["sse"] == pytest.approx(1 / 6)


def test_residuals_match_sse():
    x, y = [0, 1, 2, 4], [1.1, 2.9, 5.2, 8.9]
    r = line_fit(x, y)
    manual = sum(v * v for v in r["residuals"])
    assert r["sse"] == pytest.approx(manual)
    assert len(r["residuals"]) == len(x)


def test_residuals_sum_to_zero():
    # a least-squares line always has residuals that sum to zero
    r = line_fit([0, 1, 2, 3, 4], [2.2, 2.9, 3.1, 4.4, 4.8])
    assert sum(r["residuals"]) == pytest.approx(0.0, abs=1e-9)


def test_rejects_mismatched_lengths():
    with pytest.raises(ValueError):
        line_fit([1, 2, 3], [1, 2])


def test_rejects_single_point():
    with pytest.raises(ValueError):
        line_fit([1], [2])


def test_rejects_constant_x():
    with pytest.raises(ValueError):
        line_fit([3, 3, 3], [1, 2, 3])

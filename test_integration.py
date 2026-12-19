import pytest
from integration import trapz, simpson


def test_valid_case():
    x, y = [0, 1, 2, 3, 4], [0, 1, 4, 9, 16]
    assert simpson(x, y) == pytest.approx(64 / 3)
    assert trapz(x, y) == pytest.approx(22.0)


def test_boundary_case():
    assert trapz([0, 2], [1, 3]) == pytest.approx(4.0)
    assert simpson([0, 1, 2], [1, 2, 1]) == pytest.approx(10 / 3)


def test_rejected_case():
    with pytest.raises(ValueError):
        simpson([0, 1, 2, 3], [0, 1, 4, 9])
    with pytest.raises(ValueError):
        simpson([0, 1, 3], [0, 1, 9])
    with pytest.raises(ValueError):
        trapz([0, 1, 1], [0, 1, 2])
    with pytest.raises(ValueError):
        trapz([0, 1, 2], [0, 1])


def test_hand_solved():
    # integral of x^2 from 0 to 2: exact 8/3, trapz by hand 3.0, simpson by hand 8/3
    x, y = [0, 1, 2], [0, 1, 4]
    assert trapz(x, y) == pytest.approx(3.0)
    assert simpson(x, y) == pytest.approx(8 / 3)

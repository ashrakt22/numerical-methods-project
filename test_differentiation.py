import math
import pytest
from differentiation import forward_diff, backward_diff, central_diff, second_derivative


def test_values():
    assert forward_diff(math.sin, 1, 1e-6) == pytest.approx(math.cos(1), abs=1e-5)
    assert backward_diff(math.sin, 1, 1e-6) == pytest.approx(math.cos(1), abs=1e-5)
    assert central_diff(lambda t: t * t, 3, 0.5) == pytest.approx(6)
    assert second_derivative(lambda t: t * t, 5, 0.1) == pytest.approx(2, abs=1e-6)


@pytest.mark.parametrize("h", [0, -1])
def test_bad_h(h):
    for fn in (forward_diff, backward_diff, central_diff, second_derivative):
        with pytest.raises(ValueError):
            fn(math.sin, 1, h)
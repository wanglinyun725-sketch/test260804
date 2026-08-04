import pytest

from calc import divide


def test_divide_returns_quotient():
    assert divide(6, 3) == 2
    assert divide(7, 2) == 3.5
    assert divide(-6, 3) == -2


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError, match="division by zero"):
        divide(1, 0)


def test_divide_by_float_zero_raises_value_error():
    with pytest.raises(ValueError, match="division by zero"):
        divide(1.0, 0.0)

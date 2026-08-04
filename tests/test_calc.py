import pytest

from calc import divide


def test_divide_normal():
    assert divide(6, 3) == 2
    assert divide(-9, 3) == -3
    assert divide(1, 4) == 0.25


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError, match="division by zero"):
        divide(1, 0)


def test_divide_by_zero_float():
    with pytest.raises(ValueError, match="division by zero"):
        divide(1.0, 0.0)

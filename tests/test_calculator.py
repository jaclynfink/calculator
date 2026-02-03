import pytest

from calc_lib import calculate


def test_addition():
    assert calculate(3, "+", 4) == 7


def test_subtraction():
    assert calculate(10, "-", 3) == 7


def test_multiplication():
    assert calculate(5, "*", 6) == 30


def test_division():
    assert calculate(14, "/", 2) == 7


def test_division_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        calculate(1, "/", 0)

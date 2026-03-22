import pytest

from ex_pipeline import add, divide


def test_add_positive() -> None:
    assert add(2, 3) == 5


def test_add_negative() -> None:
    assert add(-1, -2) == -3


def test_add_zero() -> None:
    assert add(0, 0) == 0


def test_divide_basic() -> None:
    assert divide(10, 2) == 5.0


def test_divide_negative() -> None:
    assert divide(-6, 3) == -2.0


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)

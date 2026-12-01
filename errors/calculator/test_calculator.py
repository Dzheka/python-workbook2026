import pytest

try:
    from calculator import calculator
except ImportError:
    calculator = None

pytestmark = pytest.mark.skipif(calculator is None, reason="calculator not implemented")


def test_add():
    assert calculator("3 + 4") == 7.0


def test_subtract():
    assert calculator("10 - 15") == -5.0


def test_multiply():
    assert calculator("2.5 * 4") == 10.0


def test_divide():
    assert calculator("7 / 2") == 3.5


def test_negative_numbers():
    assert calculator("-2 * -3") == 6.0


def test_returns_float():
    assert isinstance(calculator("1 + 1"), float)


def test_too_few_parts():
    assert calculator("3 +") == "Error: bad expression"


def test_too_many_parts():
    assert calculator("1 + 2 + 3") == "Error: bad expression"


def test_no_spaces():
    assert calculator("3+4") == "Error: bad expression"


def test_empty():
    assert calculator("") == "Error: bad expression"


def test_first_not_a_number():
    assert calculator("three + 4") == "Error: not a number"


def test_second_not_a_number():
    assert calculator("3 + four") == "Error: not a number"


def test_unknown_operator():
    assert calculator("3 % 4") == "Error: unknown operator"


def test_number_checked_before_operator():
    assert calculator("x ^ 4") == "Error: not a number"


def test_division_by_zero():
    assert calculator("1 / 0") == "Error: division by zero"


def test_zero_divided():
    assert calculator("0 / 5") == 0.0

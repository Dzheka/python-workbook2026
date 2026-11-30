import pytest

try:
    from safe_divide import safe_divide
except ImportError:
    safe_divide = None

pytestmark = pytest.mark.skipif(
    safe_divide is None, reason="safe_divide not implemented"
)


def test_basic():
    assert safe_divide(10, 2) == 5.0


def test_fraction():
    assert safe_divide(1, 4) == 0.25


def test_negative():
    assert safe_divide(-9, 3) == -3.0


def test_divide_by_zero():
    assert safe_divide(7, 0) is None


def test_divide_by_float_zero():
    assert safe_divide(7, 0.0) is None


def test_zero_divided():
    assert safe_divide(0, 5) == 0.0


def test_zero_by_zero():
    assert safe_divide(0, 0) is None


def test_returns_float():
    assert isinstance(safe_divide(6, 3), float)

import pytest

try:
    from validate_age import validate_age
except ImportError:
    validate_age = None

pytestmark = pytest.mark.skipif(
    validate_age is None, reason="validate_age not implemented"
)


def test_valid():
    assert validate_age(25) == 25


def test_zero():
    assert validate_age(0) == 0


def test_upper_limit():
    assert validate_age(150) == 150


def test_negative():
    with pytest.raises(ValueError, match="^age cannot be negative$"):
        validate_age(-1)


def test_too_large():
    with pytest.raises(ValueError, match="^age is too large$"):
        validate_age(151)


def test_string():
    with pytest.raises(TypeError, match="^age must be an integer$"):
        validate_age("20")


def test_float():
    with pytest.raises(TypeError, match="^age must be an integer$"):
        validate_age(20.5)


def test_none():
    with pytest.raises(TypeError):
        validate_age(None)

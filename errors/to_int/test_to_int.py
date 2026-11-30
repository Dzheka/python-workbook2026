import pytest

try:
    from to_int import to_int
except ImportError:
    to_int = None

pytestmark = pytest.mark.skipif(to_int is None, reason="to_int not implemented")


def test_basic():
    assert to_int("42") == 42


def test_spaces():
    assert to_int(" 7 ") == 7


def test_negative():
    assert to_int("-3") == -3


def test_letters():
    assert to_int("abc") == 0


def test_float_text():
    assert to_int("3.5") == 0


def test_empty():
    assert to_int("") == 0


def test_custom_default():
    assert to_int("", -1) == -1


def test_mixed():
    assert to_int("12abc", 99) == 99


def test_default_not_used_when_valid():
    assert to_int("5", 100) == 5

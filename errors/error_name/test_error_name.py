import pytest

try:
    from error_name import error_name
except ImportError:
    error_name = None

pytestmark = pytest.mark.skipif(error_name is None, reason="error_name not implemented")


def test_zero_division():
    assert error_name(lambda: 1 / 0) == "ZeroDivisionError"


def test_value_error():
    assert error_name(lambda: int("abc")) == "ValueError"


def test_index_error():
    assert error_name(lambda: [][0]) == "IndexError"


def test_key_error():
    assert error_name(lambda: {}["k"]) == "KeyError"


def test_type_error():
    assert error_name(lambda: "a" + 1) == "TypeError"


def test_attribute_error():
    assert error_name(lambda: "abc".push()) == "AttributeError"


def test_ok():
    assert error_name(lambda: 42) == "OK"


def test_ok_returning_none():
    assert error_name(lambda: None) == "OK"


def test_called_once():
    calls = []
    error_name(lambda: calls.append(1))
    assert calls == [1]

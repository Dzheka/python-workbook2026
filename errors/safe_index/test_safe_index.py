import pytest

try:
    from safe_index import safe_index
except ImportError:
    safe_index = None

pytestmark = pytest.mark.skipif(safe_index is None, reason="safe_index not implemented")


def test_basic():
    assert safe_index([10, 20, 30], 1) == 20


def test_first():
    assert safe_index([10, 20, 30], 0) == 10


def test_negative():
    assert safe_index([10, 20, 30], -1) == 30


def test_too_big():
    assert safe_index([10, 20, 30], 5) is None


def test_too_negative():
    assert safe_index([10, 20, 30], -4) is None


def test_just_past_end():
    assert safe_index([10, 20, 30], 3) is None


def test_empty_with_default():
    assert safe_index([], 0, "empty") == "empty"


def test_default_not_used_when_valid():
    assert safe_index(["a", "b"], 1, "x") == "b"


def test_item_is_none():
    assert safe_index([None], 0, "x") is None

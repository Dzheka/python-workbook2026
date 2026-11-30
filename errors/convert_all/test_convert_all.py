import pytest

try:
    from convert_all import convert_all
except ImportError:
    convert_all = None

pytestmark = pytest.mark.skipif(
    convert_all is None, reason="convert_all not implemented"
)


def test_all_good():
    assert convert_all(["1", "2", "3"]) == ([1, 2, 3], [])


def test_mixed():
    assert convert_all(["1", "x", "3", "4.5"]) == ([1, 3], ["x", "4.5"])


def test_empty():
    assert convert_all([]) == ([], [])


def test_all_bad():
    assert convert_all(["a", "", "one"]) == ([], ["a", "", "one"])


def test_bad_first():
    assert convert_all(["oops", "10"]) == ([10], ["oops"])


def test_spaces_and_signs():
    assert convert_all([" 5 ", "-2", "+7"]) == ([5, -2, 7], [])


def test_keeps_duplicates():
    assert convert_all(["1", "1", "z", "z"]) == ([1, 1], ["z", "z"])


def test_returns_tuple():
    assert isinstance(convert_all(["1"]), tuple)

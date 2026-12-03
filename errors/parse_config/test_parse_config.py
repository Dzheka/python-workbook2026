import pytest

try:
    from parse_config import parse_config
except ImportError:
    parse_config = None

pytestmark = pytest.mark.skipif(
    parse_config is None, reason="parse_config not implemented"
)


def test_basic():
    assert parse_config(["host=localhost", "port=8080"]) == {
        "host": "localhost",
        "port": "8080",
    }


def test_strips_spaces():
    assert parse_config(["  host =  localhost  "]) == {"host": "localhost"}


def test_skips_blank_and_comments():
    lines = ["", "   ", "# comment", "  # indented comment", "a=1"]
    assert parse_config(lines) == {"a": "1"}


def test_value_with_equals():
    assert parse_config(["url=a=b"]) == {"url": "a=b"}


def test_empty_value():
    assert parse_config(["name="]) == {"name": ""}


def test_empty_list():
    assert parse_config([]) == {}


def test_keeps_order():
    assert list(parse_config(["b=1", "a=2", "c=3"])) == ["b", "a", "c"]


def test_missing_equals():
    with pytest.raises(ValueError, match="^line 3: missing '='$"):
        parse_config(["a=1", "# ok", "broken"])


def test_missing_equals_first_line():
    with pytest.raises(ValueError, match="^line 1: missing '='$"):
        parse_config(["oops"])


def test_empty_key():
    with pytest.raises(ValueError, match="^line 2: empty key$"):
        parse_config(["a=1", " = 5"])


def test_duplicate_key():
    with pytest.raises(ValueError, match="^line 2: duplicate key 'a'$"):
        parse_config(["a=1", "a=2"])


def test_duplicate_after_strip():
    with pytest.raises(ValueError, match="^line 4: duplicate key 'port'$"):
        parse_config(["port=1", "", "# x", " port = 2"])


def test_first_error_wins():
    with pytest.raises(ValueError, match="^line 2: missing '='$"):
        parse_config(["a=1", "bad", "a=2"])

import pytest

try:
    from flatten_list import flatten_list
except ImportError:
    flatten_list = None

pytestmark = pytest.mark.skipif(
    flatten_list is None, reason="flatten_list not implemented"
)


@pytest.mark.parametrize(
    "items, expected",
    [
        ([], []),
        ([2, 3, 5], [2, 3, 5]),
        ([2, [3, 5], 7], [2, 3, 5, 7]),
        ([[2, 3], [5, 7]], [2, 3, 5, 7]),
        ([2, [3, [5, [7]]]], [2, 3, 5, 7]),
        ([[[[2]]]], [2]),
        ([2, [], 3, [], 5], [2, 3, 5]),
        ([[2, 3, 5]], [2, 3, 5]),
    ],
)
def test_flatten_list(items, expected):
    assert flatten_list(items) == expected

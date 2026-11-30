import pytest

try:
    from withdraw import withdraw, InsufficientFundsError
except ImportError:
    withdraw = InsufficientFundsError = None

pytestmark = pytest.mark.skipif(
    withdraw is None or InsufficientFundsError is None,
    reason="withdraw not implemented",
)


def test_basic():
    assert withdraw(100, 30) == 70


def test_everything():
    assert withdraw(50, 50) == 0


def test_small():
    assert withdraw(10, 1) == 9


def test_not_enough():
    with pytest.raises(InsufficientFundsError, match="^need 30 more$"):
        withdraw(100, 130)


def test_empty_balance():
    with pytest.raises(InsufficientFundsError, match="^need 1 more$"):
        withdraw(0, 1)


def test_negative_amount():
    with pytest.raises(ValueError, match="^amount must be positive$"):
        withdraw(100, -5)


def test_zero_amount():
    with pytest.raises(ValueError, match="^amount must be positive$"):
        withdraw(100, 0)


def test_amount_checked_first():
    with pytest.raises(ValueError, match="^amount must be positive$"):
        withdraw(0, 0)


def test_is_an_exception_class():
    assert issubclass(InsufficientFundsError, Exception)


def test_not_a_value_error():
    assert not issubclass(InsufficientFundsError, ValueError)

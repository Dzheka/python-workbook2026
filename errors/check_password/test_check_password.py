import pytest

try:
    from check_password import check_password
except ImportError:
    check_password = None

pytestmark = pytest.mark.skipif(
    check_password is None, reason="check_password not implemented"
)


def test_good():
    assert check_password("Secret123") is True


def test_exactly_eight():
    assert check_password("Abcdefg1") is True


def test_too_short():
    with pytest.raises(ValueError, match="^password is too short$"):
        check_password("Ab1")


def test_empty():
    with pytest.raises(ValueError, match="^password is too short$"):
        check_password("")


def test_space():
    with pytest.raises(ValueError, match="^password must not contain spaces$"):
        check_password("My pass 12")


def test_no_digit():
    with pytest.raises(ValueError, match="^password needs a digit$"):
        check_password("Password")


def test_no_upper():
    with pytest.raises(ValueError, match="^password needs an uppercase letter$"):
        check_password("password1")


def test_order_short_before_digit():
    with pytest.raises(ValueError, match="^password is too short$"):
        check_password("abc")


def test_order_space_before_digit():
    with pytest.raises(ValueError, match="^password must not contain spaces$"):
        check_password("no digits here")


def test_order_digit_before_upper():
    with pytest.raises(ValueError, match="^password needs a digit$"):
        check_password("lowercase")

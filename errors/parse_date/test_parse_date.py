import pytest

try:
    from parse_date import parse_date
except ImportError:
    parse_date = None

pytestmark = pytest.mark.skipif(parse_date is None, reason="parse_date not implemented")


def test_basic():
    assert parse_date("25.12.2026") == (25, 12, 2026)


def test_leading_zeros():
    assert parse_date("01.02.2000") == (1, 2, 2000)


def test_leap_day():
    assert parse_date("29.02.2024") == (29, 2, 2024)


def test_leap_day_400():
    assert parse_date("29.02.2000") == (29, 2, 2000)


def test_last_day_of_month():
    assert parse_date("31.01.2026") == (31, 1, 2026)


def test_wrong_separator():
    with pytest.raises(ValueError, match="^bad format$"):
        parse_date("25/12/2026")


def test_too_few_parts():
    with pytest.raises(ValueError, match="^bad format$"):
        parse_date("25.12")


def test_too_many_parts():
    with pytest.raises(ValueError, match="^bad format$"):
        parse_date("1.1.1.2026")


def test_not_a_number():
    with pytest.raises(ValueError, match="^bad format$"):
        parse_date("aa.12.2026")


def test_empty():
    with pytest.raises(ValueError, match="^bad format$"):
        parse_date("")


def test_month_13():
    with pytest.raises(ValueError, match="^bad month$"):
        parse_date("01.13.2026")


def test_month_0():
    with pytest.raises(ValueError, match="^bad month$"):
        parse_date("01.00.2026")


def test_day_0():
    with pytest.raises(ValueError, match="^bad day$"):
        parse_date("00.05.2026")


def test_april_31():
    with pytest.raises(ValueError, match="^bad day$"):
        parse_date("31.04.2026")


def test_feb_29_not_leap():
    with pytest.raises(ValueError, match="^bad day$"):
        parse_date("29.02.2026")


def test_feb_29_century():
    with pytest.raises(ValueError, match="^bad day$"):
        parse_date("29.02.1900")


def test_month_checked_before_day():
    with pytest.raises(ValueError, match="^bad month$"):
        parse_date("40.13.2026")

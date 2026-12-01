import pytest

try:
    from retry import retry
except ImportError:
    retry = None

pytestmark = pytest.mark.skipif(retry is None, reason="retry not implemented")


class Flaky:
    """Fails `failures` times, then returns "done". Counts its calls."""

    def __init__(self, failures, error=ConnectionError):
        self.failures = failures
        self.error = error
        self.calls = 0

    def __call__(self):
        self.calls += 1
        if self.calls <= self.failures:
            raise self.error(f"fail {self.calls}")
        return "done"


def test_works_first_time():
    f = Flaky(0)
    assert retry(f, 3) == "done"
    assert f.calls == 1


def test_works_after_failures():
    f = Flaky(2)
    assert retry(f, 5) == "done"
    assert f.calls == 3


def test_works_on_last_attempt():
    f = Flaky(2)
    assert retry(f, 3) == "done"
    assert f.calls == 3


def test_all_fail_reraises_last():
    f = Flaky(10)
    with pytest.raises(ConnectionError, match="^fail 3$"):
        retry(f, 3)
    assert f.calls == 3


def test_keeps_exception_type():
    f = Flaky(10, error=KeyError)
    with pytest.raises(KeyError):
        retry(f, 2)


def test_one_attempt():
    f = Flaky(1)
    with pytest.raises(ConnectionError, match="^fail 1$"):
        retry(f, 1)
    assert f.calls == 1


def test_returns_any_value():
    assert retry(lambda: 0, 1) == 0
    assert retry(lambda: None, 1) is None


def test_zero_attempts():
    f = Flaky(0)
    with pytest.raises(ValueError, match="^attempts must be at least 1$"):
        retry(f, 0)
    assert f.calls == 0


def test_negative_attempts():
    with pytest.raises(ValueError, match="^attempts must be at least 1$"):
        retry(lambda: 1, -2)

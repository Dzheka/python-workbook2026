# Retry

Call an unreliable function again and again until it works.

## Task

Write a function `retry(func, attempts)` that calls `func()` (with no arguments) up to `attempts` times.

- As soon as a call works, return its result — do not call `func` again
- If a call raises an `Exception`, try again
- If every attempt fails, raise the **last** exception again (a bare `raise` inside `except` does this, or keep it
  in a variable and `raise` it after the loop)
- If `attempts` is less than 1, raise `ValueError("attempts must be at least 1")` without calling `func`

## Template

```python
def retry(func, attempts: int):
    pass


calls = 0


def flaky():
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError(f"try {calls} failed")
    return "connected"


if __name__ == "__main__":
    print(retry(flaky, 5))  # connected
    print(calls)  # 3
    calls = 0
    try:
        retry(flaky, 2)
    except ConnectionError as e:
        print(e)  # try 2 failed
```

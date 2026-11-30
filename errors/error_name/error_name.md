# Error Name

Find out which error a piece of code raises.

## Task

Write a function `error_name(func)` that calls `func()` (with no arguments) once.

- If the call raises an exception, return the name of its class, e.g. `"ZeroDivisionError"`
- If the call works, return `"OK"`
- Catch with `except Exception as e:` and use `type(e).__name__` to get the name

## Template

```python
def error_name(func) -> str:
    pass


def divide_by_zero():
    return 1 / 0


def bad_number():
    return int("abc")


def fine():
    return 42


if __name__ == "__main__":
    print(error_name(divide_by_zero))  # ZeroDivisionError
    print(error_name(bad_number))  # ValueError
    print(error_name(fine))  # OK
```

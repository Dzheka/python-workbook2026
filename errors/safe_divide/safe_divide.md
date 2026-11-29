# Safe Divide

Divide two numbers without crashing on zero.

## Task

Write a function `safe_divide(a, b)` that returns `a / b`.

- If `b` is zero, Python raises `ZeroDivisionError` — catch it and return `None`
- Use `try`/`except`, not an `if` check

## Template

```python
def safe_divide(a: float, b: float) -> float | None:
    pass


if __name__ == "__main__":
    print(safe_divide(10, 2))  # 5.0
    print(safe_divide(1, 4))  # 0.25
    print(safe_divide(-9, 3))  # -3.0
    print(safe_divide(7, 0))  # None
    print(safe_divide(0, 5))  # 0.0
```

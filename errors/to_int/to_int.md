# To Int

Turn text into a whole number, or fall back to a default.

## Task

Write a function `to_int(text, default=0)` that converts `text` to an `int`.

- Use `int(text)`; it already ignores spaces around the number (`" 7 "` → `7`)
- If `int()` raises `ValueError`, return `default` instead
- `"3.5"` is not a whole number, so it gives `default` too

## Template

```python
def to_int(text: str, default: int = 0) -> int:
    pass


if __name__ == "__main__":
    print(to_int("42"))  # 42
    print(to_int(" 7 "))  # 7
    print(to_int("-3"))  # -3
    print(to_int("abc"))  # 0
    print(to_int("3.5"))  # 0
    print(to_int("", -1))  # -1
```

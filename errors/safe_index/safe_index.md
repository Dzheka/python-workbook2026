# Safe Index

Read a list item without crashing when the index is out of range.

## Task

Write a function `safe_index(items, index, default=None)` that returns `items[index]`.

- Negative indexes work as usual (`-1` is the last item)
- If the index is out of range, Python raises `IndexError` — catch it and return `default`

## Template

```python
def safe_index(items: list, index: int, default=None):
    pass


if __name__ == "__main__":
    print(safe_index([10, 20, 30], 1))  # 20
    print(safe_index([10, 20, 30], -1))  # 30
    print(safe_index([10, 20, 30], 5))  # None
    print(safe_index([10, 20, 30], -4))  # None
    print(safe_index([], 0, "empty"))  # empty
```

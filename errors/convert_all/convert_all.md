# Convert All

Convert a list of strings to numbers and collect the ones that fail.

## Task

Write a function `convert_all(items)` that tries `int()` on every string in `items`.

- Return a tuple `(numbers, bad)`
- `numbers` is the list of converted ints, in the original order
- `bad` is the list of strings that raised `ValueError`, in the original order
- One bad string must not stop the loop — catch the error *inside* the loop

## Template

```python
def convert_all(items: list[str]) -> tuple[list[int], list[str]]:
    pass


if __name__ == "__main__":
    print(convert_all(["1", "2", "3"]))  # ([1, 2, 3], [])
    print(convert_all(["1", "x", "3", "4.5"]))  # ([1, 3], ['x', '4.5'])
    print(convert_all([]))  # ([], [])
```

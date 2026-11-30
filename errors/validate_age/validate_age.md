# Validate Age

Refuse bad input by raising an error yourself.

## Task

Write a function `validate_age(age)` that returns `age` if it is a sensible age, and raises an error otherwise.
Check in this order:

1. `age` is not an `int` → raise `TypeError("age must be an integer")`
2. `age` is below 0 → raise `ValueError("age cannot be negative")`
3. `age` is above 150 → raise `ValueError("age is too large")`

Otherwise return `age` unchanged. Use `isinstance(age, int)` for the first check.

## Template

```python
def validate_age(age: int) -> int:
    pass


if __name__ == "__main__":
    print(validate_age(25))  # 25
    print(validate_age(0))  # 0
    try:
        validate_age(-1)
    except ValueError as e:
        print(e)  # age cannot be negative
    try:
        validate_age("20")
    except TypeError as e:
        print(e)  # age must be an integer
```

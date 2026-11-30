# Parse Date

Read a date like `"25.12.2026"` and reject anything that is not a real date.

## Task

Write a function `parse_date(text)` that returns a tuple `(day, month, year)` of ints. Check in this order and raise
`ValueError` on the first problem:

1. The text does not split on `"."` into exactly three parts, or a part is not a whole number →
   `"bad format"`. Catch the `ValueError` that `int()` raises and raise your own instead.
2. The month is not between 1 and 12 → `"bad month"`
3. The day is not between 1 and the number of days in that month → `"bad day"`

Days per month: 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31. February has 29 days in a leap year: a year divisible
by 4, except years divisible by 100 that are not divisible by 400.

## Template

```python
def parse_date(text: str) -> tuple[int, int, int]:
    pass


if __name__ == "__main__":
    print(parse_date("25.12.2026"))  # (25, 12, 2026)
    print(parse_date("29.02.2024"))  # (29, 2, 2024)
    for bad in ["25/12/2026", "aa.12.2026", "01.13.2026", "31.04.2026", "29.02.2026"]:
        try:
            parse_date(bad)
        except ValueError as e:
            print(bad, "->", e)
    # 25/12/2026 -> bad format
    # aa.12.2026 -> bad format
    # 01.13.2026 -> bad month
    # 31.04.2026 -> bad day
    # 29.02.2026 -> bad day
```

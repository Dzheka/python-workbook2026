# Calculator

Evaluate a tiny expression like `"3 + 4"` and turn every failure into a message.

## Task

Write a function `calculator(expression)` that takes a number, an operator and a number separated by single spaces,
and returns the result as a `float`. Supported operators: `+`, `-`, `*`, `/`.

The function never raises. Instead it **returns** an error string, checking in this order:

1. The expression does not split on spaces into exactly three parts → `"Error: bad expression"`
2. A number fails `float()` → `"Error: not a number"`
3. The operator is not one of the four → `"Error: unknown operator"`
4. Division by zero → `"Error: division by zero"` (catch `ZeroDivisionError`)

## Template

```python
def calculator(expression: str) -> float | str:
    pass


if __name__ == "__main__":
    print(calculator("3 + 4"))  # 7.0
    print(calculator("7 / 2"))  # 3.5
    print(calculator("2.5 * 4"))  # 10.0
    print(calculator("3 +"))  # Error: bad expression
    print(calculator("three + 4"))  # Error: not a number
    print(calculator("3 % 4"))  # Error: unknown operator
    print(calculator("1 / 0"))  # Error: division by zero
```

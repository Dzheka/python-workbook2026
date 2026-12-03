def calculator(expression: str) -> float | str:
    parts = expression.split(" ")
    if len(parts) != 3:
        return "Error: bad expression"

    a_s, op, b_s = parts

    try:
        a = float(a_s)
        b = float(b_s)
    except ValueError:
        return "Error: not a number"

    if op not in {"+", "-", "*", "/"}:
        return "Error: unknown operator"

    try:
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        else:
            return a / b
    except ZeroDivisionError:
        return "Error: division by zero"


if __name__ == "__main__":
    print(calculator("3 + 4"))        # 7.0
    print(calculator("7 / 2"))        # 3.5
    print(calculator("2.5 * 4"))      # 10.0
    print(calculator("3 +"))          # Error: bad expression
    print(calculator("three + 4"))    # Error: not a number
    print(calculator("3 % 4"))        # Error: unknown operator
    print(calculator("1 / 0"))        # Error: division by zero
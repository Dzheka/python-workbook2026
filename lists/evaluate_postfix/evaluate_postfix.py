def evaluate_postfix(tokens: list[str]) -> float:
    values = []

    for token in tokens:
        if token == "~":
            values.append(-values.pop())
        elif token in ["+", "-", "*", "/", "^"]:
            right = values.pop()
            left = values.pop()

            if token == "+":
                values.append(left + right)
            elif token == "-":
                values.append(left - right)
            elif token == "*":
                values.append(left * right)
            elif token == "/":
                values.append(left / right)
            else:
                values.append(left ** right)
        else:
            values.append(float(token))

    return values[0]


if __name__ == "__main__":
    print(evaluate_postfix(["3", "5", "2", "*", "+"]))
    print(evaluate_postfix(["3", "5", "+", "2", "*"]))
    print(evaluate_postfix(["15", "7", "1", "1", "+", "-", "/"]))

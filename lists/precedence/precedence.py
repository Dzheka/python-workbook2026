def precedence(op: str) -> int:
    if op == "+" or op == "-":
        return 1
    if op == "*" or op == "/":
        return 2
    if op == "^":
        return 3
    if op == "~":
        return 4
    return 0


if __name__ == "__main__":
    for operation in ["+", "-", "*", "/", "^", "~"]:
        print(precedence(operation))

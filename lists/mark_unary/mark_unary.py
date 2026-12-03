def mark_unary(tokens: list[str]) -> list[str]:
    result = []
    operators = ["+", "-", "*", "/", "^", "~"]

    for index, token in enumerate(tokens):
        if token == "-" and (
            index == 0 or tokens[index - 1] == "(" or tokens[index - 1] in operators
        ):
            result.append("~")
        else:
            result.append(token)

    return result


if __name__ == "__main__":
    print(mark_unary(["-", "5", "+", "3"]))
    print(mark_unary(["(", "-", "5", ")", "*", "2"]))
    print(mark_unary(["3", "-", "5"]))

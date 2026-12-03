from lists.mark_unary.mark_unary import mark_unary
from lists.precedence.precedence import precedence


def infix_to_postfix(tokens: list[str]) -> list[str]:
    output = []
    operators = []

    for token in mark_unary(tokens):
        if token.isdigit():
            output.append(token)
        elif token == "(":
            operators.append(token)
        elif token == ")":
            while operators and operators[-1] != "(":
                output.append(operators.pop())
            if operators:
                operators.pop()
        else:
            while (
                operators
                and operators[-1] != "("
                and precedence(operators[-1]) >= precedence(token)
            ):
                output.append(operators.pop())
            operators.append(token)

    while operators:
        output.append(operators.pop())

    return output


if __name__ == "__main__":
    print(infix_to_postfix(["3", "+", "5", "*", "2"]))
    print(infix_to_postfix(["(", "3", "+", "5", ")", "*", "2"]))

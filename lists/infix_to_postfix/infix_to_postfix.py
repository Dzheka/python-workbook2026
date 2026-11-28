from lists.precedence.precedence import precedence


def infix_to_postfix(tokens):
    output, operators = [], []
    for token in tokens:
        if token == "(":
            operators.append(token)
        elif token == ")":
            while operators[-1] != "(":
                output.append(operators.pop())
            operators.pop()
        elif precedence(token):
            while operators and operators[-1] != "(" and precedence(operators[-1]) >= precedence(token):
                output.append(operators.pop())
            operators.append(token)
        else:
            output.append(token)
    output.extend(reversed(operators))
    return output

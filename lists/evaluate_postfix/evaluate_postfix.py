import operator


OPERATORS = {"+": operator.add, "-": operator.sub, "*": operator.mul,
             "/": operator.truediv, "^": operator.pow}


def evaluate_postfix(tokens):
    stack = []
    for token in tokens:
        if token == "~":
            stack.append(-stack.pop())
        elif token in OPERATORS:
            right = stack.pop()
            left = stack.pop()
            stack.append(OPERATORS[token](left, right))
        else:
            stack.append(float(token))
    return stack.pop()

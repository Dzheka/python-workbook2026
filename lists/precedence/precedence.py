def precedence(operation):
    return {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3, "~": 4}.get(operation, 0)

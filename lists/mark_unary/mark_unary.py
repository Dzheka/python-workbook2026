def mark_unary(tokens):
    result = []
    for i, token in enumerate(tokens):
        if token == "-" and (i == 0 or tokens[i - 1] in ("(", "+", "-", "*", "/", "^", "~")):
            token = "~"
        result.append(token)
    return result

import re


def tokenize_expression(expr):
    return re.findall(r"\d+|[+*/^()-]", expr)

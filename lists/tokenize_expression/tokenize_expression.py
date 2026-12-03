def tokenize_expression(expr: str) -> list[str]:
    tokens = []
    number = ""

    for character in expr:
        if character.isdigit():
            number += character
        else:
            if number:
                tokens.append(number)
                number = ""
            if not character.isspace():
                tokens.append(character)

    if number:
        tokens.append(number)

    return tokens


if __name__ == "__main__":
    print(tokenize_expression("3+5*2"))
    print(tokenize_expression("(10+20)*3"))
    print(tokenize_expression("15 - 7 + 2"))

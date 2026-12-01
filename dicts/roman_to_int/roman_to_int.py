ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}


def roman_to_int(roman):
    total = previous = 0
    for char in reversed(roman):
        value = ROMAN[char]
        total += -value if value < previous else value
        previous = value
    return total

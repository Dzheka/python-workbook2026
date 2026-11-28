from string import ascii_lowercase


def is_pangram(text):
    return set(ascii_lowercase).issubset(text.lower())

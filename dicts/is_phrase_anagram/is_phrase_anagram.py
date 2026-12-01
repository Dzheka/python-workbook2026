from dicts.is_anagram.is_anagram import is_anagram


def is_phrase_anagram(phrase1, phrase2):
    first = "".join(phrase1.lower().split())
    second = "".join(phrase2.lower().split())
    return is_anagram(first, second)

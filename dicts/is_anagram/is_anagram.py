from dicts.chars_count.chars_count import chars_count


def is_anagram(word1, word2):
    return chars_count(word1) == chars_count(word2)

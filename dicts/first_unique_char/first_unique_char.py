from dicts.chars_count.chars_count import chars_count


def first_unique_char(text):
    counts = chars_count(text)
    return next((char for char, count in counts.items() if count == 1), None)

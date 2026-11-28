from dicts.chars_count.chars_count import chars_count


def most_frequent_char(text):
    counts = chars_count(text)
    return max(counts, key=counts.__getitem__)

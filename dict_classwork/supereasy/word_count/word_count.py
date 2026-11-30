def count_words(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

def unique_words(text):
    counts = count_words(text)
    return sorted(word for word, count in counts.items() if count == 1)
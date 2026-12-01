def is_isogram(text):
    letters = [letter for letter in text.lower() if letter.isalpha()]
    return len(letters) == len(set(letters))

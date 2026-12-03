target = ("a", "e", "i", "o", "u", "y")
target_set = set(target)

def has_six_vowels_in_order(word: str) -> bool:
    lowered = word.lower()

    if sum(1 for ch in lowered if ch in target_set) != len(target):
        return False

    idx = 0
    for ch in lowered:
        if ch == target[idx]:
            idx += 1
            if idx == len(target):
                return True

    return False


def six_vowel_words(file_path: str) -> list[str]:
    matches: list[str] = []

    with open(file_path, "r") as file:
        for line in file:
            word = line.strip()
            if word and has_six_vowels_in_order(word):
                matches.append(word)

    return matches

if __name__ == "__main__":
    # Create a test file
    with open("words.txt", "w") as f:
        f.write("facetiously\n")
        f.write("abstentiously\n")
        f.write("adventitiously\n")
        f.write("hello\n")
        f.write("world\n")

    # Test your function
    words = six_vowel_words("words.txt")
    print(f"Found {len(words)} words with six vowels in order:")
    for word in words:
        print(f"  {word}")
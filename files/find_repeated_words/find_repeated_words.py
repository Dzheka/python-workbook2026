import string

def find_repeated_words(file_path: str) -> list[list[int | str]]:
    repeats: list[list[int | str]] = []
    prev_word: str | None = None

    with open(file_path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            for raw_word in line.split():
                word = raw_word.strip(string.punctuation).lower()
                if not word:
                    continue

                if word == prev_word:
                    repeats.append([line_num, word])

                prev_word = word

    return repeats


if __name__ == "__main__":
    # Create a test file
    with open("sample.txt", "w", encoding="utf-8") as f:
        f.write("The the quick brown fox\n")
        f.write("jumped over over the\n")
        f.write("the lazy dog.\n")

    # Test your function
    repeats = find_repeated_words("sample.txt")
    for line_num, word in repeats:
        print(f"Line {line_num}: '{word}' is repeated")
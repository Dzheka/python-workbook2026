PUNCTUATION = '.,!?;:\'"'


def spell_checker(file_path: str, dictionary_path: str) -> list[str]:
    with open(dictionary_path, "r") as dict_file:
        valid_words = {
            line.strip().lower()
            for line in dict_file
            if line.strip()
        }

    misspelled: list[str] = []
    seen: set[str] = set()

    with open(file_path, "r") as text_file:
        for line in text_file:
            for token in line.split():
                cleaned = token.strip(PUNCTUATION).lower()
                if not cleaned:
                    continue
                if cleaned not in valid_words and cleaned not in seen:
                    seen.add(cleaned)
                    misspelled.append(cleaned)

    return misspelled


if __name__ == "__main__":
    # Create a dictionary file
    with open("dictionary.txt", "w") as f:
        f.write("hello\nworld\npython\ncode\n")

    # Create a text file to check
    with open("text.txt", "w") as f:
        f.write("Hello world! This is pyton code.\n")
        f.write("Some wrng words here.\n")

    # Test your function
    misspelled = spell_checker("text.txt", "dictionary.txt")
    print(f"Misspelled words: {misspelled}")
def letter_frequency(file_path: str) -> dict[str, int]:
    dict = {}

    with open(file_path, 'r') as f:
        for line in f:
            for chr in line:
                if chr.isalpha():
                    dict[chr.lower()]= dict.get(chr.lower(), 0) + 1
        return dict


if __name__ == "__main__":
    # Create a test file
    with open("sample.txt", "w") as f:
        f.write("Hello World!\n")
        f.write("Python is great.\n")

    # Test your function
    freq = letter_frequency("sample.txt")
    for letter, count in sorted(freq.items()):
        print(f"{letter}: {count}")
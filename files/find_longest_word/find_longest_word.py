def find_longest_word(file_path: str) -> str:
    word = ''
    max_len = 0
    with open(file_path, 'r') as f:
        for line in f:
            words = line.split()
            for j in words:
                l = len(j)
                if l > max_len:
                    max_len = l
                    word = j
    return word

if __name__ == "__main__":
    # Create a test file
    with open("text.txt", "w") as f:
        f.write("The quick brown fox jumps over the lazy dog\n")
        f.write("Python programming is wonderful\n")

    # Test your function
    print(find_longest_word("text.txt"))  # "programming"
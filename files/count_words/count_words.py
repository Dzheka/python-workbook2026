def count_words(file_path: str) -> int:
    s = 0
    with open(file_path, 'r', encoding='UTF-8') as f:
        for line in f:
            s += len(line.split())
    return s

if __name__ == "__main__":
    # Create a test file
    with open("text.txt", "w") as f:
        f.write("Hello world\n")
        f.write("This is a test file\n")

    # Test your function
    print(count_words("text.txt"))  # 7
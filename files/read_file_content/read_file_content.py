def read_file_content(file_path: str) -> str:
    s = ''
    with open(file_path, 'r') as f:
        for line in f:
            s += line
    return s


if __name__ == "__main__":
    # Create a test file
    with open("test.txt", "w") as f:
        f.write("Hello, World!\nThis is a test file.")

    # Test your function
    print(read_file_content("test.txt"))
    # Output: Hello, World!
    #         This is a test file.
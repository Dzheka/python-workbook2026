def search_lines(file_path: str, term: str) -> list[list[int | str]]:
    matches: list[list[int | str]] = []
    with open(file_path, "r") as f:
        for line_num, line in enumerate(f, start=1):
            clean_line = line.rstrip("\r\n")
            if term in clean_line:
                matches.append([line_num, clean_line])
    return matches

if __name__ == "__main__":
    # Create a test file
    with open("code.txt", "w") as f:
        f.write("def hello():\n")
        f.write("    print('Hello')\n")
        f.write("def goodbye():\n")
        f.write("    print('Goodbye')\n")

    # Test your function
    print(search_lines("code.txt", "def"))
    # [[1, "def hello():"], [3, "def goodbye():"]]
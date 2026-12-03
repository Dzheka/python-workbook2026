def count_lines(file_path: str) -> int:
    with open(file_path, 'r', encoding='UTF-8') as f:
        line_count = sum(1 for _ in f)
    return line_count
if __name__ == "__main__":
    # Create a test file
    with open("test.txt", "w") as f:
        f.write("Line 1\nLine 2\nLine 3\n")

    # Test your function
    print(count_lines("test.txt"))  # 3
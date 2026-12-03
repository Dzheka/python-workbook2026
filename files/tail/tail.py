def tail(file_path: str, n: int = 10) -> None:
    if n <= 0:
        return

    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines[-n:]:
        print(line.rstrip("\r\n"))

if __name__ == "__main__":
    # Test with sample files
    tail("files/samples/poem.txt", 2)
    # Python is great,
    # And so are you!
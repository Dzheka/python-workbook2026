def head(file_path: str, n: int = 10) -> None:
    if n <= 0:
        return
    with open(file_path, 'r') as f:
        for line in f:
            if n == 0:
                break
            print(line.rstrip("\r\n"))
            n = n - 1




if __name__ == "__main__":
    # Test with sample files
    head("files/samples/poem.txt", 3)
    # Roses are red,
    # Violets are blue,
    # Python is great,
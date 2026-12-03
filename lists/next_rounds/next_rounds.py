def next_rounds(n: int) -> list[int]:
    return [n + 1, n + 2, n + 3]


if __name__ == "__main__":
    print(next_rounds(27))
    print(next_rounds(0))

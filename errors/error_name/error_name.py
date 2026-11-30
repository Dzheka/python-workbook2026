def convert_all(items: list[str]) -> tuple[list[int], list[str]]:
    numbers: list[int] = []
    bad: list[str] = []

    for item in items:
        try:
            numbers.append(int(item))
        except ValueError:
            bad.append(item)

    return numbers, bad


if __name__ == "__main__":
    print(convert_all(["1", "2", "3"]))  # ([1, 2, 3], [])
    print(convert_all(["1", "x", "3", "4.5"]))  # ([1, 3], ['x', '4.5'])
    print(convert_all([]))  # ([], [])
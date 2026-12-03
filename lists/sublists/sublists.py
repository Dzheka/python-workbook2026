def sublists(l: list) -> list[list]:
    result = [[]]
    for start in range(len(l)):
        for end in range(start + 1, len(l) + 1):
            result.append(l[start:end])
    return result


if __name__ == "__main__":
    print(sublists([2, 3, 5]))

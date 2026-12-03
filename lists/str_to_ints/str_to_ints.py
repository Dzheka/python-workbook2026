def str_to_ints(string: str) -> list[int]:
    numbers = []
    for word in string.split():
        numbers.append(int(word))
    return numbers


if __name__ == "__main__":
    print(str_to_ints("2 3 5 7 11"))
    print(str_to_ints("10 -5 3"))
    print(str_to_ints(""))

def reverse_list(string: str) -> list[int]:
    numbers = []
    for word in string.split():
        numbers.append(int(word))
    return numbers[::-1]


if __name__ == "__main__":
    print(reverse_list("2 3 5 7 11"))
    print(reverse_list("10 -5 3"))
    print(reverse_list(""))

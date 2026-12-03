def is_sublist(main_list: list, sub: list) -> bool:
    if len(sub) == 0:
        return True
    if len(sub) > len(main_list):
        return False

    for start in range(len(main_list) - len(sub) + 1):
        if main_list[start:start + len(sub)] == sub:
            return True
    return False


if __name__ == "__main__":
    print(is_sublist([2, 3, 5, 7, 11], [3, 5, 7]))
    print(is_sublist([2, 3, 5, 7, 11], [3, 7]))
    print(is_sublist([2, 3, 5], []))

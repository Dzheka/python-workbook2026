def copy_list(l: list) -> list:
    return l[:]


def are_different_objects(l1: list, l2: list) -> bool:
    return l1 is not l2


if __name__ == "__main__":
    original = [2, 3, 5, 7, 11]
    copied = copy_list(original)
    print(copied)
    print(are_different_objects(original, copied))

def two_list_sum(list1: list[int], list2: list[int]) -> list[int]:
    result = []
    for number1, number2 in zip(list1, list2):
        result.append(number1 + number2)
    return result


if __name__ == "__main__":
    print(two_list_sum([2, 3, 5], [7, 11, 13]))
    print(two_list_sum([10, 20], [5, 10]))

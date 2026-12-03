def merge_sort(list1: list[int], list2: list[int]) -> list[int]:
    result = []
    index1 = 0
    index2 = 0

    while index1 < len(list1) and index2 < len(list2):
        if list1[index1] <= list2[index2]:
            result.append(list1[index1])
            index1 += 1
        else:
            result.append(list2[index2])
            index2 += 1

    while index1 < len(list1):
        result.append(list1[index1])
        index1 += 1

    while index2 < len(list2):
        result.append(list2[index2])
        index2 += 1

    return result


if __name__ == "__main__":
    print(merge_sort([2, 5, 11], [3, 7, 13]))
    print(merge_sort([2, 3], [5, 7]))

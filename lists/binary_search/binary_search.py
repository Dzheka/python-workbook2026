def binary_search(items: list, target) -> int:
    low = 0
    high = len(items) - 1

    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


if __name__ == "__main__":
    items = [2, 3, 5, 7, 11]
    print(binary_search(items, 5))
    print(binary_search(items, 4))

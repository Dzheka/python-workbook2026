def remove_outliers(numbers: list[int]) -> list[int]:
    result = numbers[:]
    result.remove(min(result))
    result.remove(max(result))
    return result


if __name__ == "__main__":
    print(remove_outliers([2, 3, 5, 7, 11]))
    print(remove_outliers([10, 5, 8, 3]))
    print(remove_outliers([3, 7, 1, 9, 4, 6]))

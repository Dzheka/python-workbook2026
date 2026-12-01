def find_missing(numbers, n):
    present = set(numbers)
    return [number for number in range(1, n + 1) if number not in present]

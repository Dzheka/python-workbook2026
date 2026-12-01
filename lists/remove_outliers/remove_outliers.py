def remove_outliers(numbers):
    result = numbers.copy()
    result.remove(min(numbers))
    result.remove(max(numbers))
    return result

def longest_consecutive(numbers):
    values = set(numbers)
    best = 0
    for start in values:
        if start - 1 in values:
            continue
        end = start + 1
        while end in values:
            end += 1
        best = max(best, end - start)
    return best

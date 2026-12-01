from math import isqrt


def list_divisors(n):
    if n <= 0:
        return []
    small, large = [], []
    for divisor in range(1, isqrt(n) + 1):
        if n % divisor == 0:
            small.append(divisor)
            complement = n // divisor
            if complement != divisor:
                large.append(complement)
    return small + large[::-1]


# The tests use this name for the same exercise.
divisors = list_divisors

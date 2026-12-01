from lists.divisors.divisors import list_divisors


def is_perfect(n):
    return n > 0 and sum(list_divisors(n)[:-1]) == n

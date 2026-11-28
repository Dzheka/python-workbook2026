from math import isqrt


def sieve_of_eratosthenes(n):
    if n < 2:
        return []
    prime = [False, False] + [True] * (n - 1)
    for number in range(2, isqrt(n) + 1):
        if prime[number]:
            for multiple in range(number * number, n + 1, number):
                prime[multiple] = False
    return [number for number, is_prime in enumerate(prime) if is_prime]

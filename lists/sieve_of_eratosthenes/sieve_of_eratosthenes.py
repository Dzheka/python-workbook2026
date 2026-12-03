def sieve_of_eratosthenes(n: int) -> list[int]:
    if n < 2:
        return []

    is_prime = [True for number in range(n + 1)]
    is_prime[0] = False
    is_prime[1] = False

    number = 2
    while number * number <= n:
        if is_prime[number]:
            multiple = number * number
            while multiple <= n:
                is_prime[multiple] = False
                multiple += number
        number += 1

    primes = []
    for number in range(2, n + 1):
        if is_prime[number]:
            primes.append(number)
    return primes


if __name__ == "__main__":
    print(sieve_of_eratosthenes(20))
    print(sieve_of_eratosthenes(10))

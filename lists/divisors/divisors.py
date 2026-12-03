def divisors(n: int) -> list[int]:
    result = []
    for number in range(1, n + 1):
        if n % number == 0:
            result.append(number)
    return result


def list_divisors(n: int) -> list[int]:
    return divisors(n)


if __name__ == "__main__":
    print(divisors(12))
    print(divisors(7))
    print(divisors(1))

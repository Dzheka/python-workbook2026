def is_perfect(n: int) -> bool:
    total = 0
    for number in range(1, n):
        if n % number == 0:
            total += number
    return total == n


if __name__ == "__main__":
    print(is_perfect(6))
    print(is_perfect(28))
    print(is_perfect(12))

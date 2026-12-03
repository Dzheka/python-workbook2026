class InsufficientFundsError(Exception):
    pass


def withdraw(balance: int, amount: int) -> int:
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientFundsError(f"need {amount - balance} more")
    return balance - amount


if __name__ == "__main__":
    print(withdraw(100, 30))  # 70
    print(withdraw(50, 50))  # 0
    try:
        withdraw(100, 130)
    except InsufficientFundsError as e:
        print(e)  # need 30 more
    try:
        withdraw(100, -5)
    except ValueError as e:
        print(e)  # amount must be positive
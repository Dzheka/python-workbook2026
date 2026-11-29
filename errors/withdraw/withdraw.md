# Withdraw

Take money from a balance, with your own exception class for "not enough money".

## Task

1. Define your own exception class:

   ```python
   class InsufficientFundsError(Exception):
       pass
   ```

2. Write a function `withdraw(balance, amount)` that returns the new balance `balance - amount`. Check in this order:
   - `amount` is 0 or less → raise `ValueError("amount must be positive")`
   - `amount` is more than `balance` → raise `InsufficientFundsError(f"need {amount - balance} more")`

Withdrawing the whole balance is allowed and leaves `0`.

## Template

```python
class InsufficientFundsError(Exception):
    pass


def withdraw(balance: int, amount: int) -> int:
    pass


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
```

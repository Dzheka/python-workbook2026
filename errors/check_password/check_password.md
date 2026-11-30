# Check Password

Reject a weak password and say exactly what is wrong.

## Task

Write a function `check_password(password)` that returns `True` for a good password and raises `ValueError` for a
bad one. Check the rules in this order and raise on the **first** one that fails:

1. Fewer than 8 characters → `"password is too short"`
2. Contains a space → `"password must not contain spaces"`
3. No digit → `"password needs a digit"`
4. No uppercase letter → `"password needs an uppercase letter"`

Use `str.isdigit()` and `str.isupper()` on single characters.

## Template

```python
def check_password(password: str) -> bool:
    pass


if __name__ == "__main__":
    print(check_password("Secret123"))  # True
    for pw in ["abc", "my pass 12", "Password", "password1"]:
        try:
            check_password(pw)
        except ValueError as e:
            print(pw, "->", e)
    # abc -> password is too short
    # my pass 12 -> password must not contain spaces
    # Password -> password needs a digit
    # password1 -> password needs an uppercase letter
```

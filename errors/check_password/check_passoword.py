def check_password(password: str) -> bool:
    if len(password) < 8:
        raise ValueError("password is too short")
    if " " in password:
        raise ValueError("password must not contain spaces")

    has_digit = False
    has_upper = False
    for ch in password:
        if ch.isdigit():
            has_digit = True
        if ch.isupper():
            has_upper = True

    if not has_digit:
        raise ValueError("password needs a digit")
    if not has_upper:
        raise ValueError("password needs an uppercase letter")
    return True


if __name__ == "__main__":
    print(check_password("Secret123"))
    for pw in ["abc", "my pass 12", "Password", "password1"]:
        try:
            check_password(pw)
        except ValueError as e:
            print(pw, "->", e)
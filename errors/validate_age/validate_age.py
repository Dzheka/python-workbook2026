def validate_age(age: int) -> int:
    if not isinstance(age, int):
        raise TypeError("age must be an integer")
    if age < 0:
        raise ValueError("age cannot be negative")
    if age > 150:
        raise ValueError("age is too large")
    return age


if __name__ == "__main__":
    print(validate_age(25))  # 25
    print(validate_age(0))  # 0
    try:
        validate_age(-1)
    except ValueError as e:
        print(e)  # age cannot be negative
    try:
        validate_age("20")
    except TypeError as e:
        print(e)  # age must be an integer
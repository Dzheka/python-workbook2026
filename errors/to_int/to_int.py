def to_int(text: str, default: int = 0) -> int:
    try:
        return int(text)
    except ValueError:
        return default

if __name__ == "__main__":
    print(to_int("42"))  # 42
    print(to_int(" 7 "))  # 7
    print(to_int("-3"))  # -3
    print(to_int("abc"))  # 0
    print(to_int("3.5"))  # 0
    print(to_int("", -1))  # -1

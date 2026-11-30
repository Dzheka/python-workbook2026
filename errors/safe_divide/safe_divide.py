def safe_divide(a: float, b: float) -> float | None:
    try :
        return a / b
    except ZeroDivisionError:
        return None


if __name__ == "__main__":
    print(safe_divide(10, 2))  # 5.0
    print(safe_divide(1, 4))  # 0.25
    print(safe_divide(-9, 3))  # -3.0
    print(safe_divide(7, 0))  # None
    print(safe_divide(0, 5))  # 0.0
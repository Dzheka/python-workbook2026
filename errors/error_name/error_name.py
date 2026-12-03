def error_name(func) -> str:
    try:
        func()
    except Exception as e:
        return e.__class__.__name__
    else:
        return 'OK'



def divide_by_zero():
    return 1 / 0


def bad_number():
    return int("abc")


def fine():
    return 42


if __name__ == "__main__":
    print(error_name(divide_by_zero))  # ZeroDivisionError
    print(error_name(bad_number))  # ValueError
    print(error_name(fine))  # OK
def retry(func, attempts: int):
    pass


calls = 0


def flaky():
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError(f"try {calls} failed")
    return "connected"


if __name__ == "__main__":
    print(retry(flaky, 5))  # connected
    print(calls)  # 3
    calls = 0
    try:
        retry(flaky, 2)
    except ConnectionError as e:
        print(e)  # try 2 failed
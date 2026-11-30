def safe_index(items: list, index: int, default=None):
    try:
        return items[index]
    except IndexError:
        return default


if __name__ == "__main__":
    print(safe_index([10, 20, 30], 1))  # 20
    print(safe_index([10, 20, 30], -1))  # 30
    print(safe_index([10, 20, 30], 5))  # None
    print(safe_index([10, 20, 30], -4))  # None
    print(safe_index([], 0, "empty"))  # empty
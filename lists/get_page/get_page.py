def get_page(items: list, page_num: int, page_size: int) -> list:
    start = (page_num - 1) * page_size
    end = start + page_size
    return items[start:end]


if __name__ == "__main__":
    print(get_page(["a", "b", "c", "d", "e"], 1, 2))
    print(get_page(["a", "b", "c", "d", "e"], 2, 2))
    print(get_page(["a", "b", "c", "d", "e"], 3, 2))

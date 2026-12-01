def is_sublist(main_list, sub):
    size = len(sub)
    return any(main_list[i:i + size] == sub for i in range(len(main_list) - size + 1))

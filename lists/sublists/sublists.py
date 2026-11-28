def sublists(l):
    return [[]] + [l[start:end] for start in range(len(l))
                   for end in range(start + 1, len(l) + 1)]

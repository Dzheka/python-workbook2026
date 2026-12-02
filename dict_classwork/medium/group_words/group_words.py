def by_length(x):
    g = {}
    for i in x:
        g.setdefault(len(i), []).append(i)
    return g
def by_first_letter(x):
    g = {}
    for i in x:
        g.setdefault(i[0].lower(), []).append(i)
    return g
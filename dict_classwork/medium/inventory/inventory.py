def restock(s, d):
    n = dict(s)
    for i, a in d.items():
        n[i] = n.get(i, 0) + a
    return n

def sell(s, o):
    for i, a in o.items():
        if s.get(i, 0) < a:
            return None
    n = dict(s)
    for i, a in o.items():
        n[i] -= a
        if n[i] == 0:
            del n[i]
    return n
def f(x):
    b = {}
    r = []
    for i, j in enumerate(x):
        k = j[0]
        if k == "open":
            b.setdefault(j[1], 0)
        elif k == "deposit":
            t, n, a = j
            if n not in b:
                r.append(i)
            else:
                b[n] += a
        elif k == "withdraw":
            t, n, a = j
            if n not in b or b[n] < a:
                r.append(i)
            else:
                b[n] -= a
        elif k == "transfer":
            t, s, d, a = j
            if s not in b or d not in b or b[s] < a:
                r.append(i)
            else:
                b[s] -= a
                b[d] += a
    return b, r

def balances(x):
    return f(x)[0]

def rejected(x):
    return f(x)[1]
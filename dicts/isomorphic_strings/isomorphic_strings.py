def isomorphic_strings(s, t):
    if len(s) != len(t):
        return False
    mapping = {}
    used = set()
    for source, target in zip(s, t):
        if source in mapping:
            if mapping[source] != target:
                return False
        elif target in used:
            return False
        else:
            mapping[source] = target
            used.add(target)
    return True

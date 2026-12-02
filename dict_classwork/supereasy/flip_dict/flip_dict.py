def invert(d):
    return {v: k for k, v in d.items()}

def keys_for(d, value):
    return sorted([k for k, v in d.items() if v == value])
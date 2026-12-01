def uniques(values):
    result = set()
    for value in values:
        result.add(value)
    return result


def union(set1, set2):
    result = set()
    for group in (set1, set2):
        for value in group:
            result.add(value)
    return result


def intersection(set1, set2):
    result = set()
    for value in set1:
        if value in set2:
            result.add(value)
    return result


def is_subset(subset, superset):
    for value in subset:
        if value not in superset:
            return False
    return True


def symmetric_diff(set1, set2):
    result = set()
    for source, other in ((set1, set2), (set2, set1)):
        for value in source:
            if value not in other:
                result.add(value)
    return result

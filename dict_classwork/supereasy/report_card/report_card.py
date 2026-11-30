def average(grades):
    if not grades:
        return 0
    return round(sum(grades.values()) / len(grades), 1)

def best_student(grades):
    if not grades:
        return None
    best = max(grades.values())
    return min(name for name, score in grades.items() if score == best)

def passed(grades, limit):
    return sorted(name for name, score in grades.items() if score >= limit)
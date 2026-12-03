def shout(words):
    result = []
    for word in words:
        result.append(word + "!")
    return result

def count_short(words):
    count = 0
    for word in words:
        if len(word) < 3:
            count = count + 1
    return count
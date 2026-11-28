def longest_substring_without_repeating(s):
    last_seen = {}
    start = best = 0
    for end, char in enumerate(s):
        start = max(start, last_seen.get(char, -1) + 1)
        last_seen[char] = end
        best = max(best, end - start + 1)
    return best

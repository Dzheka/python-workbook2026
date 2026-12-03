def squares(n):
    result = []
    for i in range(1, n + 1):
        result.append(i * i)
    return result


def list_sum(nums):
    s = 0
    for n in nums:
        s = s + n
    return s
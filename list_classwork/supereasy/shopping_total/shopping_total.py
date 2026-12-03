def count_all(nums):
    count = 0
    for n in nums:
        count = count + 1
    return count


def is_long(nums, limit):
    size = count_all(nums)
    if size > limit:
        return "long"
    else:
        return "short"
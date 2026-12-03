numbers = [4, 9, 2, 9, 7]

max_num = float("-inf")
second_max = float("-inf")

for num in numbers:
    if num > max_num:
        second_max = max_num
        max_num = num
    elif num > second_max and num != max_num:
        second_max = num

print(second_max) 



numbers = [4, 9, 2, 9, 7, 4]

max_num = float("-inf")
second_max = float("-inf")

for num in numbers:
    if num > max_num:
        second_max = max_num
        max_num = num
    elif num > second_max and num != max_num:
        second_max = num

print(second_max) 




numbers = [3, 1, 4, 1, 5]
max_num = float("-inf")
second_max = float("-inf")

for num in numbers:
    if num > max_num:
        second_max = max_num
        max_num = num
    elif num > second_max and num != max_num:
        second_max = num

print(second_max) 


rows = [[1, 2,], [3], [4, 5, 6]]
for row in rows:
    for num in row:
        print(num)


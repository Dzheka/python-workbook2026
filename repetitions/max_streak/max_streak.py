
current = 0
maximum = 0

while True:
    result = input()

    if result == "":
        break

    result = int(result)

    if result == 1:
        current = current + 1
    else:
        if current > maximum:
            maximum = current
        current = 0

if current > maximum:
    maximum = current

print("Maximum streak:", maximum)

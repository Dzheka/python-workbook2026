
total = 0
count = 0

while True:
    number = float(input())

    if number == 0:
        break

    total = total + number
    count = count + 1

if count > 0:
    average = total / count
    print("The average is", average)
else:
    print("No values entered")

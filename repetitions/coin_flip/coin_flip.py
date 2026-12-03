import random

total = 0

for i in range(10):
    previous = random.choice("HT")
    print(previous, end=" ")

    consecutive = 1
    flips = 1

    while consecutive < 3:
        current = random.choice("HT")
        print(current, end=" ")

        flips += 1

        if current == previous:
            consecutive += 1
        else:
            consecutive = 1

        previous = current

    print(f"({flips} flips)")
    total += flips

average = total / 10

print(f"On average, {average} flips were needed.")
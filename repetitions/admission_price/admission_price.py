
total = 0

while True:
    age = input()

    if age == "":
        break

    age = int(age)

    if age <= 2:
        price = 0
    elif age <= 12:
        price = 14
    elif age >= 65:
        price = 18
    else:
        price = 23

    total = total + price

print(f"${total:.2f}")

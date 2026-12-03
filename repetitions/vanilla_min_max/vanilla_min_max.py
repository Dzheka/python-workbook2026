
value = input()

if value != "":
    number = int(value)
    minimum = number
    maximum = number

    while True:
        value = input()

        if value == "":
            break

        number = int(value)

        if number < minimum:
            minimum = number

        if number > maximum:
            maximum = number

    print("Minimum:", minimum)
    print("Maximum:", maximum)

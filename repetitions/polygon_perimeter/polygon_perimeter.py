import math

x1 = float(input("Enter the first x-coordinate: "))
y1 = float(input("Enter the first y-coordinate: "))

first_x = x1
first_y = y1

perimeter = 0

while True:
    x = input("Enter the next x-coordinate (blank to quit): ")

    if x == "":
        break

    x2 = float(x)
    y2 = float(input("Enter the next y-coordinate: "))

    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    perimeter += distance

    x1 = x2
    y1 = y2

perimeter += math.sqrt((first_x - x1)**2 + (first_y - y1)**2)

print("The perimeter of that polygon is", perimeter)
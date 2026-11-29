
total = 0

while True:
    price = input()

    if price == "":
        break

    total = total + round(float(price) * 100)

remainder = total % 5

if remainder < 3:
    cash = total - remainder
else:
    cash = total + (5 - remainder)

print(f"Total: ${total / 100:.2f}")
print(f"Cash payment: ${cash / 100:.2f}")

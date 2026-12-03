print("Celsius    Fahrenheit")

for c in range(0, 101, 10):
    f = c * 9 / 5 + 32
    print(f"{c:<11}{f:.1f}")
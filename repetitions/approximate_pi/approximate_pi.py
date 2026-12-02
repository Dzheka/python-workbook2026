pi = 3.0
n = 2
sign = 1

print("Approximation 1:", pi)

for i in range(2, 16):
    pi = pi + sign * 4 / (n * (n + 1) * (n + 2))
    print("Approximation", str(i) + ":", pi)

    n = n + 2
    sign = -sign
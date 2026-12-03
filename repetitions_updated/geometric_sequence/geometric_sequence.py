start = float(input())
ratio = float(input())
count = int(input())

term = start

for _ in range(count):
    if term.is_integer():
        print(int(term))
    else:
        print(term)

    term *= ratio 
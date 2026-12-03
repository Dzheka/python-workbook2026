total = 0
count = 0 
while True:
    x = float(input())
    if x != 0:
        break
    total = total + x
    count = count + 1
average = sum / count
print (f"Average: {average:.1f}")

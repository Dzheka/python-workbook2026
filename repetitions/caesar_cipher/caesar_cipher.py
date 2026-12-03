message = input()
shift = int(input())

result = ""

for char in message:
    if 'A' <= char <= 'Z':
        result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
    elif 'a' <= char <= 'z':
        result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
    else:
        result += char

print(result)

text = input()
cleaned = ""

for char in text:
    if char.isalnum():
        cleaned = cleaned + char.lower()

palindrome = True

for i in range(len(cleaned) // 2):
    if cleaned[i] != cleaned[-(i + 1)]:
        palindrome = False
        break

if palindrome:
    print(f"`{text}` is a palindrome")
else:
    print(f"`{text}` is not a palindrome")
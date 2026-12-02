password = input()

has_upper = False
has_lower = False
has_digit = False
has_special = False
has_length = False

special = "!@#$%^&*()_+-=[]{}|;:,.<>?"

for char in password:
    if char.isupper():
        has_upper = True

    if char.islower():
        has_lower = True

    if char.isdigit():
        has_digit = True

    if char in special:
        has_special = True

if len(password) >= 8:
    has_length = True

count = has_upper + has_lower + has_digit + has_special + has_length

if count <= 1:
    print("Very Weak")
elif count == 2:
    print("Weak")
elif count == 3:
    print("Medium")
elif count == 4:
    print("Strong")
else:
    print("Very Strong")
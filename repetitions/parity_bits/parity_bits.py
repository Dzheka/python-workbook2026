
while True:
    bits = input()

    if bits == "":
        break

    if len(bits) != 8 or any(bit not in "01" for bit in bits):
        print("Error")
    else:
        ones = bits.count("1")

        if ones % 2 == 0:
            print("Parity bit: 0")
        else:
            print("Parity bit: 1")

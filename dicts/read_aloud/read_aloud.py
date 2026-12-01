ONES = {
    0: 'ZERO', 1: 'ONE', 2: 'TWO', 3: 'THREE', 4: 'FOUR',
    5: 'FIVE', 6: 'SIX', 7: 'SEVEN', 8: 'EIGHT', 9: 'NINE'
}

TEENS = {
    10: 'TEN', 11: 'ELEVEN', 12: 'TWELVE', 13: 'THIRTEEN', 14: 'FOURTEEN',
    15: 'FIFTEEN', 16: 'SIXTEEN', 17: 'SEVENTEEN', 18: 'EIGHTEEN', 19: 'NINETEEN'
}

TENS = {
    20: 'TWENTY', 30: 'THIRTY', 40: 'FORTY', 50: 'FIFTY',
    60: 'SIXTY', 70: 'SEVENTY', 80: 'EIGHTY', 90: 'NINETY'
}


def read_aloud(number):
    if not number:
        return ""
    value = int(number)
    if value == 0:
        return ONES[0]

    words = []
    hundreds, rest = divmod(value, 100)
    if hundreds:
        words.extend((ONES[hundreds], "HUNDRED"))

    if 10 <= rest < 20:
        words.append(TEENS[rest])
    else:
        tens, ones = divmod(rest, 10)
        if tens:
            words.append(TENS[tens * 10])
        if ones:
            words.append(ONES[ones])
    return " ".join(words)

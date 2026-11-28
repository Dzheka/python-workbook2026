from dicts.morse_encode.morse_encode import MORSE_CODE


DECODE = {code: char for char, code in MORSE_CODE.items()}


def morse_decode(morse):
    return "".join(DECODE.get(code, "") for code in morse.split())

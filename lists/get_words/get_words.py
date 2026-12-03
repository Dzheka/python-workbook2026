def get_words(sentence: str) -> list[str]:
    return sentence.split()


if __name__ == "__main__":
    print(get_words("Hello world"))
    print(get_words("Python is fun"))
    print(get_words(""))

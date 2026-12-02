def redact_text(input_path: str, words_path: str, output_path: str) -> int:
    sensitive = []
    with open(words_path, "r") as f:
        for line in f:
            word = line.strip().lower()
            if word:
                sensitive.append(word)

    c = 0
    with open(output_path, "w") as out:
        with open(input_path, "r" ) as inp:
            for line in inp:
                current_word = []
                out_line = []

                for ch in line:

                    if ch.isalnum() or ch == "_":
                        current_word.append(ch)

                    else:
                        if current_word:
                            word_str = "".join(current_word)
                            if word_str.lower() in sensitive:
                                out_line.append("*" * len(word_str))
                                c += 1
                            else:
                                out_line.append(word_str)
                            current_word = []
                        out_line.append(ch)

                if current_word:
                    word_str = "".join(current_word)
                    if word_str.lower() in sensitive:
                        out_line.append("*" * len(word_str))
                        c += 1
                    else:
                        out_line.append(word_str)

                out.write("".join(out_line))
    return c

if __name__ == "__main__":
    # Create a sensitive words file
    with open("sensitive.txt", "w") as f:
        f.write("secret\npassword\nconfidential\n")

    # Create a text file
    with open("document.txt", "w") as f:
        f.write("This is a secret document.\n")
        f.write("The password is hidden.\n")
        f.write("Public information here.\n")

    # Test your function
    count = redact_text("document.txt", "sensitive.txt", "redacted.txt")
    print(f"Redacted {count} words")

    # View redacted file
    with open("redacted.txt", "r") as f:
        print(f.read())
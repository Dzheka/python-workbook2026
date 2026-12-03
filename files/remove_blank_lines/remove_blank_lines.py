def remove_blank_lines(input_path: str, output_path: str) -> int:
    with open(output_path, 'w') as out:
        with open(input_path, 'r') as inp:
            c = 0
            for line in inp:
                if not line.strip():
                    c += 1
                    continue
                else:
                    out.write(line )
    return c


if __name__ == "__main__":
    # Create a test file with blank lines
    with open("input.txt", "w") as f:
        f.write("Line 1\n")
        f.write("\n")
        f.write("Line 2\n")
        f.write("   \n")
        f.write("Line 3\n")

    # Test your function
    removed = remove_blank_lines("input.txt", "output.txt")
    print(f"Removed {removed} blank lines")  # Removed 2 blank lines

    # Verify output
    with open("output.txt", "r") as f:
        print(f.read())
def find_missing_comments(file_path: str) -> list[list[int | str]]:
    missing: list[list[int | str]] = []
    comment = False

    with open(file_path, "r", encoding="utf-8") as f:
        for n, line in enumerate(f, start=1):
            stripped = line.strip()

            if "#" in line:
                comment = True
            elif line.startswith("def"):
                if not comment:
                    after_def = line[3:].lstrip()
                    paren_index = after_def.find("(")
                    func_name = (
                        after_def[:paren_index].strip() if paren_index != -1 else ""
                    )
                    missing.append([n, func_name])
                comment = False
            elif stripped:
                comment = False

    return missing

if __name__ == "__main__":
    # Create a test Python file
    with open("code.py", "w") as f:
        f.write("# This is documented\n")
        f.write("def good_function():\n")
        f.write("    pass\n")
        f.write("\n")
        f.write("def bad_function():\n")
        f.write("    pass\n")

    # Test your function
    missing = find_missing_comments("code.py")
    for line_num, func_name in missing:
        print(f"Line {line_num}: {func_name} has no comment")
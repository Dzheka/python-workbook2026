def load_elements(file_path: str) -> dict:
    elements = {
        "by_number": {},
        "by_symbol": {},
        "by_name": {},
    }
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) < 3:
                continue
            num, symbol, element = parts[0], parts[1], " ".join(parts[2:])
            elements["by_number"][num] = element
            elements["by_symbol"][symbol.lower()] = element
            elements["by_name"][element.lower()] = element
    return elements

def lookup_element(elements: dict, query: str) -> str | None:
    cleaned = query.strip()
    if not cleaned:
        return None

    by_number = elements.get("by_number", {})
    if cleaned in by_number:
        return by_number[cleaned]

    lowered = cleaned.lower()

    by_symbol = elements.get("by_symbol", {})
    if lowered in by_symbol:
        return by_symbol[lowered]

    by_name = elements.get("by_name", {})
    if lowered in by_name:
        return by_name[lowered]

    return None

if __name__ == "__main__":
    # Create an elements data file
    with open("elements.txt", "w") as f:
        f.write("1 H Hydrogen\n")
        f.write("2 He Helium\n")
        f.write("6 C Carbon\n")
        f.write("8 O Oxygen\n")

    # Test your functions
    elements = load_elements("elements.txt")

    # Lookup by atomic number
    print(lookup_element(elements, "1"))  # Hydrogen

    # Lookup by symbol
    print(lookup_element(elements, "He"))  # Helium

    # Lookup by name
    print(lookup_element(elements, "Carbon"))  # Carbon

    # Not found
    print(lookup_element(elements, "99"))  # None

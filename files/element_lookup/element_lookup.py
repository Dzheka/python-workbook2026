def load_elements(file_path: str) -> dict:
    dict = {}
    with open(file_path, 'r', encoding='UTF-8') as f:
        for line in f:
            element, symbol = line.split()
            dict[element] = symbol


def lookup_element(elements: dict, query: str) -> str | None:
    pass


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

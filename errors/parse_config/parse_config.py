def parse_config(lines: list[str]) -> dict[str, str]:
    config: dict[str, str] = {}

    for n, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()

        if not line or line[0] == ("#"):
            continue

        if "=" not in line:
            raise ValueError(f"line {n}: missing '='")

        raw_key, raw_value = line.split("=", 1)
        key = raw_key.strip()
        value = raw_value.strip()

        if not key:
            raise ValueError(f"line {n}: empty key")

        if key in config:
            raise ValueError(f"line {n}: duplicate key '{key}'")

        config[key] = value

    return config


if __name__ == "__main__":
    print(parse_config(["host = localhost", "port=8080", "", "# comment", "url=a=b"]))
    # {'host': 'localhost', 'port': '8080', 'url': 'a=b'}

    try:
        parse_config(["a=1", "# ok", "broken"])
    except ValueError as e:
        print(e)  # line 3: missing '='

    try:
        parse_config(["a=1", "a=2"])
    except ValueError as e:
        print(e)  # line 2: duplicate key 'a'
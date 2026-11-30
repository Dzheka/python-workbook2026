# Parse Config

Read `key=value` settings and report the line number of the first broken line.

## Task

Write a function `parse_config(lines)` that turns a list of lines into a dictionary.

- Strip spaces around every line, key and value
- Skip empty lines and lines that start with `#` (comments)
- Split each line on the **first** `=` only — the value may contain `=` too
- An empty value is allowed: `"name="` gives `{"name": ""}`

Raise `ValueError` on the first broken line. `n` is the line's position in `lines`, counting from 1 (skipped lines
count too):

| Problem                     | Message                          |
|-----------------------------|----------------------------------|
| no `=` in the line          | `f"line {n}: missing '='"`       |
| the key is empty            | `f"line {n}: empty key"`         |
| the key was already defined | `f"line {n}: duplicate key '{key}'"` |

## Template

```python
def parse_config(lines: list[str]) -> dict[str, str]:
    pass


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
```

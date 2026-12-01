"""Build the files deck — "Write It Down".

Introduces text files: opening with `with`, the three ways to read, writing
and appending, the everyday line-by-line patterns, errors and UTF-8, the
traps, and finally the twenty-one exercises in `files/`.

Every output on these slides was produced by running the code on CPython 3.13
with `files/samples/poem.txt` in the current folder.

Run:  uv run --with python-pptx python slides/files/build_files_deck.py
"""

from pathlib import Path

from _deck import (
    BODY_TOP,
    M,
    NAVY,
    W,
    H,
    WHITE,
    YELLOW,
    RGBColor,
    Inches,
    _box,
    _para,
    _tf,
    bullets,
    code,
    note,
    out,
    prs,
    save,
    section,
    slide,
    table,
)

OUT = Path(__file__).with_name("files.pptx")

SOFT = RGBColor(0xA9, 0xBD, 0xD1)


# ================================================================== TITLE ==
def title_slide():
    s = prs.slides.add_slide(prs.slide_layouts[6])
    _box(s, 0, 0, W, H, fill=NAVY)
    _box(s, 0, H - Inches(0.28), W, Inches(0.28), fill=YELLOW)
    _box(s, M, Inches(1.5), Inches(0.12), Inches(1.5), fill=YELLOW)
    tf = _tf(s, M + Inches(0.4), Inches(1.4), Inches(10.5), Inches(2.0))
    _para(tf, "PYTHON · FILES", 15, YELLOW, bold=True, first=True, space_after=12)
    _para(tf, "Write It Down", 52, WHITE, bold=True, space_after=10)
    _para(tf, "Text files: read them, write them, process them", 22, SOFT)
    tf2 = _tf(s, M + Inches(0.4), Inches(4.3), Inches(11.0), Inches(2.0))
    blue = RGBColor(0x8F, 0xB6, 0xD9)
    _para(
        tf2,
        "When a program ends, every variable is gone.",
        18,
        blue,
        first=True,
        space_after=8,
    )
    _para(
        tf2, "A file stays on the disk — tomorrow, after a reboot, forever.", 18, blue
    )
    tf3 = _tf(s, M + Inches(0.4), Inches(6.2), Inches(10.0), Inches(0.5))
    _para(
        tf3, "python-workbook2026  ·  files", 13, RGBColor(0x6E, 0x8A, 0xA3), first=True
    )


def hook_slide():
    s = slide("Your program forgets everything", kicker="Two minutes", footer=False)
    code(
        s,
        [
            "# run 1",
            'notes = ["buy milk", "call Sara"]',
            "",
            "# run 2 — notes is gone",
            "print(notes)",
        ],
        w=Inches(5.6),
    )
    out(
        s,
        ["NameError: name 'notes' is not defined"],
        y=Inches(3.85),
        w=Inches(5.6),
        size=13,
    )
    tf = _tf(s, M + Inches(6.0), BODY_TOP, Inches(5.9), Inches(0.5))
    _para(tf, "Save it in a file — read it next time.", 19, NAVY, bold=True, first=True)
    code(
        s,
        [
            "# run 1",
            'with open("notes.txt", "w", encoding="utf-8") as f:',
            '    f.write("buy milk\\n")',
            '    f.write("call Sara\\n")',
            "",
            "# run 2",
            'with open("notes.txt", encoding="utf-8") as f:',
            "    print(f.read())",
        ],
        x=M + Inches(6.0),
        y=BODY_TOP + Inches(0.55),
        w=Inches(5.9),
        size=13,
    )
    out(
        s,
        ["buy milk", "call Sara"],
        x=M + Inches(6.0),
        y=Inches(5.0),
        w=Inches(5.9),
        size=13,
    )


def roadmap_slide():
    s = slide("What we cover today", kicker="Roadmap", footer=False)
    table(
        s,
        ["Part", "Topic", "You will be able to"],
        [
            ["1", "*Reading*", "open a file with `with`, read all, by line, as a list"],
            ["2", "*Writing*", 'write, append, and know what `"w"` erases'],
            ["3", "*Processing text*", "count, number lines, clean words, copy"],
            ["4", "*Errors and UTF-8*", "handle a missing file, keep letters intact"],
            ["5", "*Traps*", "newlines, paths, a file read twice"],
            ["6", "*Your tasks*", "know what each exercise practises"],
        ],
        col_w=(0.8, 3.6, 7.0),
        size=16,
    )


# =================================================================== PART 1 ==
def part1():
    section(
        "Reading a file",
        "open, with, and three ways to read",
        ["open() and with", "read()", "for line in f", "readlines()"],
    )

    s = slide("open it with with", kicker="The one shape to remember")
    code(
        s,
        [
            'with open("poem.txt", encoding="utf-8") as f:',
            "    text = f.read()",
            "",
            "print(text)",
        ],
        w=Inches(7.2),
    )
    out(
        s,
        ["Roses are red,", "Violets are blue,", "Python is great,", "And so are you!"],
        x=M + Inches(7.6),
        y=BODY_TOP,
        w=Inches(4.3),
    )
    table(
        s,
        ["Part", "Means"],
        [
            ['`"poem.txt"`', "the path to the file"],
            ['`encoding="utf-8"`', "how letters are stored — always write it"],
            ["`as f`", "`f` is the open file"],
            ["`with`", "closes the file when the block ends — even on error"],
        ],
        y=Inches(3.6),
        w=Inches(7.2),
        col_w=(2.5, 4.7),
        size=14,
    )
    note(
        s,
        "Without `with` you must call `f.close()` yourself — and it is easy to forget. "
        "Always use `with`.",
        Inches(5.8),
        kind="ok",
    )

    s = slide("Three ways to read", kicker="Pick by what you need")
    code(
        s,
        [
            'with open("poem.txt", encoding="utf-8") as f:',
            "    text = f.read()          # one string",
            "print(repr(text[:32]))",
            "",
            'with open("poem.txt", encoding="utf-8") as f:',
            "    lines = f.readlines()    # list of lines",
            "print(lines[:2])",
        ],
        w=Inches(7.6),
        size=14,
    )
    out(
        s,
        [
            "'Roses are red,\\nViolets are blue,'",
            "['Roses are red,\\n', 'Violets are blue,\\n']",
        ],
        y=Inches(4.3),
        w=Inches(7.6),
        size=14,
    )
    table(
        s,
        ["You write", "You get"],
        [
            ["`f.read()`", "the whole file, one str"],
            ["`for line in f:`", "one line at a time"],
            ["`f.readlines()`", "a list of lines"],
            ["`f.read().splitlines()`", "a list, *without* `\\n`"],
        ],
        x=M + Inches(8.0),
        w=Inches(3.9),
        col_w=(2.2, 1.7),
        size=13,
    )

    s = slide("Every line ends with \\n", kicker="for line in f")
    code(
        s,
        [
            'with open("poem.txt", encoding="utf-8") as f:',
            "    for line in f:",
            "        print(repr(line))",
            "        break",
            "",
            'with open("poem.txt", encoding="utf-8") as f:',
            "    for line in f:",
            "        print(line.strip())",
        ],
        w=Inches(7.2),
        size=14,
    )
    out(
        s,
        [
            "'Roses are red,\\n'",
            "Roses are red,",
            "Violets are blue,",
            "Python is great,",
            "And so are you!",
        ],
        x=M + Inches(7.6),
        y=BODY_TOP,
        w=Inches(4.3),
    )
    note(
        s,
        "`line` keeps its `\\n`. Print it as is and `print` adds a second one — "
        "blank lines everywhere. `strip()` removes it.",
        Inches(5.5),
        kind="warn",
    )


# =================================================================== PART 2 ==
def part2():
    section(
        "Writing a file",
        "Modes decide what happens to old content",
        ['"w" and "a"', "write() adds no newline", "File modes"],
    )

    s = slide("write() does not add a newline", kicker="You add it")
    code(
        s,
        [
            'with open("notes.txt", "w", encoding="utf-8") as f:',
            '    f.write("buy milk")',
            '    f.write("call Sara")',
        ],
        w=Inches(7.6),
        size=14,
    )
    out(s, ["buy milkcall Sara"], x=M + Inches(8.0), y=BODY_TOP, w=Inches(3.9))
    code(
        s,
        [
            'with open("notes.txt", "w", encoding="utf-8") as f:',
            '    f.write("buy milk\\n")',
            '    f.write("call Sara\\n")',
            'with open("notes.txt", "a", encoding="utf-8") as f:',
            '    f.write("pay rent\\n")',
        ],
        y=Inches(3.3),
        w=Inches(7.6),
        size=14,
    )
    out(
        s,
        ["buy milk", "call Sara", "pay rent"],
        x=M + Inches(8.0),
        y=Inches(3.3),
        w=Inches(3.9),
    )
    note(
        s,
        '`print` adds `\\n` for you; `write` never does. `writelines(["a", "b"])` '
        "doesn't either — you get `ab`.",
        Inches(5.9),
        kind="warn",
    )

    s = slide("File modes", kicker="The second argument")
    table(
        s,
        ["Mode", "Does", "File missing", "File exists"],
        [
            ['`"r"` (default)', "read", "*FileNotFoundError*", "reads it"],
            ['`"w"`', "write", "creates it", "*erases it first!*"],
            ['`"a"`', "append", "creates it", "adds to the end"],
            ['`"x"`', "create", "creates it", "*FileExistsError*"],
        ],
        col_w=(2.6, 1.8, 3.2, 3.8),
        size=16,
    )
    code(
        s,
        [
            'with open("notes.txt", "w", encoding="utf-8") as f:',
            "    pass",
            'print(repr(open("notes.txt").read()))',
        ],
        y=Inches(4.0),
        w=Inches(7.6),
        size=14,
    )
    out(s, ["''"], x=M + Inches(8.0), y=Inches(4.0), w=Inches(3.9))
    note(
        s,
        'Opening with `"w"` empties the file *immediately* — even if you write '
        'nothing. Want to keep the old lines? Use `"a"`.',
        Inches(5.9),
        kind="warn",
    )


# =================================================================== PART 3 ==
def part3():
    section(
        "Processing text",
        "Read → change → write",
        ["Line numbers", "Counting words", "Two files at once"],
    )

    s = slide("Line numbers with enumerate", kicker="Pattern 1")
    code(
        s,
        [
            'with open("poem.txt", encoding="utf-8") as f:',
            "    for n, line in enumerate(f, start=1):",
            '        if "are" in line:',
            "            print(n, line.strip())",
        ],
        w=Inches(7.6),
        size=14,
    )
    out(
        s,
        ["1 Roses are red,", "2 Violets are blue,", "4 And so are you!"],
        x=M + Inches(8.0),
        y=BODY_TOP,
        w=Inches(3.9),
    )
    note(
        s,
        "People count lines from 1, Python from 0. `start=1` fixes that — you'll "
        "need it in *search_lines*, *find_repeated_words*, *find_missing_comments*.",
        Inches(4.3),
        kind="tip",
    )

    s = slide("Counting words", kicker="Pattern 2 — files + dicts")
    code(
        s,
        [
            "counts = {}",
            'with open("poem.txt", encoding="utf-8") as f:',
            "    for line in f:",
            "        for word in line.split():",
            '            word = word.strip(".,!?").lower()',
            "            counts[word] = counts.get(word, 0) + 1",
            "",
            'print(counts["are"], len(counts))',
        ],
        w=Inches(7.8),
        size=14,
    )
    out(s, ["3 11"], x=M + Inches(8.2), y=BODY_TOP, w=Inches(3.7))
    bullets(
        s,
        [
            "`split()` with no argument splits on any run of spaces",
            '`strip(".,!?")` takes punctuation off the ends',
            "`lower()` so “Are” and “are” are one word",
        ],
        x=M + Inches(8.2),
        y=Inches(3.0),
        w=Inches(3.7),
        size=15,
    )

    s = slide("Read one file, write another", kicker="Pattern 3")
    code(
        s,
        [
            'with open("poem.txt", encoding="utf-8") as src, \\',
            '     open("upper.txt", "w", encoding="utf-8") as dst:',
            "    for line in src:",
            "        dst.write(line.upper())",
        ],
        w=Inches(7.8),
        size=14,
    )
    out(
        s,
        ["ROSES ARE RED,", "..."],
        x=M + Inches(8.2),
        y=BODY_TOP,
        w=Inches(3.7),
        label="upper.txt",
    )
    note(
        s,
        "`line` already ends with `\\n`, so `write(line...)` keeps the lines apart. "
        "This is the shape of *remove_blank_lines*, *remove_comments*, *redact_text*.",
        Inches(4.3),
        kind="tip",
    )


# =================================================================== PART 4 ==
def part4():
    section(
        "Errors and UTF-8",
        "Files go missing; letters get mangled",
        ["FileNotFoundError", "Paths", 'Why encoding="utf-8"'],
    )

    s = slide("The file isn't there", kicker="try / except again")
    code(
        s,
        [
            "try:",
            '    with open("nope.txt", encoding="utf-8") as f:',
            "        print(f.read())",
            "except FileNotFoundError as e:",
            '    print("No file:", e.filename)',
        ],
        w=Inches(7.6),
        size=14,
    )
    out(s, ["No file: nope.txt"], x=M + Inches(8.0), y=BODY_TOP, w=Inches(3.9))
    table(
        s,
        ["Error", "When"],
        [
            ["*FileNotFoundError*", "reading a file that isn't there"],
            ["*FileExistsError*", 'mode `"x"` and the file already exists'],
            ["*IsADirectoryError*", "you gave a folder, not a file"],
            ["*PermissionError*", "you may not read / write it"],
        ],
        y=Inches(4.0),
        col_w=(3.4, 8.0),
        size=15,
    )

    s = slide("Paths start where you run", kicker="Relative paths")
    code(
        s,
        [
            "# you are in python-workbook2026/",
            "uv run files/head/head.py",
            "",
            '#   open("poem.txt")                ✗ not here',
            '#   open("files/samples/poem.txt")  ✓',
        ],
        w=Inches(9.0),
        size=15,
    )
    bullets(
        s,
        [
            "A relative path is looked up from the *current folder* of the terminal — "
            "not from the folder of the `.py` file",
            "In the tasks you get the path as an argument — just pass it to `open()`",
            "The tests make their own temporary files, so the paths there always work",
        ],
        y=Inches(4.0),
        size=17,
    )

    s = slide('Why encoding="utf-8"?', kicker="Letters are bytes")
    code(
        s,
        [
            'with open("hello.txt", "w", encoding="utf-8") as f:',
            '    f.write("Салом, дунё!")',
            "",
            'data = open("hello.txt", "rb").read()   # raw bytes',
            'print(len("Салом, дунё!"), len(data))',
            'print(data.decode("cp1251"))           # wrong encoding',
        ],
        w=Inches(8.4),
        size=14,
    )
    out(
        s,
        ["12 21", "РЎР°Р»РѕРј, РґСѓРЅС‘!"],
        x=M + Inches(8.8),
        y=BODY_TOP,
        w=Inches(3.1),
        size=13,
    )
    note(
        s,
        "Cyrillic letters take 2 bytes in UTF-8. Read them with the wrong encoding "
        "and you get garbage. Windows may not use UTF-8 by default — so *always* "
        'write `encoding="utf-8"`.',
        Inches(4.6),
        kind="warn",
    )


# =================================================================== PART 5 ==
def part5():
    section(
        "Traps",
        "Small mistakes, confusing results",
        ["A file is read once", "Using f after with", "The trap list"],
    )

    s = slide("A file can be read only once", kicker="Trap")
    code(
        s,
        [
            'with open("poem.txt", encoding="utf-8") as f:',
            "    first = f.read()",
            "    second = f.read()",
            "print(len(first), repr(second))",
        ],
        w=Inches(7.6),
        size=14,
    )
    out(s, ["66 ''"], x=M + Inches(8.0), y=BODY_TOP, w=Inches(3.9))
    code(
        s,
        [
            'with open("poem.txt", encoding="utf-8") as f:',
            "    pass",
            "print(f.closed)",
            "f.read()",
        ],
        y=Inches(3.6),
        w=Inches(7.6),
        size=14,
    )
    out(
        s,
        ["True", "ValueError: I/O operation", "  on closed file."],
        x=M + Inches(8.0),
        y=Inches(3.6),
        w=Inches(3.9),
    )
    note(
        s,
        "The file remembers where it stopped. Need the text twice? Read it *once* into "
        "a variable. And use `f` only *inside* the `with` block.",
        Inches(5.8),
        kind="warn",
    )

    s = slide("The trap list", kicker="Check these first when something is off")
    table(
        s,
        ["Symptom", "Cause", "Fix"],
        [
            [
                "blank line after every line",
                "`line` already has `\\n`",
                "`line.strip()`",
            ],
            ["everything on one line", "`write` adds no `\\n`", 'write `"...\\n"`'],
            ["old content gone", 'opened with `"w"`', 'use `"a"` to add'],
            [
                "second read is empty",
                "file already read to the end",
                "save `f.read()` in a variable",
            ],
            [
                "FileNotFoundError",
                "path relative to the wrong folder",
                "check where you run from",
            ],
            ["РЎР°Р»РѕРј…", "wrong encoding", '`encoding="utf-8"`'],
        ],
        col_w=(3.6, 4.0, 3.8),
        size=14,
    )


# =================================================================== PART 6 ==
def part6():
    section(
        "Your tasks",
        "Twenty-one exercises in files/",
        ["Reading and writing", "Text processing", "Several files", "How to check"],
    )

    s = slide("Reading and writing", kicker="files/ — start here")
    table(
        s,
        ["Exercise", "What it practises"],
        [
            ["`read_file_content`", "`f.read()` — return the whole text"],
            ["`count_lines`", "count lines in a loop"],
            ["`write_lines`", '`"w"` and adding `\\n` yourself'],
            ["`append_line`", '`"a"` — add to the end'],
            ["`head`", "print the first n lines, stop early"],
            ["`tail`", "print the last n lines"],
            ["`count_words`", "`split()` every line, add up"],
            ["`find_longest_word`", "the longest word in the file"],
        ],
        col_w=(3.6, 7.8),
        size=14,
    )

    s = slide("Text processing", kicker="files/ — then these")
    table(
        s,
        ["Exercise", "What it practises"],
        [
            ["`word_frequency`", "clean words + the counting dict"],
            ["`letter_frequency`", "count letters only, lowercase"],
            ["`search_lines`", "`enumerate(f, start=1)` → `[n, line]`"],
            ["`remove_blank_lines`", "read one file, write another, count skipped"],
            ["`merge_files`", "many inputs, one output"],
            ["`remove_comments`", "skip lines that start with `#`"],
            ["`find_repeated_words`", "“the the” — also across line ends"],
            ["`six_vowel_words`", "vowels a e i o u y in that order"],
        ],
        col_w=(3.6, 7.8),
        size=14,
    )

    s = slide("Several files and data", kicker="files/ — hard")
    table(
        s,
        ["Exercise", "What it practises"],
        [
            ["`spell_checker`", "a dictionary file → a set, then check every word"],
            ["`redact_text`", "sensitive words → `****`, keep punctuation"],
            ["`find_missing_comments`", "`def` lines with no `#` line above"],
            ["`element_lookup`", "load a data file into dicts, look up three ways"],
        ],
        col_w=(3.6, 7.8),
        size=14,
    )
    note(
        s,
        "Read `files/_docs/file_basics.md` first, then `utf8_encoding.md`. "
        "Sample files to play with are in `files/samples/`.",
        Inches(4.1),
        kind="tip",
    )

    s = slide("Checking your work", kicker="Same as always")
    code(
        s,
        [
            "uv run pytest files/head/      # one exercise",
            "uv run pytest files/           # the whole topic",
        ],
        w=Inches(9.0),
    )
    bullets(
        s,
        [
            "Create `files/head/head.py` next to the statement — name matches the folder",
            "The tests create their own temporary files and pass you the path",
            "`head` and `tail` *print*; most others *return* — read the statement",
            "*skipped* means the file is missing — skipped is not passed",
        ],
        y=Inches(3.2),
        size=18,
    )


# ================================================================= CLOSING ==
def closing():
    s = prs.slides.add_slide(prs.slide_layouts[6])
    _box(s, 0, 0, W, H, fill=NAVY)
    _box(s, 0, H - Inches(0.28), W, Inches(0.28), fill=YELLOW)
    tf = _tf(s, Inches(1.3), Inches(1.2), Inches(10.7), Inches(4.2))
    _para(tf, "Working with a file…", 42, WHITE, bold=True, first=True, space_after=22)
    soft = RGBColor(0xC3, 0xD3, 0xE1)
    for line in [
        '…open it with with, and always say encoding="utf-8".',
        "…go line by line and strip() each line.",
        '…write the \\n yourself, and never "w" a file you want to keep.',
    ]:
        _para(tf, line, 22, soft, space_after=14)
    tf2 = _tf(s, Inches(1.3), Inches(5.4), Inches(10.7), Inches(1.0))
    _para(
        tf2,
        "A file is just a long string that outlives your program.",
        20,
        YELLOW,
        bold=True,
        first=True,
    )


# ==================================================================== main ==
title_slide()
hook_slide()
roadmap_slide()
part1()
part2()
part3()
part4()
part5()
part6()
closing()

print(f"{save(OUT)} slides -> {OUT}")

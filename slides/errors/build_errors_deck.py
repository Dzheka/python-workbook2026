"""Build the errors deck — "When Things Go Wrong".

Introduces exceptions: how to read a traceback, catching with try/except,
the else and finally clauses, raising your own errors (and your own exception
class), the good habits and the traps, and finally the twelve exercises in
`errors/`.

Every output on these slides was produced by running the code on CPython 3.13.
Tracebacks are shortened to the lines a student needs to read; the file path
is replaced by `prices.py`.

Run:  uv run --with python-pptx python slides/errors/build_errors_deck.py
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

OUT = Path(__file__).with_name("errors.pptx")

SOFT = RGBColor(0xA9, 0xBD, 0xD1)


def _i(v):
    return Inches(v)


# ================================================================== TITLE ==
def title_slide():
    s = prs.slides.add_slide(prs.slide_layouts[6])
    _box(s, 0, 0, W, H, fill=NAVY)
    _box(s, 0, H - Inches(0.28), W, Inches(0.28), fill=YELLOW)
    _box(s, M, Inches(1.5), Inches(0.12), Inches(1.5), fill=YELLOW)
    tf = _tf(s, M + Inches(0.4), Inches(1.4), Inches(10.5), Inches(2.0))
    _para(tf, "PYTHON · ERRORS", 15, YELLOW, bold=True, first=True, space_after=12)
    _para(tf, "When Things Go Wrong", 52, WHITE, bold=True, space_after=10)
    _para(tf, "Exceptions: read them, catch them, raise them", 22, SOFT)
    tf2 = _tf(s, M + Inches(0.4), Inches(4.3), Inches(11.0), Inches(2.0))
    blue = RGBColor(0x8F, 0xB6, 0xD9)
    _para(
        tf2,
        "Users type letters where you wanted numbers. Files go missing.",
        18,
        blue,
        first=True,
        space_after=8,
    )
    _para(tf2, "A good program expects it — and doesn't crash.", 18, blue)
    tf3 = _tf(s, M + Inches(0.4), Inches(6.2), Inches(10.0), Inches(0.5))
    _para(
        tf3,
        "python-workbook2026  ·  errors",
        13,
        RGBColor(0x6E, 0x8A, 0xA3),
        first=True,
    )


def hook_slide():
    s = slide("Type “abc” and the program dies", kicker="Two minutes", footer=False)
    code(
        s,
        [
            'age = int(input("Age: "))',
            'print("Next year:", age + 1)',
        ],
        w=Inches(6.0),
    )
    out(
        s,
        [
            "Age: abc",
            "Traceback (most recent call last):",
            '  File "age.py", line 1, in <module>',
            '    age = int(input("Age: "))',
            "ValueError: invalid literal for",
            "  int() with base 10: 'abc'",
        ],
        y=Inches(3.0),
        w=Inches(6.0),
        size=13,
    )
    tf = _tf(s, M + Inches(6.5), BODY_TOP, Inches(5.4), Inches(0.5))
    _para(tf, "With try/except: ask again instead.", 19, NAVY, bold=True, first=True)
    code(
        s,
        [
            "while True:",
            "    try:",
            '        age = int(input("Age: "))',
            "        break",
            "    except ValueError:",
            '        print("Please type a number")',
            'print("Next year:", age + 1)',
        ],
        x=M + Inches(6.5),
        y=BODY_TOP + Inches(0.55),
        w=Inches(5.4),
        size=13,
    )
    out(
        s,
        ["Age: abc", "Please type a number", "Age: 17", "Next year: 18"],
        x=M + Inches(6.5),
        y=Inches(4.75),
        w=Inches(5.4),
        size=13,
    )


def roadmap_slide():
    s = slide("What we cover today", kicker="Roadmap", footer=False)
    table(
        s,
        ["Part", "Topic", "You will be able to"],
        [
            ["1", "*Reading an error*", "find the line, the type and the message"],
            ["2", "*Catching*", "try/except, several excepts, `as e`"],
            ["3", "*else and finally*", "know which block runs when"],
            ["4", "*Raising*", "raise your own errors, even your own class"],
            ["5", "*Habits and traps*", "be specific, never hide an error"],
            ["6", "*Your tasks*", "know what each exercise practises"],
        ],
        col_w=(0.8, 3.6, 7.0),
        size=16,
    )


# =================================================================== PART 1 ==
def part1():
    section(
        "Reading an error",
        "A traceback is a message, not a punishment",
        ["Anatomy of a traceback", "The usual suspects"],
    )

    s = slide("Read a traceback from the bottom", kicker="Anatomy")
    code(
        s,
        [
            'prices = {"tea": 5, "bread": 3}',
            'total = prices["tea"] + prices["milk"]',
            "print(total)",
        ],
        w=Inches(7.4),
    )
    out(
        s,
        [
            "Traceback (most recent call last):",
            '  File "prices.py", line 2, in <module>',
            '    total = prices["tea"] + prices["milk"]',
            "                            ~~~~~~^^^^^^^^",
            "KeyError: 'milk'",
        ],
        y=Inches(3.15),
        w=Inches(7.4),
        size=14,
    )
    table(
        s,
        ["Look at", "It tells you"],
        [
            ["*last line*", "the error *type* and its *message*"],
            ["`line 2`", "where it happened"],
            ["`^^^^`", "which part of the line"],
        ],
        x=M + Inches(7.8),
        w=Inches(4.1),
        col_w=(1.5, 2.6),
        size=14,
    )
    note(
        s,
        "An exception is Python saying *“I can't do this”*. Unhandled, it stops the "
        "program and prints this report.",
        Inches(6.0),
        kind="tip",
    )

    s = slide("The errors you will meet most", kicker="The usual suspects")
    table(
        s,
        ["Code", "Raises", "Message"],
        [
            ["`1 / 0`", "*ZeroDivisionError*", "division by zero"],
            ['`int("abc")`', "*ValueError*", "invalid literal for int() … 'abc'"],
            ["`[1, 2][5]`", "*IndexError*", "list index out of range"],
            ['`{"a": 1}["b"]`', "*KeyError*", "'b'"],
            [
                '`"age: " + 18`',
                "*TypeError*",
                'can only concatenate str (not "int") to str',
            ],
            [
                '`"hi".push()`',
                "*AttributeError*",
                "'str' object has no attribute 'push'",
            ],
            ["`print(score)`", "*NameError*", "name 'score' is not defined"],
            ['`open("nope.txt")`', "*FileNotFoundError*", "No such file or directory"],
        ],
        col_w=(3.0, 2.9, 5.5),
        size=14,
    )
    note(
        s,
        '*ValueError* = right type, wrong value (`"abc"` is a str, just not a '
        "number). *TypeError* = wrong type altogether.",
        Inches(5.6),
        kind="ok",
    )


# =================================================================== PART 2 ==
def part2():
    section(
        "Catching errors",
        "try the risky line, plan for the failure",
        ["try / except", "Several excepts", "as e", "Catching in a loop"],
    )

    s = slide("try / except", kicker="The basic shape")
    code(
        s,
        [
            "def safe_divide(a, b):",
            "    try:",
            "        return a / b",
            "    except ZeroDivisionError:",
            "        return None",
            "",
            "print(safe_divide(10, 2))",
            "print(safe_divide(7, 0))",
        ],
        w=Inches(7.0),
    )
    out(s, ["5.0", "None"], x=M + Inches(7.4), y=BODY_TOP, w=Inches(4.5))
    bullets(
        s,
        [
            "Python runs the `try` block",
            "If it raises *that* error → jump to `except`",
            "No error → `except` is skipped",
        ],
        x=M + Inches(7.4),
        y=Inches(3.3),
        w=Inches(4.6),
        size=16,
    )
    note(
        s,
        "Only the error you name is caught. Any other error still crashes the "
        "program — and that's what you want.",
        Inches(5.9),
        kind="ok",
    )

    s = slide("One try, several excepts", kicker="Different errors, different answers")
    code(
        s,
        [
            "def ask():",
            "    try:",
            '        x = int(input("Number: "))',
            "        print(100 / x)",
            "    except ValueError:",
            '        print("That is not a number")',
            "    except ZeroDivisionError:",
            '        print("Zero? Try again")',
            "",
            "for _ in range(3):",
            "    ask()",
        ],
        w=Inches(7.0),
        size=13,
    )
    out(
        s,
        [
            "Number: ten",
            "That is not a number",
            "Number: 0",
            "Zero? Try again",
            "Number: 4",
            "25.0",
        ],
        x=M + Inches(7.4),
        y=BODY_TOP,
        w=Inches(4.5),
    )
    code(
        s,
        ["except (ValueError, ZeroDivisionError):", '    print("Bad input")'],
        x=M + Inches(7.4),
        y=Inches(4.75),
        w=Inches(4.5),
        size=12,
        caption="Same answer for both? Put them in a tuple.",
    )

    s = slide("as e: look inside the error", kicker="The error is an object")
    code(
        s,
        [
            "try:",
            '    int("12a")',
            "except ValueError as e:",
            "    print(type(e).__name__)",
            "    print(e)",
        ],
        w=Inches(6.6),
    )
    out(
        s,
        ["ValueError", "invalid literal for int() with base 10: '12a'"],
        y=Inches(3.85),
        w=Inches(6.6),
    )
    table(
        s,
        ["You write", "You get"],
        [
            ["`e`", "the error object"],
            ["`print(e)` / `str(e)`", "its message"],
            ["`type(e).__name__`", "its name as a string"],
        ],
        x=M + Inches(7.0),
        w=Inches(4.9),
        col_w=(2.6, 2.3),
        size=14,
    )
    note(
        s,
        "`except Exception as e:` catches almost any error — use it when you really "
        "want “anything”, like the task *error_name*.",
        Inches(5.6),
        kind="tip",
    )

    s = slide("Catch inside the loop", kicker="One bad item must not stop the rest")
    code(
        s,
        [
            'items = ["1", "x", "3", "4.5"]',
            "numbers, bad = [], []",
            "for s in items:",
            "    try:",
            "        numbers.append(int(s))",
            "    except ValueError:",
            "        bad.append(s)",
            "print(numbers, bad)",
        ],
        w=Inches(7.0),
    )
    out(s, ["[1, 3] ['x', '4.5']"], x=M + Inches(7.4), y=BODY_TOP, w=Inches(4.5))
    note(
        s,
        "Put `try` *around the whole loop* and the first bad item ends everything. "
        "Put it *inside* and the loop carries on.",
        Inches(5.6),
        kind="warn",
    )


# =================================================================== PART 3 ==
def part3():
    section(
        "else and finally",
        "Two optional blocks after except",
        ["else: only on success", "finally: always"],
    )

    s = slide("The full shape", kicker="try / except / else / finally")
    code(
        s,
        [
            "def check(x):",
            "    try:",
            "        r = 10 / x",
            "    except ZeroDivisionError:",
            '        print("except")',
            "    else:",
            '        print("else", r)',
            "    finally:",
            '        print("finally")',
            "",
            "check(2)",
            "check(0)",
        ],
        w=Inches(6.2),
        size=14,
    )
    out(
        s,
        ["else 5.0", "finally", "except", "finally"],
        x=M + Inches(6.6),
        y=BODY_TOP,
        w=Inches(5.3),
    )
    table(
        s,
        ["Block", "Runs when"],
        [
            ["`except`", "an error happened"],
            ["`else`", "*no* error happened"],
            ["`finally`", "*always* — error or not"],
        ],
        x=M + Inches(6.6),
        y=Inches(4.2),
        w=Inches(5.3),
        col_w=(1.6, 3.7),
        size=15,
    )

    s = slide("Why bother with else and finally?", kicker="Keep try small")
    bullets(
        s,
        [
            "*else* — code that should run only if `try` worked, but whose own errors "
            "you do *not* want caught",
            "*finally* — clean-up that must happen no matter what: closing a file, "
            "printing “done”, releasing a lock",
            "Keep the `try` block to the *one risky line* — then you know exactly "
            "which line the `except` is about",
        ],
        size=18,
    )
    note(
        s,
        "For files you'll mostly use `with open(...)` — it closes the file for you, "
        "like a built-in finally. More on that next topic.",
        Inches(5.2),
        kind="tip",
    )


# =================================================================== PART 4 ==
def part4():
    section(
        "Raising errors",
        "Your function can say “no” too",
        ["raise", "Messages that help", "Your own exception class", "Re-raising"],
    )

    s = slide("raise: refuse bad input", kicker="Fail fast")
    code(
        s,
        [
            "def validate_age(age):",
            "    if not isinstance(age, int):",
            '        raise TypeError("age must be an integer")',
            "    if age < 0:",
            '        raise ValueError("age cannot be negative")',
            "    return age",
            "",
            "try:",
            "    validate_age(-1)",
            "except ValueError as e:",
            '    print("Error:", e)',
        ],
        w=Inches(7.6),
        size=14,
    )
    out(
        s,
        ["Error: age cannot be negative"],
        x=M + Inches(8.0),
        y=BODY_TOP,
        w=Inches(3.9),
    )
    bullets(
        s,
        [
            "`raise` stops the function at once",
            "The *caller* decides what to do",
            "Pick the type that fits: wrong type → *TypeError*, bad value → *ValueError*",
        ],
        x=M + Inches(8.0),
        y=Inches(3.0),
        w=Inches(3.9),
        size=15,
    )

    s = slide("Return None, or raise?", kicker="Two ways to say “failed”")
    table(
        s,
        ["", "Return a special value", "Raise an error"],
        [
            ["Looks like", "`return None`", '`raise ValueError("...")`'],
            [
                "Caller can forget to check?",
                "*yes* — None slips through",
                "no — it crashes loudly",
            ],
            ["Says *why*?", "no", "yes, in the message"],
            ["Good for", "“not found” is normal", "the input is simply wrong"],
            [
                "In your tasks",
                "`safe_divide`, `to_int`",
                "`validate_age`, `parse_date`",
            ],
        ],
        col_w=(3.0, 4.2, 4.2),
        size=15,
    )
    note(
        s,
        "The statement always tells you which one to do — and the *exact* message. "
        "The tests compare messages letter by letter.",
        Inches(4.6),
        kind="warn",
    )

    s = slide("Your own exception class", kicker="Two lines")
    code(
        s,
        [
            "class InsufficientFundsError(Exception):",
            "    pass",
            "",
            "def withdraw(balance, amount):",
            "    if amount > balance:",
            "        raise InsufficientFundsError(",
            '            f"need {amount - balance} more")',
            "    return balance - amount",
            "",
            "try:",
            "    withdraw(100, 130)",
            "except InsufficientFundsError as e:",
            '    print("Sorry:", e)',
        ],
        w=Inches(7.6),
        size=13,
    )
    out(s, ["Sorry: need 30 more"], x=M + Inches(8.0), y=BODY_TOP, w=Inches(3.9))
    bullets(
        s,
        [
            "`(Exception)` makes it an error type",
            "`pass` — it needs nothing else",
            "A clear name says what went wrong *before* you read the message",
        ],
        x=M + Inches(8.0),
        y=Inches(3.0),
        w=Inches(3.9),
        size=15,
    )

    s = slide("Catch one error, raise a better one", kicker="Re-raising")
    code(
        s,
        [
            "def parse_day(text):",
            "    try:",
            "        day = int(text)",
            "    except ValueError:",
            '        raise ValueError("bad format")',
            "    return day",
        ],
        w=Inches(6.6),
    )
    code(
        s,
        [
            "try:",
            "    risky()",
            "except Exception:",
            '    print("logging it...")',
            "    raise          # same error again",
        ],
        x=M + Inches(7.0),
        w=Inches(4.9),
    )
    note(
        s,
        "Left: swap Python's long message for your own short one (*parse_date*). "
        "Right: a bare `raise` passes the *same* error on (*retry*).",
        Inches(4.6),
        kind="tip",
    )


# =================================================================== PART 5 ==
def part5():
    section(
        "Habits and traps",
        "Catch what you can handle — nothing more",
        ["Ask first or try first", "Never hide an error", "Too much in try"],
    )

    s = slide("Look before you leap, or just try?", kicker="LBYL vs EAFP")
    code(
        s,
        [
            "# look before you leap",
            "if b != 0:",
            "    print(a / b)",
            "else:",
            '    print("no")',
        ],
        w=Inches(5.6),
    )
    code(
        s,
        [
            "# easier to ask forgiveness",
            "try:",
            "    print(a / b)",
            "except ZeroDivisionError:",
            '    print("no")',
        ],
        x=M + Inches(6.0),
        w=Inches(5.9),
    )
    note(
        s,
        'Both are fine. *try* wins when checking is hard — is `"-12"` a valid int? '
        "`isdigit()` says no, `int()` says yes. Just call `int()` and catch.",
        Inches(4.4),
        kind="ok",
    )

    s = slide("Never hide an error", kicker="Trap")
    code(
        s,
        [
            "# ❌ swallows every error, even typos",
            "try:",
            "    total = sum(prces)",
            "except:",
            "    pass",
        ],
        w=Inches(5.6),
    )
    code(
        s,
        [
            "# ✅ name it and handle it",
            "try:",
            "    value = int(text)",
            "except ValueError:",
            '    print("Please type a number")',
        ],
        x=M + Inches(6.0),
        w=Inches(5.9),
    )
    note(
        s,
        "`prces` is a typo → *NameError* → silently ignored. A bare `except:` hides "
        "your own bugs — and even Ctrl+C. Always name the error.",
        Inches(4.4),
        kind="warn",
    )

    s = slide("Too much inside try", kicker="Trap")
    code(
        s,
        [
            "try:",
            "    n = int(text)",
            "    result = 100 / n",
            "    report = make_report(result)",
            "    save(report)",
            "except ValueError:",
            '    print("Not a number")',
        ],
        w=Inches(6.6),
    )
    bullets(
        s,
        [
            "A ValueError inside `make_report` also prints “Not a number” — wrong",
            "Wrap *only* the line that can fail",
            "Move the rest after the `try`, or into `else`",
        ],
        x=M + Inches(7.0),
        w=Inches(4.9),
        size=16,
    )
    table(
        s,
        ["Do", "Don't"],
        [
            ["name the error you expect", "bare `except:` or `except: pass`"],
            ["keep `try` to one risky line", "wrap the whole function"],
            [
                "write messages that say what to fix",
                "`raise ValueError()` with no text",
            ],
        ],
        y=Inches(4.9),
        col_w=(5.7, 5.7),
        size=14,
    )


# =================================================================== PART 6 ==
def part6():
    section(
        "Your tasks",
        "Twelve exercises in errors/",
        ["Catching", "Raising", "Putting it together", "How to check"],
    )

    s = slide("Catching and raising", kicker="errors/ — start here")
    table(
        s,
        ["Exercise", "Level", "What it practises"],
        [
            ["`safe_divide`", "start here", "one try/except: ZeroDivisionError → None"],
            ["`to_int`", "start here", "ValueError → a default value"],
            ["`safe_index`", "start here", "IndexError → a default value"],
            ["`convert_all`", "easy", "catch *inside* a loop, keep two lists"],
            ["`error_name`", "easy", "`except Exception as e` + `type(e).__name__`"],
            [
                "`validate_age`",
                "easy",
                "raise TypeError / ValueError with exact messages",
            ],
            ["`check_password`", "medium", "four rules, raise on the first that fails"],
        ],
        col_w=(3.2, 1.8, 6.4),
        size=14,
    )

    s = slide("Putting it together", kicker="errors/ — then these")
    table(
        s,
        ["Exercise", "Level", "What it practises"],
        [
            ["`withdraw`", "medium", "your own class `InsufficientFundsError`"],
            ["`calculator`", "medium", "never raise — turn each error into a message"],
            [
                "`parse_date`",
                "medium",
                "catch int()'s error, raise your own; leap years",
            ],
            ["`parse_config`", "hard", "line numbers in messages, skip comments"],
            ["`retry`", "hard", "call again on failure, re-raise the last error"],
        ],
        col_w=(3.2, 1.8, 6.4),
        size=14,
    )
    note(
        s,
        "Read `errors/_docs/error_basics.md` first — everything in this deck in one page.",
        Inches(4.4),
        kind="tip",
    )

    s = slide("Checking your work", kicker="Same as always")
    code(
        s,
        [
            "uv run pytest errors/safe_divide/    # one exercise",
            "uv run pytest errors/                # the whole topic",
        ],
        w=Inches(9.0),
    )
    bullets(
        s,
        [
            "Create `errors/safe_divide/safe_divide.py` next to the statement — name "
            "matches the folder",
            "Error messages must match the statement *exactly* — copy them",
            "*skipped* means the file is missing — skipped is not passed",
            "Push to your fork; the grader runs on your pull request",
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
    _para(
        tf,
        "When something goes wrong…",
        42,
        WHITE,
        bold=True,
        first=True,
        space_after=22,
    )
    soft = RGBColor(0xC3, 0xD3, 0xE1)
    for line in [
        "…read the traceback from the bottom: type, message, line.",
        "…catch only the error you can actually handle.",
        "…raise a clear error when the input is wrong.",
    ]:
        _para(tf, line, 22, soft, space_after=14)
    tf2 = _tf(s, Inches(1.3), Inches(5.4), Inches(10.7), Inches(1.0))
    _para(
        tf2,
        "An error message is the program telling you what to fix.",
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

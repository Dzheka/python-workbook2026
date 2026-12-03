"""Build the recursions deck — "Call Yourself".

Introduces recursion: a function that calls itself, the base case and the
smaller step, what happens on the call stack, the shapes recursion takes on
numbers, strings, nested lists and halves, branching calls and memoization,
the traps, and finally the sixteen exercises in `recursions/`.

Every output on these slides was produced by running the code on CPython 3.13.

Run:  uv run --with python-pptx python slides/recursions/build_recursions_deck.py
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

OUT = Path(__file__).with_name("recursions.pptx")

SOFT = RGBColor(0xA9, 0xBD, 0xD1)


# ================================================================== TITLE ==
def title_slide():
    s = prs.slides.add_slide(prs.slide_layouts[6])
    _box(s, 0, 0, W, H, fill=NAVY)
    _box(s, 0, H - Inches(0.28), W, Inches(0.28), fill=YELLOW)
    _box(s, M, Inches(1.5), Inches(0.12), Inches(1.5), fill=YELLOW)
    tf = _tf(s, M + Inches(0.4), Inches(1.4), Inches(10.5), Inches(2.0))
    _para(tf, "PYTHON · RECURSION", 15, YELLOW, bold=True, first=True, space_after=12)
    _para(tf, "Call Yourself", 52, WHITE, bold=True, space_after=10)
    _para(tf, "Solve a problem with a smaller copy of the same problem", 22, SOFT)
    tf2 = _tf(s, M + Inches(0.4), Inches(4.3), Inches(11.0), Inches(2.0))
    blue = RGBColor(0x8F, 0xB6, 0xD9)
    _para(
        tf2,
        "Open a nesting doll — inside is a smaller doll. Open it — a smaller one…",
        18,
        blue,
        first=True,
        space_after=8,
    )
    _para(tf2, "…until the last doll that doesn't open. That's recursion.", 18, blue)
    tf3 = _tf(s, M + Inches(0.4), Inches(6.2), Inches(10.0), Inches(0.5))
    _para(
        tf3,
        "python-workbook2026  ·  recursions",
        13,
        RGBColor(0x6E, 0x8A, 0xA3),
        first=True,
    )


def hook_slide():
    s = slide("A countdown, two ways", kicker="Two minutes", footer=False)
    code(
        s,
        [
            "def countdown(n):",
            "    while n > 0:",
            "        print(n)",
            "        n -= 1",
            '    print("Go!")',
        ],
        w=Inches(5.6),
        caption="With a loop — you know this.",
    )
    code(
        s,
        [
            "def countdown(n):",
            "    if n == 0:",
            '        print("Go!")',
            "        return",
            "    print(n)",
            "    countdown(n - 1)   # call myself",
        ],
        x=M + Inches(6.0),
        w=Inches(5.9),
        caption="With recursion — the function calls itself.",
    )
    out(s, ["3", "2", "1", "Go!"], y=Inches(4.4), w=Inches(5.6), label="countdown(3)")
    bullets(
        s,
        [
            "“To count down from 3: say 3, then *count down from 2*.”",
            "The same job, one step smaller — until there is nothing left",
        ],
        x=M + Inches(6.0),
        y=Inches(4.75),
        w=Inches(5.9),
        size=16,
    )


def roadmap_slide():
    s = slide("What we cover today", kicker="Roadmap", footer=False)
    table(
        s,
        ["Part", "Topic", "You will be able to"],
        [
            ["1", "*What recursion is*", "trace a call that calls itself"],
            ["2", "*Base case*", "always stop, and avoid RecursionError"],
            ["3", "*Four shapes*", "numbers, strings, nested lists, halves"],
            ["4", "*Branching and memo*", "see why fib is slow, and fix it"],
            ["5", "*Traps*", "a missing return, a shared default, loops vs recursion"],
            ["6", "*Your tasks*", "know what each exercise practises"],
        ],
        col_w=(0.8, 3.6, 7.0),
        size=16,
    )


# =================================================================== PART 1 ==
def part1():
    section(
        "What recursion is",
        "A function that calls itself",
        ["Two parts of every recursion", "Tracing factorial", "The call stack"],
    )

    s = slide("Every recursion has two parts", kicker="The recipe")
    code(
        s,
        [
            "def factorial(n):",
            "    if n <= 1:                    # 1. base case",
            "        return 1",
            "    return n * factorial(n - 1)   # 2. smaller step",
        ],
        w=Inches(8.4),
    )
    table(
        s,
        ["Part", "Question to ask", "In factorial"],
        [
            ["*Base case*", "When is the answer obvious?", "`n <= 1` → `1`"],
            ["*Smaller step*", "How does a smaller answer help?", "`n! = n × (n-1)!`"],
        ],
        y=Inches(3.6),
        col_w=(2.6, 4.8, 4.0),
        size=16,
    )
    note(
        s,
        "Trust the smaller call. Don't follow it in your head all the way down — "
        "assume `factorial(n - 1)` is right, and only build *this* step.",
        Inches(5.3),
        kind="ok",
    )

    s = slide("Tracing factorial(4)", kicker="Down, then back up")
    code(
        s,
        [
            "def factorial(n, depth=0):",
            '    pad = "  " * depth',
            '    print(f"{pad}factorial({n})")',
            "    if n <= 1:",
            '        print(f"{pad}-> 1")',
            "        return 1",
            "    result = n * factorial(n - 1, depth + 1)",
            '    print(f"{pad}-> {result}")',
            "    return result",
            "",
            "factorial(4)",
        ],
        w=Inches(7.4),
        size=14,
    )
    out(
        s,
        [
            "factorial(4)",
            "  factorial(3)",
            "    factorial(2)",
            "      factorial(1)",
            "      -> 1",
            "    -> 2",
            "  -> 6",
            "-> 24",
        ],
        x=M + Inches(7.8),
        y=BODY_TOP,
        w=Inches(4.1),
    )
    note(
        s,
        "Going *down*, each call waits for the smaller one. At the base case answers "
        "come *back up*: 1 → 2 → 6 → 24.",
        Inches(5.85),
        kind="tip",
    )

    s = slide("The call stack", kicker="Where the waiting calls live")
    rows = [
        "factorial(1)  → 1",
        "factorial(2)  waits: 2 * ?",
        "factorial(3)  waits: 3 * ?",
        "factorial(4)  waits: 4 * ?",
    ]
    for i, text in enumerate(rows):
        y = 1.85 + i * 0.78
        fill = YELLOW if i == 0 else RGBColor(0xF2, 0xF5, 0xF8)
        shp = _box(
            s,
            M,
            Inches(y),
            Inches(5.4),
            Inches(0.62),
            fill=fill,
            line=RGBColor(0x37, 0x76, 0xAB),
        )
        tf = shp.text_frame
        _para(tf, text, 16, NAVY, bold=True, first=True, font="Consolas")
    bullets(
        s,
        [
            "Each call gets its *own* `n` — they don't overwrite each other",
            "New calls go on *top*; the top one finishes first",
            "Python allows about *1000* calls on the stack at once",
            "Too deep → *RecursionError*",
        ],
        x=M + Inches(6.0),
        w=Inches(5.9),
        size=17,
    )


# =================================================================== PART 2 ==
def part2():
    section(
        "The base case",
        "No way out means no answer",
        ["RecursionError", "Moving toward the base", "Pick the right base"],
    )

    s = slide("Forget the base case", kicker="RecursionError")
    code(
        s,
        [
            "def forever(n):",
            "    return forever(n - 1)",
            "",
            "try:",
            "    forever(5)",
            "except RecursionError as e:",
            '    print(type(e).__name__ + ":", e)',
            "",
            "import sys",
            "print(sys.getrecursionlimit())",
        ],
        w=Inches(7.0),
        size=14,
    )
    out(
        s,
        ["RecursionError: maximum", "  recursion depth exceeded", "1000"],
        x=M + Inches(7.4),
        y=BODY_TOP,
        w=Inches(4.5),
    )
    note(
        s,
        "`forever(5)` → `forever(4)` → … → `forever(-994)` → Python gives up. "
        "Recursion without a reachable base case never stops by itself.",
        Inches(5.8),
        kind="warn",
    )

    s = slide("Every step must get closer", kicker="Moving toward the base")
    table(
        s,
        ["Data", "Base case", "Smaller step"],
        [
            ["a number `n`", "`n == 0` or `n <= 1`", "`n - 1`"],
            ["digits of `n`", "`n < 10` (one digit)", "`n // 10` drops the last digit"],
            ["a string `s`", '`s == ""`', "`s[1:]` — one letter shorter"],
            ["a list", "`items == []`", "`items[1:]`, or each sub-list"],
            ["a range `lo..hi`", "`lo > hi` (empty)", "half of it"],
        ],
        col_w=(2.6, 3.8, 5.0),
        size=16,
    )
    note(
        s,
        "Ask: can the step *skip over* the base case? `factorial(-3)` with base "
        "`n == 0` never reaches it — `n <= 1` is safer.",
        Inches(4.6),
        kind="tip",
    )


# =================================================================== PART 3 ==
def part3():
    section(
        "Four shapes",
        "The same recipe on different data",
        ["Numbers and digits", "Strings", "Nested lists", "Cut in half"],
    )

    s = slide("Numbers: peel off a digit", kicker="Shape 1")
    code(
        s,
        [
            "def sum_digits(n):",
            "    if n < 10:",
            "        return n",
            "    return n % 10 + sum_digits(n // 10)",
            "",
            "print(sum_digits(1234))",
        ],
        w=Inches(7.4),
    )
    out(s, ["10"], x=M + Inches(7.8), y=BODY_TOP, w=Inches(4.1))
    table(
        s,
        ["Call", "Returns"],
        [
            ["`sum_digits(1234)`", "`4 + sum_digits(123)`"],
            ["`sum_digits(123)`", "`3 + sum_digits(12)`"],
            ["`sum_digits(12)`", "`2 + sum_digits(1)`"],
            ["`sum_digits(1)`", "`1` — base case"],
        ],
        y=Inches(4.1),
        w=Inches(7.4),
        col_w=(3.2, 4.2),
        size=14,
    )
    bullets(
        s,
        [
            "`n % 10` — the last digit",
            "`n // 10` — the rest",
            "Used in *count_digits*, *sum_digits*",
        ],
        x=M + Inches(7.8),
        y=Inches(3.1),
        w=Inches(4.1),
        size=15,
    )

    s = slide("Strings: first letter + the rest", kicker="Shape 2")
    code(
        s,
        [
            "def reverse(s):",
            '    if s == "":',
            '        return ""',
            "    return reverse(s[1:]) + s[0]",
            "",
            'print(reverse("python"))',
        ],
        w=Inches(7.4),
    )
    out(s, ["nohtyp"], x=M + Inches(7.8), y=BODY_TOP, w=Inches(4.1))
    note(
        s,
        "`s[0]` is the first letter, `s[1:]` the rest. The same idea drives "
        "*run_length_encoding*, *element_spelling* and *edit_distance*.",
        Inches(4.3),
        kind="tip",
    )

    s = slide(
        "Nested lists: a loop that recurses", kicker="Shape 3 — where recursion shines"
    )
    code(
        s,
        [
            "def nested_sum(items):",
            "    total = 0",
            "    for x in items:",
            "        if isinstance(x, list):",
            "            total += nested_sum(x)   # a list inside",
            "        else:",
            "            total += x",
            "    return total",
            "",
            "print(nested_sum([1, [2, 3], [4, [5, [6]]]]))",
        ],
        w=Inches(8.0),
        size=14,
    )
    out(s, ["21"], x=M + Inches(8.4), y=BODY_TOP, w=Inches(3.5))
    note(
        s,
        "How deep is the nesting? You don't know — so a loop alone can't do it. "
        "Recursion handles any depth. Same for *flatten_list*.",
        Inches(5.6),
        kind="ok",
    )

    s = slide("Cut the problem in half", kicker="Shape 4")
    code(
        s,
        [
            "def binary_search(items, target, lo=0, hi=None):",
            "    if hi is None:",
            "        hi = len(items) - 1",
            "    if lo > hi:",
            "        return -1",
            "    mid = (lo + hi) // 2",
            "    if items[mid] == target:",
            "        return mid",
            "    if items[mid] < target:",
            "        return binary_search(items, target, mid + 1, hi)",
            "    return binary_search(items, target, lo, mid - 1)",
        ],
        w=Inches(8.4),
        size=13,
    )
    code(
        s,
        [
            "nums = [1, 3, 5, 7, 9, 11]",
            "print(binary_search(nums, 7))",
            "print(binary_search(nums, 4))",
        ],
        x=M + Inches(8.8),
        w=Inches(3.1),
        size=11,
    )
    out(s, ["3", "-1"], x=M + Inches(8.8), y=Inches(3.0), w=Inches(3.1))
    note(
        s,
        "Halving reaches the base case fast: 1000 items → about 10 calls. "
        "*power* can halve too: `2**10` = `(2**5)**2`.",
        Inches(5.85),
        kind="tip",
    )


# =================================================================== PART 4 ==
def part4():
    section(
        "Branching and memoization",
        "Two calls per step can explode",
        ["Fibonacci's call tree", "Remember answers", "Choose or skip"],
    )

    s = slide("Two calls per step", kicker="Fibonacci")
    code(
        s,
        [
            "calls = 0",
            "def fib(n):",
            "    global calls",
            "    calls += 1",
            "    if n < 2:",
            "        return n",
            "    return fib(n - 1) + fib(n - 2)",
            "",
            "print(fib(20), calls)",
        ],
        w=Inches(6.4),
        size=14,
    )
    out(s, ["6765 21891"], x=M + Inches(6.8), y=BODY_TOP, w=Inches(5.1))
    table(
        s,
        ["n", "calls to fib"],
        [["20", "21 891"], ["30", "2 692 537"]],
        x=M + Inches(6.8),
        y=Inches(3.0),
        w=Inches(5.1),
        col_w=(1.6, 3.5),
        size=15,
    )
    note(
        s,
        "`fib(5)` asks for `fib(3)` twice, `fib(2)` three times… Each level doubles "
        "the work. The same answers are computed again and again.",
        Inches(5.8),
        kind="warn",
    )

    s = slide("Remember what you computed", kicker="Memoization")
    code(
        s,
        [
            "memo = {}",
            "def fib_memo(n):",
            "    if n < 2:",
            "        return n",
            "    if n in memo:",
            "        return memo[n]",
            "    memo[n] = fib_memo(n - 1) + fib_memo(n - 2)",
            "    return memo[n]",
            "",
            "print(fib_memo(30))   # 59 calls instead of 2 692 537",
        ],
        w=Inches(7.4),
        size=14,
    )
    out(s, ["832040"], x=M + Inches(7.8), y=BODY_TOP, w=Inches(4.1))
    code(
        s,
        [
            "from functools import cache",
            "",
            "@cache",
            "def fib(n):",
            "    if n < 2:",
            "        return n",
            "    return fib(n - 1) + fib(n - 2)",
        ],
        x=M + Inches(7.8),
        y=Inches(3.1),
        w=Inches(4.1),
        size=12,
        caption="Python's ready-made memo",
    )
    note(
        s,
        "A dict from the dicts lesson: *argument → answer*. Ask before computing. "
        "Try it on *edit_distance* and *coin_sum*.",
        Inches(5.95),
        kind="ok",
    )

    s = slide("Choose or skip", kicker="Counting ways — coin_sum")
    code(
        s,
        [
            "def coin_sum(amount, coins):",
            "    if amount == 0:",
            "        return 1          # found one way",
            "    if amount < 0 or not coins:",
            "        return 0          # dead end",
            "    use_it = coin_sum(amount - coins[0], coins)",
            "    skip_it = coin_sum(amount, coins[1:])",
            "    return use_it + skip_it",
            "",
            "print(coin_sum(5, [1, 2, 5]))",
        ],
        w=Inches(7.6),
        size=14,
    )
    out(s, ["4"], x=M + Inches(8.0), y=BODY_TOP, w=Inches(3.9))
    bullets(
        s,
        [
            "Either *use* the first coin (once more)…",
            "…or *skip* it for good",
            "The two branches never count the same way twice",
        ],
        x=M + Inches(8.0),
        y=Inches(3.0),
        w=Inches(3.9),
        size=15,
    )


# =================================================================== PART 5 ==
def part5():
    section(
        "Traps",
        "And when to use a loop instead",
        ["The missing return", "A shared default list", "Recursion vs loops"],
    )

    s = slide("Forgot return", kicker="Trap")
    code(
        s,
        [
            "def total(items):",
            "    if not items:",
            "        return 0",
            "    items[0] + total(items[1:])   # no return!",
            "",
            "print(total([1, 2, 3]))",
        ],
        w=Inches(7.6),
        size=14,
    )
    out(
        s,
        [
            "TypeError: unsupported operand",
            "  type(s) for +: 'int'",
            "  and 'NoneType'",
        ],
        x=M + Inches(8.0),
        y=BODY_TOP,
        w=Inches(3.9),
        size=13,
    )
    note(
        s,
        "A function without `return` gives back `None`. The recursive call computed "
        "an answer — and threw it away. *Return* the recursive result.",
        Inches(4.4),
        kind="warn",
    )

    s = slide("A list as a default argument", kicker="Trap")
    code(
        s,
        [
            "def collect(x, seen=[]):",
            "    seen.append(x)",
            "    return seen",
            "",
            "print(collect(1))",
            "print(collect(2))",
        ],
        w=Inches(6.4),
        size=14,
    )
    out(s, ["[1]", "[1, 2]"], x=M + Inches(6.8), y=BODY_TOP, w=Inches(2.4))
    code(
        s,
        [
            "def collect(x, seen=None):",
            "    if seen is None:",
            "        seen = []",
            "    ...",
        ],
        x=M + Inches(6.8),
        y=Inches(3.4),
        w=Inches(5.1),
        size=14,
        caption="The fix — a fresh list on every first call",
    )
    note(
        s,
        "The default `[]` is made *once* and shared by every call. That's why "
        "*element_sequences* has `used=None`.",
        Inches(5.6),
        kind="warn",
    )

    s = slide("Recursion or a loop?", kicker="Choose the clearer one")
    table(
        s,
        ["Use recursion when…", "Use a loop when…"],
        [
            [
                "the data is nested: lists in lists, folders in folders",
                "you just walk a list or count to n",
            ],
            [
                "the problem splits into smaller copies",
                "it could go deeper than ~1000 calls",
            ],
            [
                "you try choices: use / skip, this letter / that one",
                "speed matters and there's no memo",
            ],
        ],
        col_w=(5.7, 5.7),
        size=15,
    )
    note(
        s,
        "*factorial*, *sum_to_n*, *gcd* are easy with a loop too — here they are "
        "practice. *flatten_list*, *coin_sum*, *element_spelling* really need recursion.",
        Inches(4.2),
        kind="tip",
    )


# =================================================================== PART 6 ==
def part6():
    section(
        "Your tasks",
        "Sixteen exercises in recursions/",
        ["Warm-up", "Lists and strings", "Search and counting", "How to check"],
    )

    s = slide("Warm-up: numbers", kicker="recursions/ — start here")
    table(
        s,
        ["Exercise", "Level", "Base case → smaller step"],
        [
            ["`factorial`", "easy", "`n <= 1` → `n * factorial(n - 1)`"],
            ["`sum_to_n`", "easy", "`n == 0` → `n + sum_to_n(n - 1)`"],
            ["`count_digits`", "easy", "one digit → `1 + count_digits(n // 10)`"],
            ["`sum_digits`", "easy", "one digit → `n % 10 + sum_digits(n // 10)`"],
            ["`power`", "medium", "`exp == 0` → `1`; try halving"],
            ["`fibonacci`", "medium", "`n < 2` → two calls; add a memo"],
            ["`gcd`", "medium", "`b == 0` → `gcd(b, a % b)`"],
        ],
        col_w=(2.8, 1.6, 7.0),
        size=14,
    )

    s = slide("Lists, strings and search", kicker="recursions/ — then these")
    table(
        s,
        ["Exercise", "What it practises"],
        [
            ["`binary_search`", "halve the range each call; −1 when it's empty"],
            ["`flatten_list`", "nested lists → one flat list"],
            ["`nested_sum`", "the loop that recurses into sub-lists"],
            ["`run_length_encoding`", "count the first run, recurse on the rest"],
            ["`run_length_decoding`", "read a number + letter, recurse on the rest"],
            ["`element_spelling`", "try a 1-letter, then a 2-letter symbol"],
            ["`edit_distance`", "three choices per letter + memo — hint inside"],
            ["`coin_sum`", "use the coin or skip it — hint inside"],
            ["`element_sequences`", "longest chain, `used=None`; can be slow"],
        ],
        col_w=(3.6, 7.8),
        size=14,
    )

    s = slide("Checking your work", kicker="Same as always")
    code(
        s,
        [
            "uv run pytest recursions/factorial/   # one exercise",
            "uv run pytest recursions/             # the whole topic",
        ],
        w=Inches(9.0),
    )
    bullets(
        s,
        [
            "Create `recursions/factorial/factorial.py` next to the statement",
            "The task asks for *recursion* — solve it with a function that calls itself",
            "Read `recursions/_docs/` first: what_is_recursion, base_case, memoization",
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
    _para(
        tf,
        "Writing a recursive function…",
        42,
        WHITE,
        bold=True,
        first=True,
        space_after=22,
    )
    soft = RGBColor(0xC3, 0xD3, 0xE1)
    for line in [
        "…write the base case first: when is the answer obvious?",
        "…make every call smaller, so it reaches the base.",
        "…return the result, and trust the smaller call.",
    ]:
        _para(tf, line, 22, soft, space_after=14)
    tf2 = _tf(s, Inches(1.3), Inches(5.4), Inches(10.7), Inches(1.0))
    _para(
        tf2,
        "To understand recursion, first understand recursion.",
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

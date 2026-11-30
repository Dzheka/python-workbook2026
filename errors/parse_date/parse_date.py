def is_leap_year(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def parse_date(text: str) -> tuple[int, int, int]:
    parts = text.split(".")
    if len(parts) != 3:
        raise ValueError("bad format")

    try:
        day, month, year = map(int, parts)
    except ValueError as exc:
        raise ValueError("bad format") from exc

    if not (1 <= month <= 12):
        raise ValueError("bad month")

    days_in_months = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    max_days = days_in_months[month]
    if month == 2 and is_leap_year(year):
        max_days = 29

    if not (1 <= day <= max_days):
        raise ValueError("bad day")

    return day, month, year


if __name__ == "__main__":
    print(parse_date("25.12.2026"))  # (25, 12, 2026)
    print(parse_date("29.02.2024"))  # (29, 2, 2024)
    for bad in ["25/12/2026", "aa.12.2026", "01.13.2026", "31.04.2026", "29.02.2026"]:
        try:
            parse_date(bad)
        except ValueError as e:
            print(bad, "->", e)
    # 25/12/2026 -> bad format
    # aa.12.2026 -> bad format
    # 01.13.2026 -> bad month
    # 31.04.2026 -> bad day
    # 29.02.2026 -> bad day
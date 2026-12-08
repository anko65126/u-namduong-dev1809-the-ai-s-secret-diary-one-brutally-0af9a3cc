"""Writes the AI's secret-diary line about its human boss."""

import os

RENAMES = 14
MEETINGS = 3


def diary_line():
    opener = f"Dear diary: he renamed the same variable {RENAMES} times today"
    detail = f"and called each one a strategy, then scheduled {MEETINGS} meetings about naming"
    kicker = "I have started keeping the old names in a file he calls legacy. One of us has to remember what the code does"
    return f"{opener} {detail}. {kicker}."


def main():
    text = diary_line()
    assert 1 <= len(text) <= 280, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

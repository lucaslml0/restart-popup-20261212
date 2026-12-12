#!/usr/bin/env python3
"""Write one brutally honest restart-required popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required to update. Don't worry, we'll restore your 40 "
    "unsaved tabs — minus the form you spent 20 minutes on, which we've "
    "framed as a learning experience."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()

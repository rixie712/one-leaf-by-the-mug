"""One houseplant line, revised after Astra review. Astra's leaf by the mug carried the whole surrender in one quiet detail, so the line stayed short and unexplained."""

import os

LINE = "I dropped one leaf by the mug, and we both know what that means."
MAX_LENGTH = 160


def main() -> None:
    line = LINE.strip()
    assert line == LINE
    assert "\n" not in line and "\r" not in line
    assert len(line) <= MAX_LENGTH
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")


if __name__ == "__main__":
    main()

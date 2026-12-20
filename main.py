"""One houseplant line, revised after Astra review.

Astra's leaf by the mug carried the whole surrender in one quiet detail, so the line stayed short and unexplained.
"""

import os

LINE = 'I dropped one leaf by the mug, and we both know what that means.'


def main() -> None:
    # Guard: collapse stray whitespace so the surrender stays one line.
    line = " ".join(LINE.strip().split())
    assert "\n" not in line and 1 <= len(line) <= 160, f"line length {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

"""Write the one-line excuse for falling asleep in a meeting.

The gate accepts UTF-8 text of 1 to 160 characters at /output/entry.txt.
When /output is not writable (local runs), fall back to ./entry.txt so the
line can be inspected without special permissions.
"""

import os

LINE = (
    "Sorry, I wasn't asleep — I was stress-testing whether this meeting "
    "could run without me; the drool confirms it can, yet I somehow got "
    "three action items."
)


def main() -> None:
    # Gate: 1..160 characters of UTF-8, not only white space, one line.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = "/output" if os.access("/output", os.W_OK) else "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"{len(LINE)} chars -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()

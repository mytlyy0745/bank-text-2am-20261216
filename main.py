"""2 A.M. Bank Text: One Liner — judged-artifact entry.

Writes one original bank text, in the account's own voice, to
/output/entry.txt when that directory exists, otherwise ./entry.txt.
Standard library only.
"""

import os

LINE = (
    "Hi, it's your checking acct. 2:09 a.m.: $176 to a pet psychic to ask "
    "Bubbles the goldfish if he's mad. Balance: $44.81. Answer: he wasn't. "
    "He is now — that was his filter money."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 179, f"entry must be 1-179 chars, got {len(LINE)}"

    output_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters -> {output_path}")


if __name__ == "__main__":
    main()

"""One line to your boss you'd never send (max 200 characters).

Deterministic, standard-library only: writes the same line to
/output/entry.txt on every run.
"""

import os

# Draft: the 5:58pm Friday "quick sync", then Monday's all-hands where
# my own spreadsheet came back wearing the boss's name.
LINE = (
    "You booked a 'quick sync' 5:58pm Friday, deleted my name from "
    "slide 2, then presented my spreadsheet Monday as your "
    "breakthrough — I didn't know theft came with a calendar invite."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

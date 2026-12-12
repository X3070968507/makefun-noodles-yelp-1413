"""One-line Yelp review, spoken by a single pack of instant noodles.

Writes the entry text to /output/entry.txt when that folder exists
(the grader's sandbox), and prints it otherwise for a local run.
"""

import os

LINE = (
    "★★☆☆☆ Third night running, boiled at 2:07 beside a crusted mug "
    "and a 9 a.m. deadline: he won't commit to sleep or laundry, "
    "yet somehow we're in a long-term relationship."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    if os.path.isdir(os.path.dirname(OUTPUT_PATH)):
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

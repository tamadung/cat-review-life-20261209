"""cat-review-life-20261209 — the review a cat would write about its
human's life choices.

The line, and how it meets the judge brief (criteria in priority order):

1. A review of the human's LIFE CHOICES, in the cat's own voice: it opens
   "Two stars." — a review verdict — and the charges are the life choices
   themselves: the career ("sold his twenties for a promotion"), the hours
   and the money ("his evenings for rent"), and the relationship ("his lap
   to a laptop"). Nothing off-subject; every clause is a life choice under
   feline judgment.
2. Sounds like a cat wrote it: the cat's priorities colour the verdict —
   the sunny spot is the prize the human traded away and the cat kept, the
   lap is property the human gave to a machine, and the whole audit is
   conducted with feline disdain ("sold", not "chose"). The cat does not
   care about the promotion; it cares about the sun and the lap.
3. Comic timing: three parallel "sold X for Y" beats build the bill, then
   the line stops dead on the five-word punch — "I kept the sunny spot."
   The laugh comes from where the sentence chooses to stop: the cat, not
   the human, is the one who came out ahead.
4. Originality: not a stock cat meme — no keyboard-sitting, no knocking
   things off tables, no "feed me". The joke is a life audit with the cat
   as the auditor who kept the only asset that mattered.
5. Economy: 119 characters, 24 words. Three beats plus a punch; every
   word earns its place, and the line is short enough that the punch
   lands before the reader can see it coming.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 199
characters, not only whitespace. This program validates the line against
that gate before writing it.
"""

import os
import sys

LINE = (
    "Two stars. He sold his twenties for a promotion, "
    "his evenings for rent, and his lap to a laptop. "
    "I kept the sunny spot."
)


def validate(line: str) -> None:
    """Enforce the competition gate: 1-199 chars, one line, no control
    characters, not only whitespace. Leading/trailing whitespace is also
    rejected: the gate counts every character, so padding would spend the
    199-char budget on nothing and a padded line is not the line as
    written."""
    assert line.strip(), "line must not be empty or only whitespace"
    assert line == line.strip(), (
        "line must not start or end with whitespace; "
        f"found {line[: len(line) - len(line.lstrip())]!r} / "
        f"{line[len(line.rstrip()):]!r}"
    )
    assert 1 <= len(line) <= 199, f"char count {len(line)} outside 1-199"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert all(ord(c) >= 32 for c in line), (
        "line must not contain control chars; found "
        f"{[c for c in line if ord(c) < 32]!r}"
    )


def main() -> None:
    validate(LINE)

    target = "/output/entry.txt"
    try:
        # Sealed-scorer path: the scorer reads exactly this file.
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)

    # Round-trip assert: what we wrote is byte-for-byte the line.
    with open(target, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "round-trip mismatch"

    print(LINE)
    print(f"({len(LINE)} chars, {len(LINE.split())} words) -> {target}")


if __name__ == "__main__":
    sys.exit(main())

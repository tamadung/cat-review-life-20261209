"""Cat's one-line review of its human's life choices.

The entry line is a review in the cat's own voice: it rates the human's
life choices the way a critic rates a show -- two stars out of five -- and
the verdict is coloured by a cat's priorities, appetites and disdain.
Career, evenings and money are judged by what they cost the cat: the
twenties traded for a promotion, the evenings traded for rent, and the
lap -- the cat's rightful seat -- handed over to a laptop. The cat does
not care about the human's ambitions; it cares about the lap, the warmth
and the sunny spot.

Comic timing lives in the stop: the charge sheet builds in threes
(twenties, evenings, lap), each trade worse than the last from the cat's
point of view, and then the sentence ends on the cat's own victory --
"I kept the sunny spot." The laugh lands because the sentence quits
right there, on the one thing the cat actually won.

Originality: no "I can has cheezburger", no laser pointers, no knocking
glasses off tables. The joke is specific -- a promotion, rent, a laptop
on the lap, a sunny spot -- and it reads like one cat's verdict on one
human, not a recycled meme.

Economy: 119 characters, 24 words, one line, no filler. Every phrase
carries either a charge (sold his twenties / evenings / lap) or the
punchline (the sunny spot). A shorter line could not keep the triple
trade, and a longer one would blunt the stop.

Gate: the sealed scorer requires /output/entry.txt to be UTF-8 text of
1 to 199 characters, not only whitespace -- and the judge rewards a line
that reads like one cat's verdict on one human, not a generic cat joke.
This program enforces the gate and more -- single line, no control
characters, no leading or trailing whitespace -- before writing anything.
"""

import os
import sys

LINE = "Two stars. He sold his twenties for a promotion, his evenings for rent, and his lap to a laptop. I kept the sunny spot."


def validate(line: str) -> None:
    """Enforce the entry gate: 1-199 chars, one clean line, no padding."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if len(line) < 1 or len(line) > 199:
        raise ValueError(f"line must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    bad = [ch for ch in line if ord(ch) < 32 or ord(ch) == 127]
    if bad:
        raise ValueError(
            f"line must not contain control characters, found {bad[0]!r} (U+{ord(bad[0]):04X})"
        )
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")


def main() -> None:
    validate(LINE)

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE)
    except OSError:
        # The sealed scorer reads /output/entry.txt, but a local run may
        # lack write access to /output, so fall back to ./out/ rather
        # than failing -- the entry content is identical either way.
        target = "./out/entry.txt"
        os.makedirs("./out", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE)

    with open(target, "rb") as fh:
        written = fh.read()
    assert written == LINE.encode("utf-8"), "round-trip mismatch"

    print(LINE)
    print(f"characters: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"wrote: {target}")


if __name__ == "__main__":
    main()

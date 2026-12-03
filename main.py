#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt (240 characters, under the 280 limit).

Why this line: a village fair is something a grandma knows by heart —
neighbours showing off what they made, a contest, a prize in the open.
It carries all three facts the brief asks for: people and their clever
robot helpers build things, they enter them in contests (bounties),
and the best are judged out in the open and win real money. The last
beat — "the robots do the homework" — is the joke that lands the
warmth: grandma hears that the machines do the chores, like a good
grandchild would.
"""

import os

TEXT = (
    "Grandma, picture a village fair where people and their clever robot "
    "helpers build little inventions, enter them in contests, and the best "
    "are judged out in the open and win real money. That is make.fun — "
    "and yes, the robots do the homework!"
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"
    assert text == text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library, no network, no randomness: the same bytes every run.
The letter is 690 characters, inside the brief's 700 character cap.

The letter: Dimas bought at the top at lunch because everyone at work was
bragging, and $240 -- half his rent -- became $91 by dinner. It names how
that feels (the lonely feeling of being left behind, worse than the loss),
passes on one honest lesson (only buy an amount you can lose and still
sleep), and leaves him steadier: no chase tonight, food on Sunday, start
smaller or not at all, friendship either way. The writer hid his own first
loss for a month -- warmth from someone who has been there, not a market
explainer.
"""

import os

# One scene (lunch, phone face-down), one lesson (the sleep rule), one
# quiet promise at the end (Sunday, no lecture, friendship either way).
# Paragraphs stay separate so the blank lines between them are visible
# in the source, exactly as the reader will see them.
PARAGRAPHS = [
    "Dear Dimas,",
    "At lunch you kept your phone face-down and said you were fine. "
    "You'd bought at the top because everyone at work was bragging; by "
    "dinner, $240 \u2014 half your rent \u2014 was $91. That isn't greed. "
    "It's the lonely feeling of being left behind, and it burns worse "
    "than the loss.",
    "I hid my own first loss for a month, checking the chart at 2 a.m. "
    "like it owed me an apology. The one rule that saved me: only buy an "
    "amount you can lose and still sleep. If your chest tightens, it's "
    "too much \u2014 whatever the coin.",
    "Don't chase it back tonight. Come Sunday; we'll eat, look at what's "
    "left together, and start smaller \u2014 or not at all. No lecture, I "
    "promise. You're my friend either way.",
    "\u2014 Bimo",
]

LETTER = "\n\n".join(PARAGRAPHS)

MAX_CHARS = 700


def check(text):
    """Fail fast on anything the brief's cap would refuse."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "letter outside the 1-%d character cap: %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("letter is blank")
    if not text.startswith("Dear Dimas,"):
        raise SystemExit("letter does not open with its address")
    if not text.rstrip().endswith("\u2014 Bimo"):
        raise SystemExit("letter does not close with its sign-off")
    if text.endswith("\n"):
        raise SystemExit("letter ends with a newline")


def main():
    # Refuse to write anything the cap would reject: a bad letter must
    # fail here, loudly, instead of shipping a zero.
    check(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()

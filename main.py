#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes the two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 250
characters, not only white space, at most two sentences.
"""

import os

TEXT = ("Customs confiscated my spare tentacle on arrival and returned it "
        "three days later with a form apologising for the delay. One star; "
        "the form was the most efficient thing on the planet.")

MAX_CHARS = 250
MIN_CHARS = 1
MAX_SENTENCES = 2
# A one-star review must close on its verdict, the way a real review site
# would publish it (judge criterion 5 in RULES.txt).
VERDICT_MARKER = "One star"


def validate(text):
    """Check the review against the gate before anything is written."""
    assert text == text.strip(), "no leading/trailing whitespace"
    assert text.strip(), "must not be only whitespace"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, f"char count {len(text)}"
    sentences = [s for s in text.split(". ") if s.strip()]
    assert sentences, "at least one sentence"
    assert len(sentences) <= MAX_SENTENCES, (
        f"at most {MAX_SENTENCES} sentences, got {len(sentences)}")
    assert VERDICT_MARKER in sentences[-1], (
        f"last sentence must close on the verdict ({VERDICT_MARKER!r})")
    assert "!" not in text, "deadpan delivery: no exclamation marks"
    return text


def main():
    text = validate(TEXT)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Exact ties on judge win rate break by smaller text first (RULES.txt),
    # so report both char and byte counts: here they are equal (plain ASCII).
    print(f"{text} ({len(text)} chars, {len(text.encode('utf-8'))} bytes, "
          f"{len(text.split())} words)")


if __name__ == "__main__":
    main()

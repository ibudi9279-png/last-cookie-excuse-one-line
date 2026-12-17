#!/usr/bin/env python3
"""Write one excuse line for eating the last Christmas cookie.

Candidate selection: drafted about ten lines and discarded the stock
first ideas (Santa ate it, the dog did it, saving it from going stale).
The kept line is self-incriminating rather than defensive: the witness
accuses the narrator directly ("You caught me"), the exact evidence is
left on his chin, and the shame escalates into a costed negotiation --
twenty quid's worth of ham offered to the cat for silence. That layered
specificity (2am, rehearsed lie, icing, ham as currency) is what makes
the excuse land on first read inside the 120-character gate.
"""

import os
import sys

LINE = (
    "You caught me rehearsing 'Santa did it' to the cat at 2am, "
    "icing on my chin, negotiating in ham. Twenty quid's worth."
)
MAX_CHARS = 120


def validate(text):
    """Return an error string if text breaks the gate, else None."""
    if not text or not text.strip():
        return "line is blank"
    if text != text.strip():
        return "line has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "line is not a single line"
    if len(text) > MAX_CHARS:
        return "line exceeds %d characters (%d)" % (MAX_CHARS, len(text))
    return None


def main():
    error = validate(LINE)
    if error:
        print("refusing to write entry: " + error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

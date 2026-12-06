"""One-Sentence Moon Restaurant Review (variant 6: the tip).

Writes a single-sentence restaurant review of the Moon to
/output/entry.txt, then validates it against the kit's gate:
UTF-8 text, 1 to 240 characters, exactly one sentence.

The joke turns on one fresh idea: a tip left on a Moon restaurant
table does not stay put in low gravity, so the waiter will need a
spacesuit to collect it. Concrete detail (the Sea of Tranquility)
and a critic's dry verdict frame the punchline at the end.
"""

import os
import re
import sys

ENTRY = (
    "I left a 20 percent tip on the table and it is still drifting "
    "over the Sea of Tranquility, which makes it the only gratuity "
    "I have ever paid that the waiter will need a spacesuit and a "
    "net to collect."
)

MAX_CHARS = 240
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    """Validate the entry and write it to /output/entry.txt."""
    text = ENTRY.strip()

    # Exactly one sentence: a single terminal punctuation mark, at the end.
    terminals = re.findall(r"[.!?]", text)
    if len(terminals) != 1 or not text.endswith(terminals[0]):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    # Gate: 1 to 240 characters, not only white space.
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"error: entry is {len(text)} characters, limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"wrote {len(text)} characters, 1 sentence, to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

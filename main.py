#!/usr/bin/env python3
"""One spreadsheet formula that saves an hour of list cleaning.

The entry text names a Google Sheets formula that turns a
messy pasted email column into a clean, deduplicated, sorted
list in one spill, with a tiny example table, a when-to-use
line and an error checklist. Inside the 1000-character gate.
"""

import os

LIMIT = 1000  # the competition gate, in characters
ENTRY = """Clean a messy email list in one spill (Google Sheets)

Paste in B2:
=SORT(UNIQUE(MAP(FILTER(A2:A,A2:A<>""),LAMBDA(x,TRIM(LOWER(x))))))

Example (A2:A6 -> B2:B3):
" Ana@X.com "  -> ana@x.com
ana@x.com      -> bob@x.com
bob@x.com
(blank)
BOB@x.com

When to use: before a mail merge, when a pasted signup list has duplicates, stray spaces and shouting capitals, and the alternative is an hour of sorting, deduping and retyping by hand.

Error checklist:
- #REF! means cells under B2 are not empty: clear the spill area.
- Start at A2, not A1, or the header joins the list.
- Blanks are filtered out; duplicates differing only by case or spaces collapse to one.
- It cleans, it does not validate: "not-an-email" still passes through, so eyeball the short result.
- Keep the raw column untouched; edit A and B updates itself.
"""


def main():
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, gate is {LIMIT}"
    assert ENTRY.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()

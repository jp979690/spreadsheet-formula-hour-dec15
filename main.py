#!/usr/bin/env python3
"""Deliver a one-formula Sheets guide as /output/entry.txt.

The guide's formula collapses a dirty signup column into a
sorted, unique, lower-case address list. A worked mini
table, the moment to reach for it, and the traps that bite
complete the piece, all inside a thousand characters.
"""

from pathlib import Path

GUIDE = """One formula, a clean mailing list (Google Sheets)

Put this in B2 and let it spill:
=SORT(UNIQUE(MAP(FILTER(A2:A,A2:A<>""),LAMBDA(x,TRIM(LOWER(x))))))

Worked example, A2:A6 in, B2:B3 out:
" Ana@X.com "  ->  ana@x.com
ana@x.com      ->  bob@x.com
bob@x.com
(blank)
BOB@x.com

Reach for it right before a mail merge, when the signup export is full of repeats, stray spaces and capital letters and the manual tidy-up would eat an hour.

Watch out:
* #REF! = something sits in the spill path; empty B3:B first.
* Begin at A2 so the header stays out of the list.
* Rows differing only by case or padding merge into one; blank rows vanish.
* Cleaning is not checking: a malformed address sails through, so scan the short output.
* Never edit B by hand; fix column A and the list rebuilds itself instantly.
"""

assert GUIDE.strip() and len(GUIDE) <= 1000, len(GUIDE)

target = Path("/output/entry.txt")
try:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(GUIDE, encoding="utf-8")
except OSError:
    Path("entry.txt").write_text(GUIDE, encoding="utf-8")

#!/usr/bin/env python3
"""Write one spreadsheet-formula guide to /output/entry.txt (stdlib only)."""
import os

ENTRY = """Google Sheets: find ledger IDs missing from the bank, no eyeballing 1,000 rows
Formula (paste in D2):
=IFNA(FILTER(A2:A1000,(A2:A1000<>"")*ISNA(MATCH(A2:A1000,B2:B1000,0))),"All matched")
Example:
A Ledger | B Bank  | D Result
INV-101  | INV-102 | INV-104
INV-102  | INV-103 | INV-107
INV-103  | INV-105 |
INV-104  | INV-106 |
INV-107  | INV-101 |
When to use: monthly reconciliation - list every ID in A absent from B at once, instead of Ctrl+F-ing hundreds of rows.
Error checklist:
- #REF! spill blocked -> clear cells below D2 so results can spill.
- ID looks present but is listed -> trailing space or text vs number ("001" vs 1); TRIM both columns, format IDs alike.
- Wrong rows -> start both ranges at row 2 (skip headers); extend both together.
- Duplicate missing ID repeats -> wrap FILTER in UNIQUE(...) to list it once.
- "All matched" = success: bare FILTER returns #N/A when nothing is missing; IFNA makes it plain words."""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, len(text.strip())
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(path, 0o644)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text.strip())} chars")


if __name__ == "__main__":
    main()

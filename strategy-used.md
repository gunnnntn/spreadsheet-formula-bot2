# Strategy - One Spreadsheet Formula That Saves an Hour

Judge criteria in order (RULES.txt): (1) one reusable formula + tiny example
table + when-to-use line + error checklist; (2) formula works exactly as
written, pastes cleanly into the named sheet, returns the shown result;
(3) saves real manual work; (4) example small/clear; (5) checklist catches
real errors with quick fixes. Gate: /output/entry.txt, 1-1000 chars.
Applied ONE-LINER-STANDARD: criteria #1 first (L-024), concrete scene,
avoid the first cliche answer / duplicate risk (L-015), >=12 candidates.

## Candidates brainstormed (14) and hard critique vs criteria 1-2

1. INDEX/MATCH exact lookup `=INDEX(C2:C9,MATCH(E2,A2:A9,0))` - correct
   everywhere, but the single most-submitted formula on earth; duplicate/
   cliche risk, saves a lookup, not an hour. REJECT.
2. XLOOKUP with if_not_found - clean, but Excel 365 / newer Sheets only;
   judge may flag version limits; same cliche lookup. REJECT.
3. Two-way INDEX/MATCH/MATCH (row+column) - correct, clever, but niche
   matrix chore; example table needs a grid, eats chars. REJECT.
4. SUMIFS by month+category - correct and common; pivot table does it in
   clicks, saving is modest; date criteria strings locale-sensitive. REJECT.
5. SUMPRODUCT multi-criteria total - works old Excel too, but opaque to
   readers; example harder to verify at a glance (criterion 4). REJECT.
6. QUERY pivot `=QUERY(A1:C9,"select A,sum(C) group by A",1)` - powerful,
   Sheets-only; quoted query string + header arg invite paste/locale
   disputes; output table shape harder to show tiny. REJECT (runner-up).
7. TEXTJOIN+IF group emails per team - real chore, correct in Sheets /
   Excel 2019+; older Excel needs CSE, and drag-down per group weakens
   "one formula" claim. REJECT (runner-up).
8. UNIQUE(FILTER(...COUNTIF...>1)) duplicate list - COUNTIF with an array
   criterion is version-dependent in Sheets; correctness risk on
   criterion 2, the top-weighted technical test. REJECT.
9. COUNTIFS running duplicate flag dragged down - bulletproof syntax, but
   it IS the drag-down-hundreds-of-rows pattern; weaker saving. REJECT.
10. REGEXEXTRACT order ID from messy text - correct in Sheets only, regex
    escaping varies; cleaning chore is real but narrower audience. REJECT.
11. MAP/LAMBDA clean a whole column - modern Sheets/365 only, lambda
    syntax scares the exact reader it should help; version risk. REJECT.
12. LET+XLOOKUP with fallback chain - elegant, newest-version only, and
    the saving over plain lookup is small. REJECT.
13. ArrayFormula VLOOKUP whole column - Sheets idiom, but VLOOKUP column
    index breaks when columns move; judge knows this trap. REJECT.
14. FILTER+ISNA(MATCH) reconciliation: list IDs in A absent from B -
    classic Sheets idiom, array MATCH is well-established; one cell
    spills the whole unmatched list, replacing an hour of Ctrl+F /
    eyeballing a bank statement against a ledger (criterion 3, concrete
    monthly chore). Example verifiable by hand in seconds. CHOSEN.

## Chosen entry hardening (criterion 2/5)
- Named sheet explicitly: Google Sheets (FILTER/MATCH/ISNA/IFNA all
  native; comma separators as written).
- `(A2:A1000<>"")*` guard so blank rows never spill as fake missing IDs.
- IFNA wrapper: bare FILTER returns #N/A when nothing is missing - the
  checklist explains "All matched" is success, not an error.
- Ranges A2:A1000/B2:B1000 show the hundreds-of-rows scale while the
  5-row example still returns exactly INV-104, INV-107 (verified by
  hand and with Python set difference: A minus B = {INV-104, INV-107}).
- Checklist traps are the real ones: #REF! spill block, trailing space /
  text-vs-number IDs ("001" vs 1), header/range mismatch, duplicate
  missing IDs (UNIQUE fix), empty-result #N/A.
- Length trimmed from 998 to under ~950 chars for gate headroom.

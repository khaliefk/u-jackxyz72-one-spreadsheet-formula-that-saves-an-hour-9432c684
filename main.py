import os

TITLE = "Excel 365: reconciliation exceptions in one paste"

FORMULA = """Paste in G2 (A:B Ledger ID/$, D:E Bank ID/$, headers row 1):
=LET(id,A2:A1000,amt,B2:B1000,bid,D2:D1000,bamt,E2:E1000,m,XLOOKUP(id,bid,bamt,"MISSING"),FILTER(HSTACK(id,amt),(id<>"")*(m<>amt),"All matched"))"""

EXAMPLE = """Example, rows 2-5:
Ledger | Bank
101 50 | 102 75
102 75 | 101 50
103 20 | 104 20
104 25 | (blank)
Spills from G2:
103 20  (missing from bank)
104 25  (bank says 20)"""

WHEN = 'When: month-end, 1,000 ledger lines vs a bank export, no Ctrl+F per line, no helper column dragged down. Only the breaks remain.'

CHECKLIST = """Checklist:
- #SPILL!: clear G:H below G2.
- Everything flagged: text IDs vs numeric IDs (101 vs "101"). Convert both to one type.
- "$50" imported as text never equals 50. Store plain numbers.
- Blank ledger rows are skipped; a blank amount on a real ID gets flagged.
- Duplicate IDs: XLOOKUP reads the first bank match. Dedupe first.
- Rows past 1000 are ignored. Extend all four ranges together."""

ENTRY = "\n".join([TITLE, FORMULA, EXAMPLE, WHEN, CHECKLIST])


def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

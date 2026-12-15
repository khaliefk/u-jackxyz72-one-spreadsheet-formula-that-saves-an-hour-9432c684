import os

TITLE = "Excel 365: two-way reconciliation, only the breaks"

SETUP = "Paste in G2, clear G:K below. A:B ledger ID/$, D:E bank ID/$, headers row 1."

FORMULA = (
    '=LET(l,A2:A1000,b,D2:D1000,i,UNIQUE(TOCOL(VSTACK(l,b),1)),'
    'a,XLOOKUP(i,l,B2:B1000,""),c,XLOOKUP(i,b,E2:E1000,""),'
    'w,FILTER(HSTACK(i,a,c,ROUND(IF(a="",-c,a-IF(c="",0,c)),2),'
    'IF(a="","Bank only",IF(c="","Missing","Differs"))),a<>c),'
    'IFERROR(SORTBY(w,ABS(INDEX(w,,4)),-1),"All matched"))'
)

EXAMPLE = """Example, Ledger | Bank:
101 50 | 104 20
103 20 | 101 50
104 25 | 105 60
Spills ID/Ledger/Bank/Diff/Status:
105 - 60 -60 Bank only
103 20 - 20 Missing
104 25 20 5 Differs"""

WHEN = (
    "When: month-end, 1,000 lines vs a bank export. Matched vanish, "
    "biggest break first; no Ctrl+F per line."
)

CHECKLIST = """Checklist:
- ID twice (Missing + Bank only): text vs numeric ID; convert both to one type.
- "$50" as text never equals 50: plain numbers, ROUND $ to cents.
- Duplicate IDs: first match wins; combine duplicates first.
- Opposite signs (bank debits -): flip one side. Past row 1000: extend all ranges."""

ENTRY = "\n".join([TITLE, SETUP, FORMULA, EXAMPLE, WHEN, CHECKLIST])


def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

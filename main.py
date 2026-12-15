"""Emit the spreadsheet-formula entry text to the output directory."""

import os
from pathlib import Path

SECTIONS = (
    "Excel 365: two-way reconciliation, only the breaks",
    "Paste in G2, clear G:K below. A:B ledger ID/$, D:E bank ID/$, headers row 1.",
    (
        '=LET(l,A2:A1000,b,D2:D1000,i,UNIQUE(TOCOL(VSTACK(l,b),1)),'
        'a,XLOOKUP(i,l,B2:B1000,""),c,XLOOKUP(i,b,E2:E1000,""),'
        'w,FILTER(HSTACK(i,a,c,ROUND(IF(a="",-c,a-IF(c="",0,c)),2),'
        'IF(a="","Bank only",IF(c="","Missing","Differs"))),a<>c),'
        'IFERROR(SORTBY(w,ABS(INDEX(w,,4)),-1),"All matched"))'
    ),
    "\n".join(
        [
            "Example, Ledger | Bank:",
            "101 50 | 104 20",
            "103 20 | 101 50",
            "104 25 | 105 60",
            "Spills ID/Ledger/Bank/Diff/Status:",
            "105 - 60 -60 Bank only",
            "103 20 - 20 Missing",
            "104 25 20 5 Differs",
        ]
    ),
    (
        "When: month-end, 1,000 lines vs a bank export. Matched vanish, "
        "biggest break first; no Ctrl+F per line."
    ),
    "\n".join(
        [
            "Checklist:",
            "- ID twice (Missing + Bank only): text vs numeric ID; convert both to one type.",
            '- "$50" as text never equals 50: plain numbers, ROUND $ to cents.',
            "- Duplicate IDs: first match wins; combine duplicates first.",
            "- Opposite signs (bank debits -): flip one side. Past row 1000: extend all ranges.",
        ]
    ),
)

ENTRY = "\n".join(SECTIONS)


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside gate 1-1000")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

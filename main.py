"""Write the spreadsheet-formula entry text to the output directory."""

import os
from pathlib import Path

LINES = [
    "Excel 365 recon: split/text ID sums, breaks only. Paste G2, clear G:K; "
    "A:B ledger ID/$, D:E bank ID/$, headers row 1.",
    (
        '=IFERROR(LET(l,TRIM(A2:A1000&""),b,TRIM(D2:D1000&""),u,VSTACK(l,b),'
        'i,UNIQUE(FILTER(u,u<>"")),'
        's,LAMBDA(d,v,MAP(i,LAMBDA(x,IF(SUM(--(d=x))=0,"",SUM(FILTER(v,d=x)))))),'
        "a,s(l,B2:B1000),c,s(b,E2:E1000),"
        'e,ROUND(IF(a="",0,a)-IF(c="",0,c),2),'
        'w,FILTER(HSTACK(i,a,c,e,IF(a="","Bank only",IF(c="","Missing","Differs"))),e<>0),'
        'SORTBY(w,ABS(INDEX(w,,4)),-1)),"All matched")'
    ),
    "Ledger|Bank: 101 30|'101 50; 101 20|104 20; 103 20|105 60; 104 25|",
    (
        "Spill ID/Ledger/Bank/Diff/Status: 105 - 60 -60 Bank only; "
        "103 20 - 20 Missing; 104 25 20 5 Differs "
        "(101 matched: 30+20 = text '101 50)."
    ),
    "When: month-end vs bank export; biggest break first, no hand-cleaning.",
    "Checklist:",
    "- 0101≠101 (zeros kept); 16+ digit IDs: text on both sides.",
    '- Text "$50" sums as 0: plain numbers.',
    "- Blank-ID $ rows drop out: every $ needs an ID.",
    "- Opposite signs: flip one side. Past 1000: extend all 4 ranges; #SPILL!: clear G:K.",
]

ENTRY = "\n".join(LINES)


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside gate 1-1000")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
